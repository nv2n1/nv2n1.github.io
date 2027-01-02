---
title: "bluemon-query(1)"
name: "bluemon-query"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluemon-query/"
description: "bluemon-query – Query the state of and send commands to bluemon(1)"
---

<p>bluemon-query – Query the state of and send commands to bluemon(1)</p> <h2>SYNOPSIS</h2>
<pre><code>bluemon-query [&lt;address&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bluemon-query</b> command.</p>
<p><b>bluemon-query</b> sends queries to the bluemon(1) program over DBUS.</p>
 <h2>QUERIES</h2>
<p>running <b>bluemon-query</b> with no arguments will cause it to query for the first connected device. Giving the parameter of a bluetooth ID will query for that ID. It will print the ID and signal strength if connected.</p>
 <h2>SEE ALSO</h2>
<p>bluemon (1), bluemon-client(1), bluemon-dbus(7).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthew Johnson &lt;debian@matthew.ath.cx&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
