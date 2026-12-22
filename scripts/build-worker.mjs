// Publish the reviewed GitHub Pages output, excluding source and configuration.
import {cpSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
const root = fileURLToPath(new URL('../',import.meta.url));
const out = resolve(root, 'dist');
rmSync(out,{force:true,recursive:true});
mkdirSync(out);
for (const name of ['assets','audience-intelligence']) {
  cpSync(resolve(root,name),resolve(out,name),{recursive:true,filter:src=>src!==resolve(root,'assets/source')});
}
for (const name of [...readdirSync(root).filter(s=>s.endsWith('.html')), 'audience-intelligence/index.html']) {
  const html = readFileSync(resolve(root,name),'utf8')
    .replaceAll('https://nmjp8989.github.io/impactair/', 'https://impactair.naam-jap.workers.dev/');
  writeFileSync(resolve(out,name),html);
}
console.log("Prepared IMPACTAIR public assets");
