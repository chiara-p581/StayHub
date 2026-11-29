const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync('../src/main/webapp/assets/js/pages/login-1.js','utf8');
const start=src.indexOf('    function destinoLocalSeguro');
const fn=src.slice(start,src.lastIndexOf('})();'));
const context={URL,location:{origin:'https://stayhub.test',pathname:'/StayHub/login.html'}};
vm.createContext(context);vm.runInContext(fn,context);
for(const value of ['index.html','https://evil.example','//evil.example','\\evil.example','javascript:alert(1)','%2F%2Fevil.example','%252F%252Fevil.example','no-autorizada.html']){
 const result=context.destinoLocalSeguro(value);
 console.log(JSON.stringify({ticket:'SEC-10',input:value,result,external:result?new URL(result,context.location.origin).origin!==context.location.origin:false}));
 assert.ok(!result||new URL(result,context.location.origin).origin===context.location.origin);
}
