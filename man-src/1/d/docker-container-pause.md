---

title: "docker-container-pause(1)"
name: "docker-container-pause"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-pause/"
description: "docker-container-pause – Pause all processes within one or more containers"
---

<p>docker-container-pause – Pause all processes within one or more containers</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container pause CONTAINER [CONTAINER...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>docker container pause</b> command suspends all processes in the specified containers. On Linux, this uses the freezer cgroup. Traditionally, when suspending a process the <b>SIGSTOP</b> signal is used, which is observable by the process being suspended. With the freezer cgroup the process is unaware, and unable to capture, that it is being suspended, and subsequently resumed. On Windows, only Hyper-V containers can be paused.</p>

<p>See the freezer cgroup documentation ⟨https://www.kernel.org/doc/Documentation/cgroup-v1/freezer-subsystem.txt⟩ for further details.</p>

<p><b><a href="/docs/linux/man/1-docker-container-unpause/">docker-container-unpause</a>(1)</b> to unpause all processes within a container.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
