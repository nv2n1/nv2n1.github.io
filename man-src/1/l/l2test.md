---

title: "l2test(1)"
name: "l2test"
section: "1"
letter: "l"
url: "/docs/linux/man/1-l2test/"
description: "l2test – L2CAP testing tool"
---

<p>l2test – L2CAP testing tool</p> <h2>DESCRIPTION</h2>
<p>l2test - L2CAP testing tool Usage:</p>
<dl> 
 
<dd>l2test &lt;mode&gt; [options] [bdaddr]</dd>
</dl> <h3>Modes:</h3>
<p><b>-r</b> listen and receive</p>
<p><b>-w</b> listen and send</p>
<p><b>-d</b> listen and dump incoming data</p>
<p><b>-x</b> listen, then send, then dump incoming data</p>
<p><b>-t</b> listen, then send and receive at the same time</p>
<p><b>-q</b> connect, then send and receive at the same time</p>
<p><b>-s</b> connect and send</p>
<p><b>-u</b> connect and receive</p>
<p><b>-n</b> connect and be silent</p>
<p><b>-y</b> connect, then send, then dump incoming data</p>
<p><b>-c</b> connect, disconnect, connect, ...</p>
<p><b>-m</b> multiple connects</p>
<p><b>-p</b> trigger dedicated bonding</p>
<p><b>-z</b> information request</p> <h2>OPTIONS</h2>
<dl> 
 
<dd>[-b bytes] [-i device] [-P psm] [-J cid] [-I imtu] [-O omtu] [-L seconds] enable SO_LINGER [-W seconds] enable deferred setup [-B filename] use data packets from file [-N num] send num frames (default = infinite) [-C num] send num frames before delay (default = 1) [-D milliseconds] delay after sending num frames (default = 0) [-K milliseconds] delay before receiving (default = 0) [-g milliseconds] delay before disconnecting (default = 0) [-X mode] l2cap mode (help for list, default = basic) [-a policy] chan policy (help for list, default = bredr) [-F fcs] use CRC16 check (default = 1) [-Q num] Max Transmit value (default = 3) [-Z size] Transmission Window size (default = 63) [-Y priority] socket priority [-H size] Maximum receive buffer size [-R] reliable mode [-G] use connectionless channel (datagram) [-U] use sock stream [-A] request authentication [-E] request encryption [-S] secure connection [-M] become master [-T] enable timestamps [-V type] address type (help for list, default = bredr) [-e seq] initial sequence value (default = 0)</dd>
</dl> <h3>Usage:</h3>
<dl> 
 
<dd>l2test &lt;mode&gt; [options] [bdaddr]</dd>
</dl> <h3>Modes:</h3>
<p><b>-r</b> listen and receive</p>
<p><b>-w</b> listen and send</p>
<p><b>-d</b> listen and dump incoming data</p>
<p><b>-x</b> listen, then send, then dump incoming data</p>
<p><b>-t</b> listen, then send and receive at the same time</p>
<p><b>-q</b> connect, then send and receive at the same time</p>
<p><b>-s</b> connect and send</p>
<p><b>-u</b> connect and receive</p>
<p><b>-n</b> connect and be silent</p>
<p><b>-y</b> connect, then send, then dump incoming data</p>
<p><b>-c</b> connect, disconnect, connect, ...</p>
<p><b>-m</b> multiple connects</p>
<p><b>-p</b> trigger dedicated bonding</p>
<p><b>-z</b> information request</p>
<dl> 
 
<dd>[-b bytes] [-i device] [-P psm] [-J cid] [-I imtu] [-O omtu] [-L seconds] enable SO_LINGER [-W seconds] enable deferred setup [-B filename] use data packets from file [-N num] send num frames (default = infinite) [-C num] send num frames before delay (default = 1) [-D milliseconds] delay after sending num frames (default = 0) [-K milliseconds] delay before receiving (default = 0) [-g milliseconds] delay before disconnecting (default = 0) [-X mode] l2cap mode (help for list, default = basic) [-a policy] chan policy (help for list, default = bredr) [-F fcs] use CRC16 check (default = 1) [-Q num] Max Transmit value (default = 3) [-Z size] Transmission Window size (default = 63) [-Y priority] socket priority [-H size] Maximum receive buffer size [-R] reliable mode [-G] use connectionless channel (datagram) [-U] use sock stream [-A] request authentication [-E] request encryption [-S] secure connection [-M] become master [-T] enable timestamps [-V type] address type (help for list, default = bredr) [-e seq] initial sequence value (default = 0)</dd>
</dl>
