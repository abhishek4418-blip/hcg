import assert from 'node:assert/strict';
import { propositions, conclusions, initialRules } from '../dist/data.js';
import { groups, articles, faqs } from '../dist/catalog.js';
import { readFile } from 'node:fs/promises';
const pythonSeed = JSON.parse(await readFile(new URL('../knowledge/catalog.json',import.meta.url),'utf8'));
assert.deepEqual(pythonSeed,{version:1,propositions,conclusions,rules:initialRules,groups,articles,faqs},'Chạy npm run export-knowledge để cập nhật dữ liệu Python.');
const unique=(rows,label)=>assert.equal(new Set(rows.map(x=>x.id)).size,rows.length,`Trùng mã ${label}`);
unique([...propositions,...conclusions],'mệnh đề');unique(initialRules,'luật');unique(groups,'nhóm');unique(articles,'bài viết');
const atoms=new Set([...propositions,...conclusions].map(p=>p.id));
const observations=new Set(propositions.map(p=>p.id));
const outputs=new Set(conclusions.map(p=>p.id));
const groupIds=new Set(groups.map(g=>g.id));
for(const p of [...propositions,...conclusions]){assert.ok(p.title?.trim());assert.ok(groupIds.has(p.group),`Nhóm không hợp lệ: ${p.id}`);}
for(const rule of initialRules){assert.ok(rule.conditions.length,rule.id);assert.equal(new Set(rule.conditions).size,rule.conditions.length,rule.id);for(const id of rule.conditions)assert.ok(atoms.has(id),`${rule.id}: ${id}`);assert.ok(outputs.has(rule.conclusion),rule.id);assert.ok(!rule.conditions.includes(rule.conclusion),`Luật tự suy ra chính mình: ${rule.id}`);assert.ok(groupIds.has(rule.group),rule.id);}
const signatures=initialRules.map(r=>[...r.conditions].sort().join('&')+'->'+r.conclusion);assert.equal(new Set(signatures).size,signatures.length,'Trùng nội dung luật');
const reachable=new Set(observations);let changed=true;while(changed){changed=false;for(const r of initialRules)if(r.conditions.every(id=>reachable.has(id))&&!reachable.has(r.conclusion)){reachable.add(r.conclusion);changed=true;}}
for(const id of outputs)assert.ok(reachable.has(id),`Kết luận không thể đạt tới: ${id}`);
const covered=new Set(groups.flatMap(g=>g.questions));for(const id of observations)assert.ok(covered.has(id),`Dấu hiệu chưa được hỏi: ${id}`);
for(const g of groups){assert.ok(g.questions.length>=5,g.id);for(const id of g.questions)assert.ok(observations.has(id),`${g.id}: ${id}`);assert.ok(articles.some(a=>a.id===g.guide),`Thiếu bài liên quan: ${g.id}`);}
for(const a of articles){assert.ok(groupIds.has(a.group),a.id);assert.ok(a.steps.length>=4,a.id);for(const [title,text] of a.steps){assert.ok(title.length>5);assert.ok(text.length>25);}assert.ok(a.source?.url?.startsWith('https://'),`Thiếu nguồn: ${a.id}`);assert.ok(['support.microsoft.com','support.apple.com'].includes(new URL(a.source.url).hostname),a.id);}
assert.equal(new Set(faqs.map(([q])=>q)).size,faqs.length);
console.log(JSON.stringify({groups:groups.length,observations:propositions.length,conclusions:conclusions.length,propositions:atoms.size,rules:initialRules.length,articles:articles.length,faq:faqs.length,validation:'passed'},null,2));
