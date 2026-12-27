---
title: "podman-container-kill(1)"
name: "podman-container-kill"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-kill/"
description: "podman-kill – Kill the main process in one or more containers"
---

<p>podman-kill – Kill the main process in one or more containers</p>
 <h2>SYNOPSIS</h2>
<p>podman kill [options] [container ...]</p><p>podman container kill [options] [container ...]</p><h2>DESCRIPTION</h2>
<p>The main process inside each container specified is sent SIGKILL or any signal specified with the <b>--signal</b> option.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Signal all running and paused containers.</p>
 <h3><b>--cidfile</b>=<i>file</i></h3>
<p>Read container ID from the specified <i>file</i> and kill the container. Can be specified multiple times.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--signal</b>, <b>-s</b>=<b>signal</b></h3>
<p>Signal to send to the container. For more information on Linux signals, refer to <i><a href="/docs/linux/man/7-signal/">signal</a>(7)</i>. The default is <b>SIGKILL</b>.</p>
 <h2>EXAMPLE</h2>
<p>Kill container with a given name:</p>

<pre>podman kill mywebserver
</pre>

<p>Kill container with a given ID:</p>

<pre>podman kill 860a4b23
</pre>

<p>Terminate container by sending <b>TERM</b> signal:</p>

<pre>podman kill --signal TERM 860a4b23
</pre>

<p>Kill the latest container. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines):</p>

<pre>podman kill --latest
</pre>

<p>Terminate all containers by sending <b>KILL</b> signal:</p>

<pre>podman kill --signal KILL -a
</pre>

<p>Kill containers using ID specified in a given files:</p>

<pre>podman kill --cidfile /home/user/cidfile-1
podman kill --cidfile /home/user/cidfile-1 --cidfile ./cidfile-2
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-stop(1)</b></p>
 <h2>HISTORY</h2>
<p>September 2017, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
