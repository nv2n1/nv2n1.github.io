---
title: "dahdi_maint(8)"
name: "dahdi_maint"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dahdi_maint/"
description: "dahdi_maint – Sets Dahdi spans into maintenance mode, e.g.: loopback"
---

<p>dahdi_maint – Sets Dahdi spans into maintenance mode, e.g.: loopback</p> <h2>SYNOPSIS</h2>
<pre><code>dahdi_maint -s num [options] dahdi_maint &lt;-h|--help&gt;</code></pre><h2>DESCRIPTION</h2>
<p>dahdi_maint uses the DAHDI_MAINT interface to set a Dahdi span (port of a Dahdi adapter card) into loopback mode or similar maintenance mode.</p>
 <h2>OPTIONS</h2>
<p><b>-s --span <i>num</i></b></p>
<p>The span number. Required.</p>
<p><b>-l --loopback &lt;localhost|networkline|networkpayload|loopup|loopdown|off&gt;</b></p>
<p>Loopback type. One of:</p><dl> 
<dt>localhost</dt> 
<dd>loop back towards host</dd> 
<dt>networkline</dt> 
<dd>network line loopback</dd> 
<dt>networkpayload</dt> 
<dd>network payload loopback</dd> 
<dt>loopup</dt> 
<dd>transmit loopup signal</dd> 
<dt>loopdown</dt> 
<dd>transmit loopdown signal</dd> 
<dt>off</dt> 
<dd>end loopback mode</dd>
</dl> <p><b>-i --insert &lt;fas|multi|crc|cas|prbs|bipolar&gt;</b></p>
<p>Insert an error of a specific type</p>
 <h2>EXAMPLES</h2>
<p>Enable network line loopback on span 1:</p>
<p> <br/> dahdi_maint -s 1 --loopback networkline</p>
<p>Disable network line loopback on span 1:</p>
<p> <br/> dahdi_maint -s 1 --loopback off</p>

 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dahdi_tool/">dahdi_tool</a>(8), <a href="/docs/linux/man/8-dahdi_cfg/">dahdi_cfg</a>(8), <a href="/docs/linux/man/8-asterisk/">asterisk</a>(8).</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Tzafrir Cohen &lt;tzafrir.cohen@xorcom.com&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
