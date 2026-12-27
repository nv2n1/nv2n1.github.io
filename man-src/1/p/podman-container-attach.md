---
title: "podman-container-attach(1)"
name: "podman-container-attach"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-attach/"
description: "podman-attach – Attach to a running container"
---

<p>podman-attach – Attach to a running container</p>
 <h2>SYNOPSIS</h2>
<p>podman attach [options] container</p><p>podman container attach [options] container</p><h2>DESCRIPTION</h2>
<p><b>podman attach</b> attaches to a running <i>container</i> using the <i>container's name</i> or <i>ID</i>, to either view its ongoing output or to control it interactively. <br/> The <i>container</i> can be detached from (and leave it running) using a configurable key sequence. The default sequence is <b>ctrl-p,ctrl-q</b>. Configure the keys sequence using the <b>--detach-keys</b> OPTION, or specifying it in the <b>containers.conf</b> file: see <b>containers.conf(5)</b> for more information.</p>
 <h2>OPTIONS</h2> <h3><b>--detach-keys</b>=<i>sequence</i></h3>
<p>Specify the key sequence for detaching a container. Format is a single character <b>[a-Z]</b> or one or more <b>ctrl-&lt;value&gt;</b> characters where <b>&lt;value&gt;</b> is one of: <b>a-z</b>, <b>@</b>, <b>^</b>, <b>[</b>, <b>,</b> or <b>_</b>. Specifying &quot;&quot; disables this feature. The default is <i>ctrl-p,ctrl-q</i>.</p>

<p>This option can also be set in <b>containers.conf</b>(5) file.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--no-stdin</b></h3>
<p>Do not attach STDIN. The default is <b>false</b>.</p>
 <h3><b>--sig-proxy</b></h3>
<p>Proxy received signals to the container process. SIGCHLD, SIGURG, SIGSTOP, and SIGKILL are not proxied.</p>

<p>The default is <b>true</b>.</p>
 <h2>EXAMPLES</h2>
<p>Attach to a container called &quot;foobar&quot;.</p>

<pre>$ podman attach foobar
</pre>

<p>Attach to the latest created container. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>

<pre>$ podman attach --latest
</pre>

<p>Attach to a container that start with the ID &quot;1234&quot;.</p>

<pre>$ podman attach 1234
</pre>

<p>Attach to a container without attaching STDIN.</p>

<pre>$ podman attach --no-stdin foobar
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-exec(1)</b>, <b>podman-run(1)</b>, <b>containers.conf(5)</b></p>
