---

title: "docker-container-stop(1)"
name: "docker-container-stop"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-stop/"
description: "docker-container-stop – Stop one or more running containers"
---

<p> docker-container-stop &#8211; Stop one or more running containers </p>
<h2>SYNOPSIS</h2>
<p> <code>docker container stop [OPTIONS] CONTAINER [CONTAINER&#8230;]</code> </p>
<h2>DESCRIPTION</h2>
<p> Stop a container (Send SIGTERM, and then SIGKILL after grace period) </p>
<h2>OPTIONS</h2>
<p> <code>-h</code>, <code>--help</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>help for stop</p>
<p> <code>-t</code>, <code>--time</code>=10 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Seconds to wait for stop before killing it</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</code> </p>
