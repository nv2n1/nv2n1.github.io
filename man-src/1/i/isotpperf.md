---
title: "isotpperf(1)"
name: "isotpperf"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isotpperf/"
description: "isotpperf – manual page for isotpperf 2023.03-1build1"
---

<p>isotpperf – manual page for isotpperf 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>isotpperf [options] &lt;CAN interface&gt;</code></pre><h2>DESCRIPTION</h2>
<p>isotpperf - ISO15765-2 protocol performance visualisation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b> &lt;can_id&gt;</dt> 
<dd>(source can_id. Use 8 digits for extended IDs)</dd> 
<dt><b>-d</b> &lt;can_id&gt;</dt> 
<dd>(destination can_id. Use 8 digits for extended IDs)</dd> 
<dt><b>-x</b> &lt;addr&gt;</dt> 
<dd>(extended addressing mode)</dd> 
<dt><b>-X</b> &lt;addr&gt;</dt> 
<dd>(extended addressing mode (rx addr))</dd>
</dl>
<p>CAN IDs and addresses are given and expected in hexadecimal values.</p>
