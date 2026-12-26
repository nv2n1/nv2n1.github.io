---

title: "docker-container-top(1)"
name: "docker-container-top"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-top/"
description: "docker-container-top – Display the running processes of a container"
---

<p>docker-container-top – Display the running processes of a container</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container top CONTAINER [ps OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Display the running process of the container. ps-OPTION can be any of the options you would pass to a Linux ps command.</p>

<p>All displayed information is from host's point of view.</p>

 <h2>EXAMPLES</h2>
<p>Run <b>docker container top</b> with the ps option of -x:</p>

<pre>$ docker container top 8601afda2b -x
PID      TTY       STAT       TIME         COMMAND
16623    ?         Ss         0:00         sleep 99999
</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
