---
title: "lircd-setup(8)"
name: "lircd-setup"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lircd-setup/"
description: "lircd-setup – Run setup commands in lirc_options.conf"
---

<p>lircd-setup – Run setup commands in lirc_options.conf</p> <h2>SYNOPSIS</h2>
<pre><code>lircd-setup &lt;config-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This program runs commands defined in the keys <i>code</i> and <i>code1</i> .. <i>code10</i> in the <i>modinit</i> section of the config file.</p>
<p>It's used as a one-shot service invoked before <b><a href="/docs/linux/man/8-lircd/">lircd</a>(8)</b> , running code which needs root privileges.</p>
<p>The config file defaults to /etc/lirc/lirc_options.conf if not given as command line argument.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lircd/">lircd</a>(8)</b></p>
