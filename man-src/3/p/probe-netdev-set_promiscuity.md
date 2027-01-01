---
title: "probe::netdev.set_promiscuity(3)"
name: "probe-netdev-set_promiscuity"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-netdev-set_promiscuity/"
description: "probe::netdev.set_promiscuity – Called when the device enters/leaves promiscuity"
---

<p>probe::netdev.set_promiscuity – Called when the device enters/leaves promiscuity</p> <h2>SYNOPSIS</h2>
<pre><code>netdev.set_promiscuity </code></pre><h2>VALUES</h2>
<p><i>disable</i></p>
<p>If the device is leaving promiscuity mode</p>
<p><i>inc</i></p>
<p>Count the number of promiscuity openers</p>
<p><i>enable</i></p>
<p>If the device is entering promiscuity mode</p>
<p><i>dev_name</i></p>
<p>The device that is entering/leaving promiscuity mode</p> <h2>SEE ALSO0</h2>
<p><i>tapset::networking</i>(3stap)</p>
