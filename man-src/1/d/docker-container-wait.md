---

title: "docker-container-wait(1)"
name: "docker-container-wait"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-wait/"
description: "docker-container-wait – Block until one or more containers stop, then print their exit codes"
---

<p>docker-container-wait – Block until one or more containers stop, then print their exit codes</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container wait CONTAINER [CONTAINER...]</code></pre><h2>DESCRIPTION</h2>
<p>Block until a container stops, then print its exit code.</p>

 <h2>EXAMPLES</h2>
<pre>$ docker run -d fedora sleep 99
079b83f558a2bc52ecad6b2a5de13622d584e6bb1aea058c11b36511e85e7622
$ docker container wait 079b83f558a2bc
0
</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
