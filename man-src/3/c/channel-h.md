---
title: "channel.h(3)"
name: "channel-h"
section: "3"
letter: "c"
url: "/docs/linux/man/3-channel-h/"
description: "channel.h – Definition of socket classes for different underlying transport and/or network protocols that can be used to instantiate the TRTPSessionBase template."
---

<p>channel.h – Definition of socket classes for different underlying transport and/or network protocols that can be used to instantiate the <b>TRTPSessionBase</b> template.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ccrtp/base.h&gt;
#include &lt;commoncpp/socket.h&gt;
#include &lt;sys/ioctl.h&gt;</code></pre><h3>Classes</h3><p>class RTPBaseUDPIPv4Socket A UDP/IPv4 socket class targeted at RTP stacks. class DualRTPChannel&lt; BaseSocket &gt;</p><h3>Typedefs</h3><pre><code>typedef DualRTPChannel&lt; RTPBaseUDPIPv4Socket &gt; DualRTPUDPIPv4Channel
typedef RTPBaseUDPIPv4Socket SingleRTPChannel
May be used in applications where using the same socket for both sending and receiving is not a limitation. typedef SingleRTPChannel SymmetricRTPChannel
Actually, RTP with a single channel can be called 'Symmetric RTP'.</code></pre><h3>Functions</h3><pre><code>size_t ccioctl (int so, int request, size_t &amp;len)</code></pre><h2>Detailed Description</h2>
<p>Definition of socket classes for different underlying transport and/or network protocols that can be used to instantiate the <b>TRTPSessionBase</b> template.</p>

 <h2>Function Documentation</h2> <h3>size_t ccioctl (int so, int request, size_t &amp; len) [inline]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
