---
title: "atmloop(8)"
name: "atmloop"
section: "8"
letter: "a"
url: "/docs/linux/man/8-atmloop/"
description: "atmloop – get/set loopback mode of ATM interfaces"
---

<p>atmloop – get/set loopback mode of ATM interfaces</p> <h2>SYNOPSIS</h2>
<pre><code>atmloop -s [-l level] [-r level] [itf]
atmloop [itf]
atmloop -q [itf]
atmloop -V</code></pre><h2>DESCRIPTION</h2>
<p><b>atmloop</b> sets or shows the current loopback settings of an ATM interface, and allows to query the loopback modes supported by the interface.</p>
<p>Some ATM cards can be configured to echo data back to the driver (local loopback) or to the network (remote loopback). The echoing may be done at several different levels:</p>
<dl> 
<dt><b>aal</b></dt> 
<dd>AAL PDUs</dd> 
<dt><b>atm</b></dt> 
<dd>ATM cells</dd> 
<dt><b>digital</b></dt> 
<dd>bits sent to or received from the line interface</dd> 
<dt><b>analog</b></dt> 
<dd>the analog signal</dd>
</dl>
<p>The levels supported by an interface can be queried with the <b>-q</b> option. If invoked without options, <b>atmloop</b> displays the current loopback settings.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>set loopback mode. Followed by either <b>-l</b> or <b>-r</b>, both options to set local and remote loopback at the same time (if supported by the driver), or none of them to turn off any loopback.</dd> 
<dt><b>-l </b><i>level</i><b></b></dt> 
<dd>enable local loopback.</dd> 
<dt><b>-r </b><i>level</i><b></b></dt> 
<dd>enable remote loopback.</dd> 
<dt><b>-q </b><i>level</i><b></b></dt> 
<dd>query loopback levels supported by the interface.</dd> 
<dt><b>-V</b></dt> 
<dd>print version number of <b>atmloop</b> on standard output and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Werner Almesberger, EPFL ICA &lt;Werner.Almesberger@epfl.ch&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-atmdiag/">atmdiag</a>(8), sonetdiag(8)</p>
