---
title: "mheardd(8)"
name: "mheardd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mheardd/"
description: "mheardd – collect information about packet activity"
---

<p>mheardd – collect information about packet activity</p> <h2>SYNOPSIS</h2>
<pre><code>mheardd [-f] [-l] [-n number] [-p [!]port1[,port2,..]] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>Mheardd</b> is a daemon that collects the statistics about the activity on all the AX.25 channels that are configured. The list generated is available for viewing by the <b><a href="/docs/linux/man/1-mheard/">mheard</a></b>(1) program. The information collected is a superset of the information normally collected by similar mheard programs and this is reflected in the options available for the viewing program. Logging to the system log file may be enabled which will enable monitoring of pathalogical conditions, for example invalid frame types and invalid/unknown protocol IDs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Deletes the existing mheard logging file at program startup, this is not the default.</dd> 
<dt><b>-l</b></dt> 
<dd>Enables logging to the system log file. The default is off.</dd> 
<dt><b>-n number</b></dt> 
<dd>Sets the number of entries in the activity list file, the default is 100. The minimum value allowed is 10 and the maximum is 1000.</dd> 
<dt><b>-p [!]port1[,port2,..]</b></dt> 
<dd>With -p, you instruct mheardd to only listen on specified ax25 ports. You may give more ports, separated by ','. If you introduce the port(s) by a leading '!', then mheardd will listen on all ports except those you specified.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>FILES</h2>
<p>/var/ax25/mheard/mheard.dat <br/> /etc/ax25/axports</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mheard/">mheard</a></b>(1), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4).</p> <h2>AUTHOR</h2>
<p>Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;</p>
