---
title: "sockets(3)"
name: "sockets"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sockets/"
description: "sockets – Underlying transport protocol socket classes."
---

<p>sockets – Underlying transport protocol socket classes.</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class RTPBaseUDPIPv4Socket A UDP/IPv4 socket class targeted at RTP stacks. class DualRTPChannel&lt; BaseSocket &gt; class DualUDPIPv4Socket A socket class based on two UDP/IPv4 sockets.</p><h3>Typedefs</h3><pre><code>typedef DualRTPChannel&lt; RTPBaseUDPIPv4Socket &gt; DualRTPUDPIPv4Channel
typedef RTPBaseUDPIPv4Socket SingleRTPChannel
May be used in applications where using the same socket for both sending and receiving is not a limitation. typedef SingleRTPChannel SymmetricRTPChannel
Actually, RTP with a single channel can be called 'Symmetric RTP'.</code></pre> <h2>Typedef Documentation</h2> <h3>typedef <b>DualRTPChannel</b>&lt;<b>RTPBaseUDPIPv4Socket</b>&gt; <b>DualRTPUDPIPv4Channel</b></h3> <h3>typedef <b>RTPBaseUDPIPv4Socket</b> <b>SingleRTPChannel</b></h3>
<p>May be used in applications where using the same socket for both sending and receiving is not a limitation.</p> <h3>typedef <b>SingleRTPChannel</b> <b>SymmetricRTPChannel</b></h3>
<p>Actually, RTP with a single channel can be called 'Symmetric RTP'.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
