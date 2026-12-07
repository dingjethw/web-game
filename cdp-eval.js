// Minimal CDP evaluator: node cdp-eval.js <port> <js-expression>
// Prints the JSON result of Runtime.evaluate on the first page target.
const port = process.argv[2] || '9222';
const expr = process.argv[3] || 'document.title';

const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
const page = list.find(t => t.type === 'page');
if (!page) { console.log('NO_PAGE_TARGET'); process.exit(1); }

const ws = new WebSocket(page.webSocketDebuggerUrl);
const result = await new Promise((resolve, reject) => {
  const timer = setTimeout(() => reject(new Error('timeout')), 60000);
  ws.onopen = () => ws.send(JSON.stringify({
    id: 1, method: 'Runtime.evaluate',
    params: { expression: expr, returnByValue: true, awaitPromise: true },
  }));
  ws.onmessage = e => {
    const m = JSON.parse(e.data);
    if (m.id === 1) { clearTimeout(timer); resolve(m); }
  };
  ws.onerror = e => reject(new Error('ws error'));
});
ws.close();
const r = result.result?.result;
console.log(r?.type === 'object' || r?.type === 'string' ? JSON.stringify(r.value ?? r) : JSON.stringify(result.result));
