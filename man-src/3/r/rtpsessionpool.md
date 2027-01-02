---
title: "RTPSessionPool(3)"
name: "rtpsessionpool"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtpsessionpool/"
description: "RTPSessionPool – This class is a base class for classes that define a group of RTP sessions that will be served by one or more execution threads."
---

<p>RTPSessionPool – This class is a base class for classes that define a group of RTP sessions that will be served by one or more execution threads.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pool.h&gt;</code></pre><p>Inherits RTPSessionBaseHandler.</p><p>Inherited by SingleRTPSessionPool.</p><h3>Public Member Functions</h3><pre><code>RTPSessionPool ()
virtual ~RTPSessionPool ()
bool addSession (RTPSessionBaseRTPSessionBase &amp;session)
bool removeSession (RTPSessionBaseRTPSessionBase &amp;session)
size_t getPoolLength () const
virtual void startRunning ()=0
bool isActive ()</code></pre><p>Public Member Functions inherited from RTPSessionBaseHandler microtimeout_t getSchedulingTimeout (RTPSessionBaseRTPSessionBase &amp;s) timeval getRTCPCheckInterval (RTPSessionBaseRTPSessionBase &amp;s) size_t takeInDataPacket (RTPSessionBaseRTPSessionBase &amp;s) size_t dispatchDataPacket (RTPSessionBaseRTPSessionBase &amp;s) void controlReceptionService (RTPSessionBaseRTPSessionBase &amp;s) void controlTransmissionService (RTPSessionBaseRTPSessionBase &amp;s) SOCKET getDataRecvSocket (RTPSessionBaseRTPSessionBase &amp;s) const SOCKET getControlRecvSocket (RTPSessionBaseRTPSessionBase &amp;s) const</p><h3>Protected Types</h3><pre><code>typedef std::list&lt; SessionListElement * &gt;::iterator PoolIterator</code></pre><h3>Protected Member Functions</h3><pre><code>void setActive ()
timeval getPoolTimeout ()
void setPoolTimeout (int sec, int usec)
void setPoolTimeout (struct timeval to)</code></pre><h3>Protected Attributes</h3><p>std::list&lt; SessionListElement * &gt; sessionList ThreadLock poolLock fd_set recvSocketSet SOCKET highestSocket</p><h2>Detailed Description</h2>
<p>This class is a base class for classes that define a group of RTP sessions that will be served by one or more execution threads.</p>
<p>Derived classes are responsible for serving each RTP session with a thread at least.</p>

<p>In order to use the RTP session &quot;pool&quot; you just have to build <b>RTPSessionBase</b> objects for each RTP session (instead of <b>RTPSession</b> objects). Then, add the <b>RTPSessionBase</b> objects to an RTP session &quot;pool&quot; and call <b>startRunning()</b> method of the session pool.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Member Typedef Documentation</h2> <h3>typedef std::list&lt;<b>SessionListElement</b>*&gt;::iterator <b>RTPSessionPool::PoolIterator</b> [protected]</h3> <h2>Constructor &amp; Destructor Documentation</h2> <h3>RTPSessionPool::RTPSessionPool ()</h3> <h3>virtual RTPSessionPool::~RTPSessionPool () [inline], [virtual]</h3> <h2>Member Function Documentation</h2> <h3>bool RTPSessionPool::addSession (<b>RTPSessionBase</b><b>RTPSessionBase</b> &amp; session)</h3> <h3>size_t RTPSessionPool::getPoolLength () const</h3> <h3>timeval RTPSessionPool::getPoolTimeout () [inline], [protected]</h3> <h3>bool RTPSessionPool::isActive () [inline]</h3> <h3>bool RTPSessionPool::removeSession (<b>RTPSessionBase</b><b>RTPSessionBase</b> &amp; session)</h3> <h3>void RTPSessionPool::setActive () [inline], [protected]</h3> <h3>void RTPSessionPool::setPoolTimeout (int sec, int usec) [inline], [protected]</h3> <h3>void RTPSessionPool::setPoolTimeout (struct timeval to) [inline], [protected]</h3> <h3>virtual void RTPSessionPool::startRunning () [pure virtual]</h3>
<p>Implemented in <b>SingleRTPSessionPool</b>.</p> <h2>Member Data Documentation</h2> <h3>SOCKET RTPSessionPool::highestSocket [protected]</h3> <h3>ThreadLock RTPSessionPool::poolLock [mutable], [protected]</h3> <h3>fd_set RTPSessionPool::recvSocketSet [protected]</h3> <h3>std::list&lt;<b>SessionListElement</b>*&gt; RTPSessionPool::sessionList [protected]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
