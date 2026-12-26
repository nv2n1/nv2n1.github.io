---

title: "docker-container-kill(1)"
name: "docker-container-kill"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-kill/"
description: "docker-container-kill – Kill one or more running containers"
---

<p>docker-container-kill – Kill one or more running containers</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container kill [OPTIONS] CONTAINER [CONTAINER...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>docker kill</b> subcommand kills one or more containers. The main process inside the container is sent <b>SIGKILL</b> signal (default), or the signal that is specified with the <b>--signal</b> option. You can reference a container by its ID, ID-prefix, or name.</p>

<p>The <b>--signal</b> flag sets the system call signal that is sent to the container. This signal can be a signal name in the format <b>SIG&lt;NAME&gt;</b>, for instance <b>SIGINT</b>, or an unsigned number that matches a position in the kernel's syscall table, for instance <b>2</b>.</p>

<p>While the default (<b>SIGKILL</b>) signal will terminate the container, the signal set through <b>--signal</b> may be non-terminal, depending on the container's main process. For example, the <b>SIGHUP</b> signal in most cases will be non-terminal, and the container will continue running after receiving the signal.</p>

 
<p><b>Note</b></p>

<p><b>ENTRYPOINT</b> and <b>CMD</b> in the <i>shell</i> form run as a child process of <b>/bin/sh -c</b>, which does not pass signals. This means that the executable is not the container’s PID 1 and does not receive Unix signals.</p>
 
 <h2>OPTIONS</h2>
<p><b>-s</b>, <b>--signal</b>=&quot;&quot; 	Signal to send to the container</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
