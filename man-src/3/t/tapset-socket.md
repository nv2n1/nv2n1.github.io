---
title: "tapset::socket(3)"
name: "tapset-socket"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-socket/"
description: "tapset::socket – systemtap socket tapset"
---

<p>tapset::socket – systemtap socket tapset</p>
 <h2>DESCRIPTION</h2><p> This family of probe points is used to probe socket activities.</p>

<dl> 
<dt><b>socket.send</b></dt> 
<dd>Message sent on a socket.</dd>
<dd>See <i>probe::socket.send</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.receive</b></dt> 
<dd>Message received on a socket.</dd>
<dd>See <i>probe::socket.receive</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.sendmsg</b></dt> 
<dd>Message is currently being sent on a socket.</dd>
<dd>See <i>probe::socket.sendmsg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.sendmsg.return</b></dt> 
<dd>Return from socket.sendmsg.</dd>
<dd>See <i>probe::socket.sendmsg.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.recvmsg</b></dt> 
<dd>Message being received on socket</dd>
<dd>See <i>probe::socket.recvmsg</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.recvmsg.return</b></dt> 
<dd>Return from Message being received on socket</dd>
<dd>See <i>probe::socket.recvmsg.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.aio_write</b></dt> 
<dd>Message send via sock_aio_write()</dd>
<dd>See <i>probe::socket.aio_write</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.aio_write.return</b></dt> 
<dd>Conclusion of message send via sock_aio_write()</dd>
<dd>See <i>probe::socket.aio_write.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.aio_read</b></dt> 
<dd>Receiving message via sock_aio_read()</dd>
<dd>See <i>probe::socket.aio_read</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.aio_read.return</b></dt> 
<dd>Conclusion of message received via sock_aio_read()</dd>
<dd>See <i>probe::socket.aio_read.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.write_iter</b></dt> 
<dd>Message send via sock_write_iter()</dd>
<dd>See <i>probe::socket.write_iter</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.write_iter.return</b></dt> 
<dd>Conclusion of message send via sock_write_iter()</dd>
<dd>See <i>probe::socket.write_iter.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.read_iter</b></dt> 
<dd>Receiving message via sock_read_iter()</dd>
<dd>See <i>probe::socket.read_iter</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.read_iter.return</b></dt> 
<dd>Conclusion of message received via sock_read_iter()</dd>
<dd>See <i>probe::socket.read_iter.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.writev</b></dt> 
<dd>Message sent via socket_writev()</dd>
<dd>See <i>probe::socket.writev</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.writev.return</b></dt> 
<dd>Conclusion of message sent via socket_writev()</dd>
<dd>See <i>probe::socket.writev.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.readv</b></dt> 
<dd>Receiving a message via sock_readv()</dd>
<dd>See <i>probe::socket.readv</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.readv.return</b></dt> 
<dd>Conclusion of receiving a message via sock_readv()</dd>
<dd>See <i>probe::socket.readv.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.create</b></dt> 
<dd>Creation of a socket</dd>
<dd>See <i>probe::socket.create</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.create.return</b></dt> 
<dd>Return from Creation of a socket</dd>
<dd>See <i>probe::socket.create.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.close</b></dt> 
<dd>Close a socket</dd>
<dd>See <i>probe::socket.close</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>socket.close.return</b></dt> 
<dd>Return from closing a socket</dd>
<dd>See <i>probe::socket.close.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sock_prot_num2str</b></dt> 
<dd>Given a protocol number, return a string representation</dd>
<dd>See <i>function::sock_prot_num2str</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sock_prot_str2num</b></dt> 
<dd>Given a protocol name (string), return the corresponding protocol number</dd>
<dd>See <i>function::sock_prot_str2num</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sock_fam_num2str</b></dt> 
<dd>Given a protocol family number, return a string representation</dd>
<dd>See <i>function::sock_fam_num2str</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sock_fam_str2num</b></dt> 
<dd>Given a protocol family name (string), return the corresponding protocol family number</dd>
<dd>See <i>function::sock_fam_str2num</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sock_state_num2str</b></dt> 
<dd>Given a socket state number, return a string representation</dd>
<dd>See <i>function::sock_state_num2str</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sock_state_str2num</b></dt> 
<dd>Given a socket state string, return the corresponding state number</dd>
<dd>See <i>function::sock_state_str2num</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::sock_prot_num2str</i>(3stap), <i>function::sock_prot_str2num</i>(3stap), <i>function::sock_fam_num2str</i>(3stap), <i>function::sock_fam_str2num</i>(3stap), <i>function::sock_state_num2str</i>(3stap), <i>function::sock_state_str2num</i>(3stap), <i>probe::socket.send</i>(3stap), <i>probe::socket.receive</i>(3stap), <i>probe::socket.sendmsg</i>(3stap), <i>probe::socket.sendmsg.return</i>(3stap), <i>probe::socket.recvmsg</i>(3stap), <i>probe::socket.recvmsg.return</i>(3stap), <i>probe::socket.aio_write</i>(3stap), <i>probe::socket.aio_write.return</i>(3stap), <i>probe::socket.aio_read</i>(3stap), <i>probe::socket.aio_read.return</i>(3stap), <i>probe::socket.write_iter</i>(3stap), <i>probe::socket.write_iter.return</i>(3stap), <i>probe::socket.read_iter</i>(3stap), <i>probe::socket.read_iter.return</i>(3stap), <i>probe::socket.writev</i>(3stap), <i>probe::socket.writev.return</i>(3stap), <i>probe::socket.readv</i>(3stap), <i>probe::socket.readv.return</i>(3stap), <i>probe::socket.create</i>(3stap), <i>probe::socket.create.return</i>(3stap), <i>probe::socket.close</i>(3stap), <i>probe::socket.close.return</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
