---
title: "nodesave(8)"
name: "nodesave"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nodesave/"
description: "nodesave – Saves NET/ROM routing information"
---

<p>nodesave – Saves NET/ROM routing information</p> <h2>SYNOPSIS</h2>
<pre><code>nodesave [-p path] [-v] [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>Nodesave</b> saves the contents of the /proc filesystem entries for the NET/ROM routing tables. The output of the program is in the form of a Bourne shell script that calls <a href="/docs/linux/man/8-nrparms/">nrparms</a>(8) to recreate the NET/ROM routing information. If no filename is given on the command line, the program writes the script to stdout.</p>
<p>Typically <b>nodesave</b> would be used when taking a system off-air so that the NET/ROM routing may be quickly restored when the system is brought back on-line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p path</b></dt> 
<dd>Set the path to the nrparms binary. This only affects the output of the program. Default is /usr/sbin.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>FILES</h2>
<pre>/proc/net/nr_neigh
/proc/net/nr_nodes</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-netrom/">netrom</a></b>(4), <b><a href="/docs/linux/man/8-netromd/">netromd</a></b>(8), <b><a href="/docs/linux/man/8-nrparms/">nrparms</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Tomi Manninen OH2BNS &lt;oh2bns@sral.fi&gt;</p>
