---
title: "probe::netdev.transmit(3)"
name: "probe-netdev-transmit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-netdev-transmit/"
description: "probe::netdev.transmit – Network device transmitting buffer"
---

<p>probe::netdev.transmit – Network device transmitting buffer</p> <h2>SYNOPSIS</h2>
<pre><code>netdev.transmit </code></pre><h2>VALUES</h2>
<p><i>truesize</i></p>
<p>The size of the data to be transmitted.</p>
<p><i>dev_name</i></p>
<p>The name of the device. e.g: eth0, ath1.</p>
<p><i>length</i></p>
<p>The length of the transmit buffer.</p>
<p><i>protocol</i></p>
<p>The protocol of this packet(defined in include/linux/if_ether.h).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::networking</i>(3stap)</p>
