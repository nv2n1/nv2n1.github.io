---
title: "RTPApplication(3)"
name: "rtpapplication"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtpapplication/"
description: "RTPApplication – An RTP application, holding identifying RTCP SDES item values."
---

<p>RTPApplication – An RTP application, holding identifying RTCP SDES item values.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sources.h&gt;</code></pre><p>Inherits SDESItemsHolder.</p><h3>Classes</h3><p>class ParticipantsIterator Iterator through the list of participants in this session.</p><h3>Public Member Functions</h3><p>RTPApplication (const std::string &amp;cname) Create a new RTP application. ~RTPApplication () void setSDESItem (SDESItemType item, const std::string &amp;val) void setPRIVPrefix (const std::string &amp;val) const std::string &amp; getSDESItem (SDESItemType item) const const std::string &amp; getPRIVPrefix () const ParticipantsIterator begin () ParticipantsIterator end () const Participant * getParticipant (const std::string &amp;cname) const</p><h3>Friends</h3><p>class ApplicationHandler</p><h2>Detailed Description</h2>
<p>An RTP application, holding identifying RTCP SDES item values.</p>
<p>Represents local participants.</p>

<p>An application in the context of RTP: an entity that has a CNAME (unique identifier in the form of user@host.domain) as well as other RTCP SDES items (such as NAME or TOOL), and may open a number of RTP sessions. Each application is a different source of synchronization (with a potentially diferent SSRC identifier) in each RTP session it participates. All the sources of synchronization from a participant are tied together by means of the CNAME.</p>

<p>The definition of this class allows applications based on ccRTP to implement several &quot;RTP applications&quot; in the same process. Each object of this class represents a local participant.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>RTPApplication::RTPApplication (const std::string &amp; cname)</h3>
<p>Create a new RTP application. If the CNAME string provided has zero length, it is guessed from the user and machine name.</p>

<p><b>Parameters</b></p>
<p><i>cname</i> Local participant canonical name.</p> <h3>RTPApplication::~RTPApplication ()</h3> <h2>Member Function Documentation</h2> <h3><b>ParticipantsIterator</b> RTPApplication::begin () [inline]</h3>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>.</p> <h3><b>ParticipantsIterator</b> RTPApplication::end () [inline]</h3>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>.</p> <h3>const <b>Participant</b> * RTPApplication::getParticipant (const std::string &amp; cname) const</h3> <h3>const std::string &amp; RTPApplication::getPRIVPrefix () const [inline]</h3> <h3>const std::string &amp; RTPApplication::getSDESItem (<b>SDESItemType</b> item) const [inline]</h3> <h3>void RTPApplication::setPRIVPrefix (const std::string &amp; val) [inline]</h3> <h3>void RTPApplication::setSDESItem (<b>SDESItemType</b> item, const std::string &amp; val) [inline]</h3>
<p><b>Examples</b> <br/> <b>ccrtptest.cpp</b>, <b>rtplisten.cpp</b>, and <b>rtpsend.cpp</b>.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>friend class <b>ApplicationHandler</b> [friend]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
