---
title: "tapset::tcp(3)"
name: "tapset-tcp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-tcp/"
description: "tapset::tcp – systemtap tcp tapset"
---

<p>tapset::tcp – systemtap tcp tapset</p>
 <h2>DESCRIPTION</h2><p> This family of probe points is used to probe events that occur in the TCP layer,</p>

<dl> 
<dt><b>tcp.sendmsg</b></dt> 
<dd>Sending a tcp message</dd>
<dd>See <i>probe::tcp.sendmsg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcp.sendmsg.return</b></dt> 
<dd>Sending TCP message is done</dd>
<dd>See <i>probe::tcp.sendmsg.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcp.recvmsg</b></dt> 
<dd>Receiving TCP message</dd>
<dd>See <i>probe::tcp.recvmsg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcp.recvmsg.return</b></dt> 
<dd>Receiving TCP message complete</dd>
<dd>See <i>probe::tcp.recvmsg.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcp.disconnect</b></dt> 
<dd>TCP socket disconnection</dd>
<dd>See <i>probe::tcp.disconnect</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcp.disconnect.return</b></dt> 
<dd>TCP socket disconnection complete</dd>
<dd>See <i>probe::tcp.disconnect.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcp.setsockopt</b></dt> 
<dd>Call to setsockopt()</dd>
<dd>See <i>probe::tcp.setsockopt</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcp.setsockopt.return</b></dt> 
<dd>Return from setsockopt()</dd>
<dd>See <i>probe::tcp.setsockopt.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>tcp.receive</b></dt> 
<dd>Called when a TCP packet is received</dd>
<dd>See <i>probe::tcp.receive</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::tcp.sendmsg</i>(3stap), <i>probe::tcp.sendmsg.return</i>(3stap), <i>probe::tcp.recvmsg</i>(3stap), <i>probe::tcp.recvmsg.return</i>(3stap), <i>probe::tcp.disconnect</i>(3stap), <i>probe::tcp.disconnect.return</i>(3stap), <i>probe::tcp.setsockopt</i>(3stap), <i>probe::tcp.setsockopt.return</i>(3stap), <i>probe::tcp.receive</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
