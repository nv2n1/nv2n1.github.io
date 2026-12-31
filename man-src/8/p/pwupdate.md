---
title: "pwupdate(8)"
name: "pwupdate"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pwupdate/"
description: "pwupdate – updates passwd and shadow NIS map"
---

<p>pwupdate – updates passwd and shadow NIS map</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/yp/pwupdate [shadow]</code></pre><h2>DESCRIPTION</h2>
<p><b>pwupdate</b> is invoked by <b><a href="/docs/linux/man/8-rpc-yppasswdd/">rpc.yppasswdd</a></b>(8) after changing the password and it should update the passwd and shadow NIS map. Never run it by hand.</p> <h2>OPTIONS</h2>
<p><b>shadow</b></p>
<p>Normally, only the passwd map will be updated. With this option, <b>pwupdate</b> will update the shadow map, too.</p> <h2>FILES</h2>
<p>/etc/passwd, /etc/shadow</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpc-yppasswdd/">rpc.yppasswdd</a></b>(8), <b><a href="/docs/linux/man/8-ypserv/">ypserv</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Olaf Kirch &lt;okir@monad.swb.de&gt;, Thorsten Kukuk &lt;kukuk@suse.de&gt;</p>
