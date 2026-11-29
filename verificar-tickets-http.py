import json, ssl, urllib.request, urllib.error, http.cookiejar, time
base='https://localhost:8080/StayHub'
jar=http.cookiejar.CookieJar()
opener=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar),urllib.request.HTTPSHandler(context=ssl.create_default_context(cafile='.local-security/certificados/ca.pem')))
def call(name,path,body=None,headers=None):
    req=urllib.request.Request(base+path,data=body,headers=headers or {})
    start=time.monotonic()
    try: r=opener.open(req,timeout=15)
    except urllib.error.HTTPError as e: r=e
    except urllib.error.URLError as e:
        print(json.dumps({'case':name,'transport_error':str(e.reason),'seconds':round(time.monotonic()-start,3)})); return b''
    data=r.read()
    selected={k:v for k,v in r.headers.items() if k.lower() in ['strict-transport-security','content-security-policy','x-content-type-options','x-frame-options','referrer-policy']}
    print(json.dumps({'case':name,'status':r.code,'seconds':round(time.monotonic()-start,3),'headers':selected,'body':data.decode(errors='replace')[:250] if name!='csrf' else '[token omitido]'},ensure_ascii=False))
    return data
token=json.loads(call('csrf','/api/seguridad/csrf'))['token']
print(json.dumps({'cookies':[{'secure':c.secure,'httponly':c.has_nonstandard_attr('HttpOnly'),'samesite':c.get_nonstandard_attr('SameSite')} for c in jar]}))
call('SOAP sin credencial','/soap/integracion-pms?wsdl')
call('Reservas sin sesion','/api/reservas/mias')
call('Login sin CSRF','/api/usuarios/login',b'{}',{'Content-Type':'application/json'})
call('Login con origen externo','/api/usuarios/login',b'{}',{'Content-Type':'application/json','X-CSRF-Token':token,'Origin':'https://evil.example'})
call('Cuerpo mayor a 1 MiB','/api/usuarios/login',b' '*1048577,{'Content-Type':'application/json','X-CSRF-Token':token})
for i in range(1,8):
    call('Login invalido intento '+str(i),'/api/usuarios/login',json.dumps({'email':'security-test-nonexistent@example.invalid','password':'Invalid-security-test-123'}).encode(),{'Content-Type':'application/json','X-CSRF-Token':token})
