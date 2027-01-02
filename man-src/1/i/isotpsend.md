---
title: "isotpsend(1)"
name: "isotpsend"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isotpsend/"
description: "isotpsend – manual page for isotpsend 2023.03-1build1"
---

<p>isotpsend – manual page for isotpsend 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>isotpsend [options] &lt;CAN interface&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b> &lt;can_id&gt;</dt> 
<dd>(source can_id. Use 8 digits for extended IDs)</dd> 
<dt><b>-d</b> &lt;can_id&gt;</dt> 
<dd>(destination can_id. Use 8 digits for extended IDs)</dd> 
<dt><b>-x</b> &lt;addr&gt;[:&lt;rxaddr&gt;]</dt> 
<dd>(extended addressing / opt. separate rxaddr)</dd> 
<dt><b>-p</b> [tx]:[rx]</dt> 
<dd>(set and enable tx/rx padding bytes)</dd> 
<dt><b>-P</b> &lt;mode&gt;</dt> 
<dd>(check rx padding for (l)ength (c)ontent (a)ll)</dd> 
<dt><b>-t</b> &lt;time ns&gt;</dt> 
<dd>(frame transmit time (N_As) in nanosecs) (*)</dd> 
<dt><b>-f</b> &lt;time ns&gt;</dt> 
<dd>(ignore FC and force local tx stmin value in nanosecs)</dd> 
<dt><b>-D</b> &lt;len&gt;</dt> 
<dd>(send a fixed PDU with len bytes - no STDIN data)</dd> 
<dt><b>-l</b> &lt;num&gt;</dt> 
<dd>(send num PDUs - use 'i' for infinite loop)</dd> 
<dt><b>-g</b> &lt;usecs&gt;</dt> 
<dd>(wait given usecs before sending a PDU)</dd> 
<dt><b>-b</b></dt> 
<dd>(block until the PDU transmission is completed)</dd> 
<dt><b>-S</b></dt> 
<dd>(SF broadcast mode - for functional addressing)</dd> 
<dt><b>-C</b></dt> 
<dd>(CF broadcast mode - no wait for flow controls)</dd> 
<dt><b>-L</b> &lt;mtu&gt;:&lt;tx_dl&gt;:&lt;tx_flags&gt;</dt> 
<dd>(link layer options for CAN FD)</dd>
</dl>
<p>CAN IDs and addresses are given and expected in hexadecimal values. The pdu data is expected on STDIN in space separated ASCII hex values. (*) = Use '-t ZERO' to set N_As to zero for Linux version 5.18+</p>
