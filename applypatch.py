import sys,struct,zlib,hashlib
a=open(sys.argv[1],'rb').read();z=zlib.decompress(open(sys.argv[2],'rb').read());p=0;o=[]
while p<len(z):
    t,q,n=struct.unpack_from('<BQQ',z,p);p+=17
    if t:o.append(a[q:q+n])
    else:o.append(z[p:p+n]);p+=n
r=b''.join(o);assert hashlib.sha256(r).hexdigest()==sys.argv[4],'the result is not the expected file'
open(sys.argv[3],'wb').write(r);print('ok',len(r))
