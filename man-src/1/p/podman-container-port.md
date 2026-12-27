---
title: "podman-container-port(1)"
name: "podman-container-port"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-port/"
description: "podman-port – List port mappings for a container"
---

<p>podman-port – List port mappings for a container</p>
 <h2>SYNOPSIS</h2>
<p>podman port [options] container [private-port[/proto]]</p><p>podman container port [options] container [private-port[/proto]]</p><h2>DESCRIPTION</h2>
<p>List port mappings for the <i>container</i> or look up the public-facing port that is NAT-ed to the <i>private-port</i>.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>List all known port mappings for running containers; when using this option, container names or private ports/protocols filters cannot be used.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>EXAMPLE</h2>
<p>List all port mappings:</p>

<pre># podman port -a
b4d2f05432e482e017b1a4b2eae15fa7b4f6fb7e9f65c1bde46294fdef285906
80/udp -&gt; 0.0.0.0:44327
80/tcp -&gt; 0.0.0.0:44327
#
</pre>

<p>List port mappings for a specific container:</p>

<pre># podman port b4d2f054
80/udp -&gt; 0.0.0.0:44327
80/tcp -&gt; 0.0.0.0:44327
#
</pre>

<p>List the specified port mappings for a specific container:</p>

<pre># podman port b4d2f054 80
 0.0.0.0:44327
#
</pre>

<p>List the port mappings for a specific container for port 80 and the tcp protocol:</p>

<pre># podman port b4d2f054 80/tcp
0.0.0.0:44327
#
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-inspect(1)</b></p>
 <h2>HISTORY</h2>
<p>January 2018, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
