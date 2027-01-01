---
title: "tapset::udp(3)"
name: "tapset-udp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-udp/"
description: "tapset::udp – systemtap udp tapset"
---

<p>tapset::udp – systemtap udp tapset</p>
 <h2>DESCRIPTION</h2><p> This family of probe points is used to probe events that occur in the UDP layer.</p>

<dl> 
<dt><b>udp.sendmsg</b></dt> 
<dd>Fires whenever a process sends a UDP message</dd>
<dd>See <i>probe::udp.sendmsg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>udp.sendmsg.return</b></dt> 
<dd>Fires whenever an attempt to send a UDP message is completed</dd>
<dd>See <i>probe::udp.sendmsg.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>udp.recvmsg</b></dt> 
<dd>Fires whenever a UDP message is received</dd>
<dd>See <i>probe::udp.recvmsg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>udp.recvmsg.return</b></dt> 
<dd>Fires whenever an attempt to receive a UDP message received is completed</dd>
<dd>See <i>probe::udp.recvmsg.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>udp.disconnect</b></dt> 
<dd>Fires when a process requests for a UDP disconnection</dd>
<dd>See <i>probe::udp.disconnect</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>udp.disconnect.return</b></dt> 
<dd>UDP has been disconnected successfully</dd>
<dd>See <i>probe::udp.disconnect.return</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::udp.sendmsg</i>(3stap), <i>probe::udp.sendmsg.return</i>(3stap), <i>probe::udp.recvmsg</i>(3stap), <i>probe::udp.recvmsg.return</i>(3stap), <i>probe::udp.disconnect</i>(3stap), <i>probe::udp.disconnect.return</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
