---
title: "RTPSessionBaseHandler(3)"
name: "rtpsessionbasehandler"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtpsessionbasehandler/"
description: "RTPSessionBaseHandler"
---

<p>RTPSessionBaseHandler</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pool.h&gt;</code></pre><p>Inherited by RTPSessionPool.</p><h3>Public Member Functions</h3><p>microtimeout_t getSchedulingTimeout (RTPSessionBaseRTPSessionBase &amp;s) timeval getRTCPCheckInterval (RTPSessionBaseRTPSessionBase &amp;s) size_t takeInDataPacket (RTPSessionBaseRTPSessionBase &amp;s) size_t dispatchDataPacket (RTPSessionBaseRTPSessionBase &amp;s) void controlReceptionService (RTPSessionBaseRTPSessionBase &amp;s) void controlTransmissionService (RTPSessionBaseRTPSessionBase &amp;s) SOCKET getDataRecvSocket (RTPSessionBaseRTPSessionBase &amp;s) const SOCKET getControlRecvSocket (RTPSessionBaseRTPSessionBase &amp;s) const</p><h2>Member Function Documentation</h2> <h3>void RTPSessionBaseHandler::controlReceptionService (<b>RTPSessionBase</b><b>RTPSessionBase</b> &amp; s) [inline]</h3> <h3>void RTPSessionBaseHandler::controlTransmissionService (<b>RTPSessionBase</b><b>RTPSessionBase</b> &amp; s) [inline]</h3> <h3>size_t RTPSessionBaseHandler::dispatchDataPacket (<b>RTPSessionBase</b><b>RTPSessionBase</b> &amp; s) [inline]</h3> <h3>SOCKET RTPSessionBaseHandler::getControlRecvSocket (<b>RTPSessionBase</b><b>RTPSessionBase</b> &amp; s) const [inline]</h3> <h3>SOCKET RTPSessionBaseHandler::getDataRecvSocket (<b>RTPSessionBase</b><b>RTPSessionBase</b> &amp; s) const [inline]</h3> <h3>timeval RTPSessionBaseHandler::getRTCPCheckInterval (<b>RTPSessionBase</b><b>RTPSessionBase</b> &amp; s) [inline]</h3> <h3><b>microtimeout_t</b> RTPSessionBaseHandler::getSchedulingTimeout (<b>RTPSessionBase</b><b>RTPSessionBase</b> &amp; s) [inline]</h3> <h3>size_t RTPSessionBaseHandler::takeInDataPacket (<b>RTPSessionBase</b><b>RTPSessionBase</b> &amp; s) [inline]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
