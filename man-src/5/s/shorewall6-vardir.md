---
title: "shorewall6-vardir(5)"
name: "shorewall6-vardir"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-vardir/"
description: "vardir – Shorewall file"
---

<p>vardir – Shorewall file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/vardir</code></pre><h2>DESCRIPTION</h2>
<p>This file does not exist by default. You may create the file if you want to change the directory used by Shorewall to store state information, including compiled firewall scripts. By default, the directory used is /var/lib/shorewall/ for IPv4 and /var/lib/shorewall6/ for IPv6</p>
<p>The file contains a single variable assignment:</p>
<p><b>VARDIR=</b><i>directory</i></p>
<p>where <i>directory</i> is the name of a directory. If you add this file, you should copy the files from /var/lib/shorewall to the new directory before performing a <b>shorewall restart</b>.</p> <h2>EXAMPLE</h2>
<p>VARDIR=/root/shorewall</p> <h2>FILES</h2>
<p>/etc/shorewall/vardir</p>
<p>/etc/shorewall6/vardir</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p>
