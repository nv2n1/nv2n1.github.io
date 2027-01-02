---
title: "mkpop3dcert(8)"
name: "mkpop3dcert"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkpop3dcert/"
description: "mkpop3dcert – create a test SSL certificate for POP3 over SSL"
---

<p>mkpop3dcert – create a test SSL certificate for POP3 over SSL</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/mkpop3dcert</code></pre><h2>DESCRIPTION</h2>
<p>POP3 over SSL requires a valid, signed, X.509 certificate. The default location for the certificate file is /etc/courier/pop3d.pem. <b>mkpop3dcert</b> generates a self-signed X.509 certificate, mainly for testing. For production use the X.509 certificate must be signed by a recognized certificate authority, in order for mail clients to accept the certificate.</p>
<p>/etc/courier/pop3d.pem must be owned by the courier user and have no group or world permissions. The <b>mkpop3dcert</b> command will enforce this. To prevent an unfortunate accident, <b>mkpop3dcert</b> will not work if <b>/etc/courier/pop3d.pem</b> already exists.</p>
<p><b>mkpop3dcert</b> requires OpenSSL to be installed.</p> <h2>FILES</h2>
<p>/etc/courier/pop3d.pem</p>
<p>X.509 certificate.</p>
<p>/etc/courier/pop3d.cnf</p>
<p>Parameters used by OpenSSL to create the X.509 certificate.</p> <h2>SEE ALSO</h2>
<p><b></b><b>courier</b>(8)[1]</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>courier</b>(8)</dd>
</dl>
<p>https://www.courier-mta.org/courier.html</p>
