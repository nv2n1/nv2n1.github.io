---

title: "docker-container-stop(1)"
name: "docker-container-stop"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-stop/"
description: "docker-container-stop – Stop one or more running containers"
---

<p>docker-container-stop – Stop one or more running containers</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container stop [OPTIONS] CONTAINER [CONTAINER...]</code></pre><h2>DESCRIPTION</h2>
<p>Stop a container (Send SIGTERM, and then SIGKILL after grace period)</p>

 <h2>OPTIONS</h2>
<p><b>-s</b>, <b>--signal</b>=&quot;&quot; 	Signal to send to the container</p>

<p><b>-t</b>, <b>--timeout</b>=0 	Seconds to wait before killing the container</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
