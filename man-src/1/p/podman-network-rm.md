---
title: "podman-network-rm(1)"
name: "podman-network-rm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-network-rm/"
description: "podman-network-rm – Remove one or more networks"
---

<p>podman-network-rm – Remove one or more networks</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman network rm [options] [network...]</code></pre><h2>DESCRIPTION</h2>
<p>Delete one or more Podman networks.</p>
 <h2>OPTIONS</h2> <h3><b>--force</b>, <b>-f</b></h3>
<p>The <b>force</b> option removes all containers that use the named network. If the container is running, the container is stopped and removed.</p>
 <h3><b>--time</b>, <b>-t</b>=<i>seconds</i></h3>
<p>Seconds to wait before forcibly stopping the running containers that are using the specified network. The --force option must be specified to use the --time option. Use -1 for infinite wait.</p>
 <h2>EXAMPLES</h2>
<p>Delete specified network:</p>

<pre># podman network rm podman9
podman9
</pre>

<p>Delete specified network and all containers associated with the network:</p>

<pre># podman network rm -f fred
fred
</pre>

<p>Delete specified network and all containers associated with the network after waiting up to 15 seconds:</p>

<pre># podman network rm --force --time 15 fred
fred
</pre>
 <h2>Exit Status</h2>
<p><b>0</b> All specified networks removed</p>

<p><b>1</b> One of the specified networks did not exist, and no other failures</p>

<p><b>2</b> The network is in use by a container or a Pod</p>

<p><b>125</b> The command fails for any other reason</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-network(1)</b></p>
 <h2>HISTORY</h2>
<p>August 2019, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
