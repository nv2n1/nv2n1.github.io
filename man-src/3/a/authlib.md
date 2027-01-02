---
title: "authlib(3)"
name: "authlib"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authlib/"
description: "authlib – Courier Authentication Library"
---

<p>authlib – Courier Authentication Library</p> <h2>SYNOPSIS</h2>
<pre><code>courierauthconfig [[--ldflags] | [--cppflags]]</code></pre><h2>DESCRIPTION</h2>
<p>The Courier authentication library consists of two libraries:</p>
<p>-lcourierauth</p>
<p>Authentication functions.</p>
<p>-lcourierauthsasl</p>
<p>SASL authentication functions.</p>
<p><b>courierauthconfig --cppflags</b> produces on standard output any necessary compiler flags that are needed to access the courierauth.h and the courierauthsasl.h header files. <b>courierauthconfig --ldflags</b> produces on standard output any necessary compiler flags that are needed to link against the courierauth or courierauthsasl libraries.</p> <h2>SEE ALSO</h2>
<p><b></b><b>auth_meta</b>(3)[1], <b></b><b>auth_generic_meta</b>(3)[2], <b></b><b>auth_login_meta</b>(3)[3], <b></b><b>auth_getuserinfo_meta</b>(3)[4], <b></b><b>auth_enumerate</b>(3)[5], <b></b><b>auth_mkhomedir</b>(3)[6], <b></b><b>auth_passwd</b>(3)[7], <b></b><b>auth_sasl</b>(3)[8].</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>auth_meta</b>(3)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/auth_meta.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>auth_generic_meta</b>(3)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/auth_generic.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b>auth_login_meta</b>(3)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/auth_login.html</p>
<dl> 
<dt> 4.</dt> 
<dd><b>auth_getuserinfo_meta</b>(3)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/auth_getuserinfo.html</p>
<dl> 
<dt> 5.</dt> 
<dd><b>auth_enumerate</b>(3)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/auth_enumerate.html</p>
<dl> 
<dt> 6.</dt> 
<dd><b>auth_mkhomedir</b>(3)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/auth_mkhomedir.html</p>
<dl> 
<dt> 7.</dt> 
<dd><b>auth_passwd</b>(3)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/auth_passwd.html</p>
<dl> 
<dt> 8.</dt> 
<dd><b>auth_sasl</b>(3)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/auth_sasl.html</p>
