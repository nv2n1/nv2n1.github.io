---
title: "isotpserver(1)"
name: "isotpserver"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isotpserver/"
description: "isotpserver – manual page for isotpserver 2023.03-1build1"
---

<p>isotpserver – manual page for isotpserver 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>isotpserver -l &lt;port&gt; -s &lt;can_id&gt; -d &lt;can_id&gt; [options] &lt;CAN interface&gt;</code></pre><h2>OPTIONS</h2> <h3>ip addressing:</h3>
<dl> 
<dt><b>-l</b> &lt;port&gt;</dt> 
<dd>* (local port for the server)</dd>
</dl> <h3>isotp addressing:</h3>
<dl> 
<dt><b>-s</b> &lt;can_id&gt;</dt> 
<dd>* (source can_id. Use 8 digits for extended IDs)</dd> 
<dt><b>-d</b> &lt;can_id&gt;</dt> 
<dd>* (destination can_id. Use 8 digits for extended IDs)</dd> 
<dt><b>-x</b> &lt;addr&gt;[:&lt;rxaddr&gt;]</dt> 
<dd>(extended addressing / opt. separate rxaddr)</dd> 
<dt><b>-L</b> &lt;mtu&gt;:&lt;tx_dl&gt;:&lt;tx_flags&gt;</dt> 
<dd>(link layer options for CAN FD)</dd>
</dl> <h3>padding:</h3>
<dl> 
<dt><b>-p</b> [tx]:[rx]</dt> 
<dd>(set and enable tx/rx padding bytes)</dd> 
<dt><b>-P</b> &lt;mode&gt;</dt> 
<dd>(check rx padding for (l)ength (c)ontent (a)ll)</dd>
</dl> <h3>rx path:</h3>
<dl> 
 
<dd>(config, which is sent to the sender / data source)</dd>
</dl>
<dl> 
<dt><b>-b</b> &lt;bs&gt;</dt> 
<dd>(blocksize. 0 = off)</dd> 
<dt><b>-m</b> &lt;val&gt;</dt> 
<dd>(STmin in ms/ns. See spec.)</dd> 
<dt><b>-w</b> &lt;num&gt;</dt> 
<dd>(max. wait frame transmissions)</dd>
</dl> <h3>tx path:</h3>
<dl> 
 
<dd>(config, which changes local tx settings)</dd>
</dl>
<dl> 
<dt><b>-t</b> &lt;time ns&gt;</dt> 
<dd>(transmit time in nanosecs)</dd>
</dl>
<p>(* = mandatory option)</p>
<p>All values except for '-l' and '-t' are expected in hexadecimal values.</p>
