---
title: "atmaddr(8)"
name: "atmaddr"
section: "8"
letter: "a"
url: "/docs/linux/man/8-atmaddr/"
description: "atmaddr – list and maintain local ATM addresses"
---

<p>atmaddr – list and maintain local ATM addresses</p> <h2>SYNOPSIS</h2>
<pre><code>atmaddr [-n] [itf]
atmaddr -r [itf]
atmaddr -a [itf] atm_addr
atmaddr -d [itf] atm_addr
atmaddr -V</code></pre><h2>DESCRIPTION</h2>
<p><b>atmaddr</b> is used to list the local addresses configured for ATM interfaces and to manually change the list of addresses. If the interface number <i>itf</i> is omitted, interface 0 is used by default. The ATM address <i>atm_addr</i> can be any valid ATM SVC address, e.g. an E.164 address or an ATM Forum NSAP address.</p>
<p>If invoked without options, <b>atmaddr</b> lists the addresses that are currently configured on the specified interface.</p>
<p>Note that local ATM addresses are normally automatically maintained by the ILMI demon.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>append the specified address at the end of the list.</dd> 
<dt><b>-d</b></dt> 
<dd>delete the specified address from the list.</dd> 
<dt><b>-n</b></dt> 
<dd>numeric address output only. No address to name translation is attempted.</dd> 
<dt><b>-r</b></dt> 
<dd>reset (clear) the local address list of the specified interface.</dd> 
<dt><b>-V</b></dt> 
<dd>print the version number of <b>atmaddr</b> on standard output and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Werner Almesberger, EPFL ICA &lt;Werner.Almesberger@epfl.ch&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ilmid/">ilmid</a>(8)</p>
