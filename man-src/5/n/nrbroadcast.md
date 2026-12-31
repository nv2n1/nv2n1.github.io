---
title: "nrbroadcast(5)"
name: "nrbroadcast"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nrbroadcast/"
description: "nrbroadcast – NET/ROM routing broadcast configuration file."
---

<p>nrbroadcast – NET/ROM routing broadcast configuration file.</p> <h2>DESCRIPTION</h2>
<p><b>Nrbroadcast</b> is an ASCII file that contains information about each of the physical AX.25 ports that are to have NET/ROM routing broadcasts transmitted from them.</p>
<p>Each line has the following format, each field being delimited by white space:</p>

<p>port minobs defqual worstqual verbose</p>
<p>The field descriptions are:</p>
 <dl> 
<dt><b>port</b></dt> 
<dd>the port name of the AX.25 port to broadcast on.</dd> 
<dt><b>minobs</b></dt> 
<dd>this is the minimum obsolescence count of a routing table entry to be broadcast on this port.</dd> 
<dt><b>defqual</b></dt> 
<dd>this is the default quality of an incoming routing broadcast from an unknown neighbour.</dd> 
<dt><b>worstqual</b></dt> 
<dd>this is the worst quality node received from a routing broadcast that will be added to our routing table.</dd> 
<dt><b>verbose</b></dt> 
<dd>whether the routes to all of my nodes in my routing table, or just the nodes resident on my machine are to be broadcast.</dd>
</dl> <h2>FILES</h2>
<p>/etc/ax25/nrbroadcast <br/> /etc/ax25/axports</p> <h2>SEE ALSO</h2>
<p><b>call</b>(1), <b><a href="/docs/linux/man/4-netrom/">netrom</a></b>(4), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b><a href="/docs/linux/man/8-netromd/">netromd</a></b>(8), <b><a href="/docs/linux/man/8-nrparms/">nrparms</a></b>(8).</p>
