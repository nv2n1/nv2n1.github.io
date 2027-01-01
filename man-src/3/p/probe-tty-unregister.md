---
title: "probe::tty.unregister(3)"
name: "probe-tty-unregister"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-tty-unregister/"
description: "probe::tty.unregister – Called when a tty device is being unregistered"
---

<p>probe::tty.unregister – Called when a tty device is being unregistered</p> <h2>SYNOPSIS</h2>
<pre><code>tty.unregister </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>the driver .dev_name name</p>
<p><i>index</i></p>
<p>the tty index requested</p>
<p><i>module</i></p>
<p>the module name</p>
<p><i>driver_name</i></p>
<p>the driver name</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tty</i>(3stap)</p>
