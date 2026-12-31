---
title: "axctl(8)"
name: "axctl"
section: "8"
letter: "a"
url: "/docs/linux/man/8-axctl/"
description: "axctl – Configure/Kill running AX.25 connections."
---

<p>axctl – Configure/Kill running AX.25 connections.</p> <h2>SYNOPSIS</h2>
<pre><code>axctl [-v] port dest src window|t1|t2|t3|n2|idle|paclen|kill [parm]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>axctl</b> command is designed to be a multi-function command that allows miscellaneous commands to be issued to the Linux AX.25 protocol layer for existing AX.25 connections. The connection is uniquely identified via the combination of port, destination callsign and source callsign, with that information the kernel is able to change the parameters, or abort the connection.</p>
<p>Many of the options are similar to those found in <b>axparms</b> and perform the same function. Only one parameter may be changed on each invocation of <b>axctl.</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Displays the version number.</dd> 
<dt><b>window window</b></dt> 
<dd>Sets the window size for the AX.25 connection.</dd> 
<dt><b>t1 t1-timeout</b></dt> 
<dd>Sets the initial T1 timeout value for the AX.25 connection, the value is given in seconds.</dd> 
<dt><b>t2 t2-timeout</b></dt> 
<dd>Sets the T2 timeout value for the AX.25 connection, the value is given in seconds.</dd> 
<dt><b>t3 t3-timeout</b></dt> 
<dd>Sets the T3 timeout value for the AX.25 connected, the value is given in seconds.</dd> 
<dt><b>n2 n2-count</b></dt> 
<dd>Sets the maximum number of tries for the AX.25 connection.</dd> 
<dt><b>idle idle-timeout</b></dt> 
<dd>Sets the value for the idle timer for the AX.25 connection, the value is in minutes.</dd> 
<dt><b>paclen paclength</b></dt> 
<dd>Sets the maximum packet length that may be transmitted on the AX.25 connection.</dd> 
<dt><b>kill</b></dt> 
<dd>Will abort an existing AX.25 connection.</dd>
</dl> <h2>FILES</h2>
<p>/etc/ax25/axports</p> <h2>SEE ALSO</h2>
<p><b>call</b>(1), <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b><a href="/docs/linux/man/8-axparms/">axparms</a></b>(8), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5).</p> <h2>AUTHORS</h2>
<pre>Joerg Reuter DL1BKE &lt;jreuter@poboxes.com&gt;</pre>
