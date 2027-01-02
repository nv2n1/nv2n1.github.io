---
title: "isotpsniffer(1)"
name: "isotpsniffer"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isotpsniffer/"
description: "isotpsniffer – manual page for isotpsniffer 2023.03-1build1"
---

<p>isotpsniffer – manual page for isotpsniffer 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>isotpsniffer [options] &lt;CAN interface&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b> &lt;can_id&gt;</dt> 
<dd>(source can_id. Use 8 digits for extended IDs)</dd> 
<dt><b>-d</b> &lt;can_id&gt;</dt> 
<dd>(destination can_id. Use 8 digits for extended IDs)</dd> 
<dt><b>-x</b> &lt;addr&gt;</dt> 
<dd>(extended addressing mode)</dd> 
<dt><b>-X</b> &lt;addr&gt;</dt> 
<dd>(extended addressing mode - rx addr)</dd> 
<dt><b>-c</b></dt> 
<dd>(color mode)</dd> 
<dt><b>-t</b> &lt;type&gt;</dt> 
<dd>(timestamp: (a)bsolute/(d)elta/(z)ero/(A)bsolute w date)</dd> 
<dt><b>-f</b> &lt;format&gt;</dt> 
<dd>(1 = HEX, 2 = ASCII, 3 = HEX &amp; ASCII - default: 3)</dd> 
<dt><b>-L</b> &lt;mtu&gt;:&lt;tx_dl&gt;:&lt;tx_flags&gt;</dt> 
<dd>(link layer options for CAN FD)</dd> 
<dt><b>-h</b> &lt;len&gt;</dt> 
<dd>(head: print only first &lt;len&gt; bytes)</dd>
</dl>
<p>CAN IDs and addresses are given and expected in hexadecimal values.</p>
