---
title: "canlogserver(1)"
name: "canlogserver"
section: "1"
letter: "c"
url: "/docs/linux/man/1-canlogserver/"
description: "canlogserver – manual page for canlogserver 2023.03-1build1"
---

<p>canlogserver – manual page for canlogserver 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>canlogserver [options] &lt;CAN interface&gt;+</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>(use CTRL-C to terminate canlogserver)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b> &lt;mask&gt;</dt> 
<dd>(ID filter mask. Default 0x00000000) *</dd> 
<dt><b>-v</b> &lt;value&gt;</dt> 
<dd>(ID filter value. Default 0x00000000) *</dd> 
<dt><b>-i</b> &lt;0|1&gt;</dt> 
<dd>(invert the specified ID filter) *</dd> 
<dt><b>-e</b> &lt;emask&gt;</dt> 
<dd>(mask for error frames)</dd> 
<dt><b>-p</b> &lt;port&gt;</dt> 
<dd>(listen on port &lt;port&gt;. Default: 28700)</dd>
</dl>
<p>* The CAN ID filter matches, when ...</p>
<dl> 
 
<dd>&lt;received_can_id&gt; &amp; mask == value &amp; mask</dd>
</dl>
<p>When using more than one CAN interface the options m/v/i/e have comma separated values e.g. '-m 0,7FF,0'</p>
<p>Use interface name 'any' to receive from all CAN interfaces.</p>
