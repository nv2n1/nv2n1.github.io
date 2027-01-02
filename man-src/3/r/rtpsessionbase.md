---
title: "RTPSessionBase(3)"
name: "rtpsessionbase"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtpsessionbase/"
description: "RTPSessionBase – Generic RTP protocol stack for exchange of realtime data."
---

<p>RTPSessionBase – Generic RTP protocol stack for exchange of realtime data.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rtp.h&gt;</code></pre><h2>Detailed Description</h2>
<p>Generic RTP protocol stack for exchange of realtime data.</p>
<p>This stack uses the concept of packet send and receive queues to schedule and buffer outgoing packets and to arrange or reorder incoming packets as they arrive.</p>

<p>This is a template class that allows customization of two aspects: the underlying network and the control protocol. The RTPDataChannel and RTCPChannel template parameters specify the socket types to use. The ServiceQueue template parameter specify which packet queue is used.</p>

<p><b>RTPSessionBase</b> objects do not have any threading policy, thus allowing to customize this aspect in derived classes (see <b>SingleThreadRTPSession</b> or RTPSessionPoolBase).</p>

<p><b>Author</b></p>
<p>David Sugar dyfet@ostel.com</p>
<p>RTP protocol stack based on Common C++.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
