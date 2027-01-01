---
title: "probe::netdev.hard_transmit(3)"
name: "probe-netdev-hard_transmit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-netdev-hard_transmit/"
description: "probe::netdev.hard_transmit – Called when the devices is going to TX (hard)"
---

<p>probe::netdev.hard_transmit – Called when the devices is going to TX (hard)</p> <h2>SYNOPSIS</h2>
<pre><code>netdev.hard_transmit </code></pre><h2>VALUES</h2>
<p><i>protocol</i></p>
<p>The protocol used in the transmission</p>
<p><i>dev_name</i></p>
<p>The device scheduled to transmit</p>
<p><i>length</i></p>
<p>The length of the transmit buffer.</p>
<p><i>truesize</i></p>
<p>The size of the data to be transmitted.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::networking</i>(3stap)</p>
