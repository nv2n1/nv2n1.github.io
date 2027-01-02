---
title: "SingleRTPSessionPool(3)"
name: "singlertpsessionpool"
section: "3"
letter: "s"
url: "/docs/linux/man/3-singlertpsessionpool/"
description: "SingleRTPSessionPool"
---

<p>SingleRTPSessionPool</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pool.h&gt;</code></pre><p>Inherits RTPSessionPool, and Thread.</p><h3>Public Member Functions</h3><pre><code>SingleRTPSessionPool (int pri=0)
~SingleRTPSessionPool ()
void startRunning ()
Public Member Functions inherited from RTPSessionPool
RTPSessionPool ()
virtual ~RTPSessionPool ()
bool addSession (RTPSessionBaseRTPSessionBase &amp;session)
bool removeSession (RTPSessionBaseRTPSessionBase &amp;session)
size_t getPoolLength () const
bool isActive ()</code></pre><p>Public Member Functions inherited from RTPSessionBaseHandler microtimeout_t getSchedulingTimeout (RTPSessionBaseRTPSessionBase &amp;s) timeval getRTCPCheckInterval (RTPSessionBaseRTPSessionBase &amp;s) size_t takeInDataPacket (RTPSessionBaseRTPSessionBase &amp;s) size_t dispatchDataPacket (RTPSessionBaseRTPSessionBase &amp;s) void controlReceptionService (RTPSessionBaseRTPSessionBase &amp;s) void controlTransmissionService (RTPSessionBaseRTPSessionBase &amp;s) SOCKET getDataRecvSocket (RTPSessionBaseRTPSessionBase &amp;s) const SOCKET getControlRecvSocket (RTPSessionBaseRTPSessionBase &amp;s) const</p><h3>Protected Member Functions</h3><p>void run () Runnable method for the thread.</p><pre><code>Protected Member Functions inherited from RTPSessionPool
void setActive ()
timeval getPoolTimeout ()
void setPoolTimeout (int sec, int usec)
void setPoolTimeout (struct timeval to)</code></pre><h3>Additional Inherited Members</h3><pre><code>Protected Types inherited from RTPSessionPool
typedef std::list&lt; SessionListElement * &gt;::iterator PoolIterator</code></pre><p>Protected Attributes inherited from RTPSessionPool std::list&lt; SessionListElement * &gt; sessionList ThreadLock poolLock fd_set recvSocketSet SOCKET highestSocket</p><h2>Constructor &amp; Destructor Documentation</h2> <h3>SingleRTPSessionPool::SingleRTPSessionPool (int pri = 0) [inline]</h3>
<p><b>Parameters</b></p>
<p><i>pri</i> optional thread priority value.</p> <h3>SingleRTPSessionPool::~SingleRTPSessionPool () [inline]</h3> <h2>Member Function Documentation</h2> <h3>void SingleRTPSessionPool::run () [protected]</h3>
<p>Runnable method for the thread. This thread serves all the RTP sessions.added to this pool.</p> <h3>void SingleRTPSessionPool::startRunning () [inline], [virtual]</h3>
<p>Implements <b>RTPSessionPool</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
