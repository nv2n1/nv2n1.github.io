---
title: "probe::netdev.receive(3)"
name: "probe-netdev-receive"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-netdev-receive/"
description: "probe::netdev.receive – Data received from network device."
---

<p>probe::netdev.receive – Data received from network device.</p> <h2>SYNOPSIS</h2>
<pre><code>netdev.receive </code></pre><h2>VALUES</h2>
<p><i>dev_name</i></p>
<p>The name of the device. e.g: eth0, ath1.</p>
<p><i>length</i></p>
<p>The length of the receiving buffer.</p>
<p><i>protocol</i></p>
<p>Protocol of received packet.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::networking</i>(3stap)</p>
