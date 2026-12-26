---

title: "docker-container-unpause(1)"
name: "docker-container-unpause"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-unpause/"
description: "docker-container-unpause – Unpause all processes within one or more containers"
---

<p>docker-container-unpause – Unpause all processes within one or more containers</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container unpause CONTAINER [CONTAINER...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>docker container unpause</b> command un-suspends all processes in a container. On Linux, it does this using the freezer cgroup.</p>

<p>See the freezer cgroup documentation ⟨https://www.kernel.org/doc/Documentation/cgroup-v1/freezer-subsystem.txt⟩ for further details.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
