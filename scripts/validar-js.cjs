// Analisa a sintaxe sem chamar credenciais ou executar o conteúdo dos nós.
const fs = require('node:fs');
const path = require('node:path');
const pasta = path.join(__dirname, '..', 'workflows');
const AsyncFunction = Object.getPrototypeOf(async function(){}).constructor;
let count = 0;
for (const file of fs.readdirSync(pasta).filter(f => f.endsWith('.json'))) {
  const fluxo = JSON.parse(fs.readFileSync(path.join(pasta, file), 'utf8'));
  for (const node of fluxo.nodes) {
    if (node.parameters.jsCode) {
      new AsyncFunction(node.parameters.jsCode);
      count++;
    }
  }
}
console.log(count, 'blocos JavaScript com sintaxe válida');
