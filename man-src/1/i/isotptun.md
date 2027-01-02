---
title: "isotptun(1)"
name: "isotptun"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isotptun/"
description: "isotptun – manual page for isotptun 2023.03-1build1"
---

<p>isotptun – manual page for isotptun 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>isotptun [options] &lt;CAN interface&gt;</code></pre><h2>DESCRIPTION</h2>
<p>isotptun - IP over CAN ISO-TP (ISO15765-2) tunnel / proof-of-concept.</p>
<p>This program creates a Linux tunnel netdevice 'ctunX' and transfers the ethernet frames inside ISO15765-2 (unreliable) datagrams on CAN.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b> &lt;can_id&gt;</dt> 
<dd>(source can_id. Use 8 digits for extended IDs)</dd> 
<dt><b>-d</b> &lt;can_id&gt;</dt> 
<dd>(destination can_id. Use 8 digits for extended IDs)</dd> 
<dt><b>-n</b> &lt;name&gt;</dt> 
<dd>(name of created IP netdevice. Default: 'ctun%d')</dd> 
<dt><b>-x</b> &lt;addr&gt;[:&lt;rxaddr&gt;]</dt> 
<dd>(extended addressing / opt. separate rxaddr)</dd> 
<dt><b>-L</b> &lt;mtu&gt;:&lt;tx_dl&gt;:&lt;tx_flags&gt;</dt> 
<dd>(link layer options for CAN FD)</dd> 
<dt><b>-p</b> [tx]:[rx]</dt> 
<dd>(set and enable tx/rx padding bytes)</dd> 
<dt><b>-P</b> &lt;mode&gt;</dt> 
<dd>(check rx padding for (l)ength (c)ontent (a)ll)</dd> 
<dt><b>-t</b> &lt;time ns&gt;</dt> 
<dd>(transmit time in nanosecs)</dd> 
<dt><b>-b</b> &lt;bs&gt;</dt> 
<dd>(blocksize. 0 = off)</dd> 
<dt><b>-m</b> &lt;val&gt;</dt> 
<dd>(STmin in ms/ns. See spec.)</dd> 
<dt><b>-w</b> &lt;num&gt;</dt> 
<dd>(max. wait frame transmissions.)</dd> 
<dt><b>-D</b></dt> 
<dd>(daemonize to background when tun device created)</dd> 
<dt><b>-h</b></dt> 
<dd>(half duplex mode.)</dd> 
<dt><b>-v</b></dt> 
<dd>(verbose mode. Print symbols for tunneled msgs.)</dd>
</dl>
<p>CAN IDs and addresses are given and expected in hexadecimal values. Use e.g. 'ifconfig ctun0 123.123.123.1 pointopoint 123.123.123.2 up' to create a point-to-point IP connection on CAN.</p>
