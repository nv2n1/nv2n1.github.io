---
title: "podman-quadlet-print(1)"
name: "podman-quadlet-print"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-quadlet-print/"
description: "podman-quadlet-print – Display the contents of a quadlet"
---

<p>podman-quadlet-print – Display the contents of a quadlet</p>
 <h2>SYNOPSIS</h2>
<p>podman quadlet print quadlet</p><p>podman quadlet cat quadlet</p><h2>DESCRIPTION</h2>
<p>Print the contents of a Quadlet, displaying the file including all comments.</p>
 <h2>EXAMPLES</h2>
<p>Using <b>podman quadlet print</b> to display the contents of a quadlet named <b>myquadlet.container</b>:</p>

<pre>$ podman quadlet print myquadlet.container
[Container]
Image=alpine
Exec=sh -c &quot;echo LIFECYCLE TEST STARTED; trap 'exit' SIGTERM; while :; do echo running; sleep 1; done&quot;
LogDriver=passthrough
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-quadlet(1)</b>, <b>podman-systemd.unit(5)</b></p>
