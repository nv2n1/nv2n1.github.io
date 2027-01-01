---
title: "probe::netdev.change_mac(3)"
name: "probe-netdev-change_mac"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-netdev-change_mac/"
description: "probe::netdev.change_mac – Called when the netdev_name has the MAC changed"
---

<p>probe::netdev.change_mac – Called when the netdev_name has the MAC changed</p> <h2>SYNOPSIS</h2>
<pre><code>netdev.change_mac </code></pre><h2>VALUES</h2>
<p><i>mac_len</i></p>
<p>The MAC length</p>
<p><i>dev_name</i></p>
<p>The device that will have the MAC changed</p>
<p><i>new_mac</i></p>
<p>The new MAC address</p>
<p><i>old_mac</i></p>
<p>The current MAC address</p> <h2>SEE ALSO0</h2>
<p><i>tapset::networking</i>(3stap)</p>
