---
title: "podman-container-cleanup(1)"
name: "podman-container-cleanup"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-cleanup/"
description: "podman-container-cleanup – Clean up the container's network and mountpoints"
---

<p>podman-container-cleanup – Clean up the container's network and mountpoints</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman container cleanup [options] container [container ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman container cleanup</b> cleans up exited <i>containers</i> by removing all mountpoints and network configurations from the host. The <i>container name</i> or <i>ID</i> can be used. The cleanup command does not remove the <i>containers</i>. Running <i>containers</i> are not cleaned up. <br/> Sometimes container mount points and network stacks can remain if the podman command was killed or the <i>container</i> ran in daemon mode. This command is automatically executed when <i>containers</i> are run in daemon mode by the <b>conmon process</b> when the <i>container</i> exits.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Clean up all <i>containers</i>. <br/> The default is <b>false</b>. <br/> <i>IMPORTANT: This OPTION does not need a container name or ID as input argument.</i></p>
 <h3><b>--exec</b>=<i>session</i></h3>
<p>Clean up an exec session for a single <i>container</i>. It can only be specified if a single <i>container</i> is being cleaned up (conflicts with <b>--all</b> as such). If <b>--rm</b> is not specified, temporary files for the exec session are cleaned up; if it is, the exec session is removed from the <i>container</i>. <br/> *IMPORTANT: Conflicts with <b>--rmi</b> as the container is not being cleaned up so the image cannot be removed.*</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the <i>container ID</i> or <i>name</i>, use the last created <i>container</i>. The default is <b>false</b>. <i>IMPORTANT: This OPTION is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines. This OPTION does not need a container name or ID as input argument.</i></p>
 <h3><b>--rm</b></h3>
<p>After cleanup, remove the <i>container</i> entirely. <br/> The default is <b>false</b>.</p>
 <h3><b>--rmi</b></h3>
<p>After cleanup, remove the image entirely. <br/> The default is <b>false</b>.</p>
 <h2>EXAMPLES</h2>
<p>Clean up the container &quot;mywebserver&quot;.</p>

<pre>$ podman container cleanup mywebserver
</pre>

<p>Clean up the containers with the names &quot;mywebserver&quot;, &quot;myflaskserver&quot;, &quot;860a4b23&quot;.</p>

<pre>$ podman container cleanup mywebserver myflaskserver 860a4b23
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-container(1)</b>, <b>conmon(8)</b></p>
 <h2>HISTORY</h2>
<p>Jun 2018, Originally compiled by Dan Walsh dwalsh@redhat.com ⟨mailto:dwalsh@redhat.com⟩</p>
