---

title: "docker-logout(1)"
name: "docker-logout"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-logout/"
description: "docker-logout – Log out from a registry"
---

<p>docker-logout – Log out from a registry</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker logout [SERVER]</code></pre><h2>DESCRIPTION</h2>
<p>Log out of a Docker Registry located on the specified <b>SERVER</b>. You can specify a URL or a <b>hostname</b> for the <b>SERVER</b> value. If you do not specify a <b>SERVER</b>, the command attempts to log you out of Docker's public registry located at <b>https://registry-1.docker.io/</b> by default.</p>

  <h2>Log out from a registry on your localhost</h2>
<pre># docker logout localhost:8080
</pre>

 <h2>See also</h2>
<p><b><a href="/docs/linux/man/1-docker-login/">docker-login</a>(1)</b> to log in to a registry.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
