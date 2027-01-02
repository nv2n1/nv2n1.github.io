---
title: "base.h(3)"
name: "base-h"
section: "3"
letter: "b"
url: "/docs/linux/man/3-base-h/"
description: "base.h – Base elements for RTP stacks: constants, types and global functions."
---

<p>base.h – Base elements for RTP stacks: constants, types and global functions.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;commoncpp/config.h&gt;
#include &lt;commoncpp/socket.h&gt;
#include &lt;commoncpp/udp.h&gt;</code></pre><h3>Macros</h3><pre><code>#define CCXX_PACKED</code></pre><h3>Typedefs</h3><pre><code>typedef uint32 microtimeout_t
Time interval expressed in microseconds. typedef uint32 nanotimeout_t
Time interval expressed in nanoseconds.</code></pre><h3>Functions</h3><p>__EXPORT timeval microtimeout2Timeval (microtimeout_t to) Convert a time interval, expressed as a microtimeout_t (number of microseconds), into a timeval value. microtimeout_t timeval2microtimeout (const timeval &amp;t) Convert a time interval, expressed as a timeval value into a microseconds counter. microtimeout_t timevalDiff2microtimeout (const timeval &amp;t1, const timeval &amp;t2) Convert a time interval, expressed as the difference between two timeval values (t1-t2), into a microseconds counter.</p><h3>Variables</h3><p>const uint8 CCRTP_VERSION = 2 RTP protocol version supported. const tpport_t DefaultRTPDataPort = 5004 registered default RTP data transport port const tpport_t DefaultRTCPPort = 5005 registered default RTCP transport port</p><h2>Detailed Description</h2>
<p>Base elements for RTP stacks: constants, types and global functions.</p>

 <h2>Macro Definition Documentation</h2> <h3>#define CCXX_PACKED</h3> <h2>Typedef Documentation</h2> <h3>typedef uint32 <b>microtimeout_t</b></h3>
<p>Time interval expressed in microseconds.</p> <h3>typedef uint32 <b>nanotimeout_t</b></h3>
<p>Time interval expressed in nanoseconds.</p> <h2>Function Documentation</h2> <h3>__EXPORT timeval microtimeout2Timeval (<b>microtimeout_t</b> to)</h3>
<p>Convert a time interval, expressed as a <b>microtimeout_t</b> (number of microseconds), into a timeval value.</p>
<p><b>Parameters</b></p>
<p><i>to</i> time interval, in microseconds.</p>
<p><b>Returns</b></p>
<p>the same time interval, as a timeval value.</p> <h3><b>microtimeout_t</b> timeval2microtimeout (const timeval &amp; t) [inline]</h3>
<p>Convert a time interval, expressed as a timeval value into a microseconds counter.</p>
<p><b>Parameters</b></p>
<p><i>t</i> time, as a timeval.</p>
<p><b>Returns</b></p>
<p>the same time, as a microseconds counter.</p> <h3><b>microtimeout_t</b> timevalDiff2microtimeout (const timeval &amp; t1, const timeval &amp; t2) [inline]</h3>
<p>Convert a time interval, expressed as the difference between two timeval values (t1-t2), into a microseconds counter.</p>
<p><b>Parameters</b></p>
<p><i>t1</i> First timeval.
<br/>
<i>t2</i> Second timeval.</p>
<p><b>Returns</b></p>
<p>difference between t1 and t2, in microseconds.</p> <h2>Variable Documentation</h2> <h3>const uint8 CCRTP_VERSION = 2</h3>
<p>RTP protocol version supported.</p> <h3>const tpport_t DefaultRTCPPort = 5005</h3>
<p>registered default RTCP transport port</p> <h3>const tpport_t DefaultRTPDataPort = 5004</h3>
<p>registered default RTP data transport port</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
