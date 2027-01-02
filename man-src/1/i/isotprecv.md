---
title: "isotprecv(1)"
name: "isotprecv"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isotprecv/"
description: "isotprecv – manual page for isotprecv 2023.03-1build1"
---

<p>isotprecv – manual page for isotprecv 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>isotprecv [options] &lt;CAN interface&gt;</code></pre><h2>OPTIONS</h2>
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
<dt><b>-b</b> &lt;bs&gt;</dt> 
<dd>(blocksize. 0 = off)</dd> 
<dt><b>-m</b> &lt;val&gt;</dt> 
<dd>(STmin in ms/ns. See spec.)</dd> 
<dt><b>-f</b> &lt;time ns&gt;</dt> 
<dd>(force rx stmin value in nanosecs)</dd> 
<dt><b>-w</b> &lt;num&gt;</dt> 
<dd>(max. wait frame transmissions.)</dd> 
<dt><b>-l</b></dt> 
<dd>(loop: do not exit after pdu reception.)</dd> 
<dt><b>-L</b> &lt;mtu&gt;:&lt;tx_dl&gt;:&lt;tx_flags&gt;</dt> 
<dd>(link layer options for CAN FD)</dd>
</dl>
<p>CAN IDs and addresses are given and expected in hexadecimal values. The pdu data is written on STDOUT in space separated ASCII hex values.</p>
