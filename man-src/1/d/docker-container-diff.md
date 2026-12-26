---

title: "docker-container-diff(1)"
name: "docker-container-diff"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-diff/"
description: "docker-container-diff – Inspect changes to files or directories on a container's filesystem"
---

<p>docker-container-diff – Inspect changes to files or directories on a container's filesystem</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container diff CONTAINER</code></pre><h2>DESCRIPTION</h2>
<p>List the changed files and directories in a container᾿s filesystem since the container was created. Three different types of change are tracked:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Symbol</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>A</b></td> <td>A file or directory was added</td> </tr> <tr> <td><b>D</b></td> <td>A file or directory was deleted</td> </tr> <tr> <td><b>C</b></td> <td>A file or directory was changed</td> </tr>
</table>

<p>You can use the full or shortened container ID or the container name set using <b>docker run --name</b> option.</p>

 <h2>EXAMPLES</h2>
<p>Inspect the changes to an <b>nginx</b> container:</p>

<pre>$ docker diff 1fdfd1f54c1b
C /dev
C /dev/console
C /dev/core
C /dev/stdout
C /dev/fd
C /dev/ptmx
C /dev/stderr
C /dev/stdin
C /run
A /run/nginx.pid
C /var/lib/nginx/tmp
A /var/lib/nginx/tmp/client_body
A /var/lib/nginx/tmp/fastcgi
A /var/lib/nginx/tmp/proxy
A /var/lib/nginx/tmp/scgi
A /var/lib/nginx/tmp/uwsgi
C /var/log/nginx
A /var/log/nginx/access.log
A /var/log/nginx/error.log
</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
