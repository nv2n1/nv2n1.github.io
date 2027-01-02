---
title: "spectool_raw(1)"
name: "spectool_raw"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spectool_raw/"
description: "spectool_raw – Utility for developing other tools using the Wi-Spy"
---

<p>spectool_raw – Utility for developing other tools using the Wi-Spy</p> <h2>SYNOPSIS</h2>
<pre><code>spectool_raw [-n network server] [-b]</code></pre><h2>DESCRIPTION</h2>
<p><b>spectool_raw</b> is a simple tool which extracts data from the Wi-Spy device. It can be used to create other tools or scripts.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-h</b> <b>--help</b> </dt> 
<dd>Show summary of options.</dd> 
<dt><b>-n tcp://host:port</b> <b>--net tcp://host:port</b> </dt> 
<dd>Connect to network server instead of local USB devices.</dd> 
<dt><b>-b</b> <b>--broadcast</b> </dt> 
<dd>Listen for (and connect to) broadcast servers instead of using local USB devices.</dd>
</dl> <h2>SEE ALSO</h2>
<p>spectool_gtk (1), spectool_curses (1), spectool_net (1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Francois Marier &lt;francois@debian.org&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
