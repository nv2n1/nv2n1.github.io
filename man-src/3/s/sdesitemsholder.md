---
title: "SDESItemsHolder(3)"
name: "sdesitemsholder"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdesitemsholder/"
description: "SDESItemsHolder – Holds the SDES items and related information from a participant in an RTP application."
---

<p>SDESItemsHolder – Holds the SDES items and related information from a participant in an RTP application.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sources.h&gt;</code></pre><p>Inherited by Participant [private], and RTPApplication [private].</p><h3>Public Member Functions</h3><pre><code>const std::string &amp; getItem (SDESItemType type) const
const std::string &amp; getPRIVPrefix () const
void setItem (SDESItemType item, const std::string &amp;val)
void setPRIVPrefix (const std::string &amp;val)</code></pre><h3>Protected Member Functions</h3><pre><code>SDESItemsHolder ()
virtual ~SDESItemsHolder ()</code></pre><h2>Detailed Description</h2>
<p>Holds the SDES items and related information from a participant in an RTP application.</p>
<p>This is a base class for participant classes.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>SDESItemsHolder::SDESItemsHolder () [inline], [protected]</h3> <h3>virtual SDESItemsHolder::~SDESItemsHolder () [inline], [protected], [virtual]</h3> <h2>Member Function Documentation</h2> <h3>const std::string &amp; SDESItemsHolder::getItem (<b>SDESItemType</b> type) const</h3> <h3>const std::string &amp; SDESItemsHolder::getPRIVPrefix () const [inline]</h3> <h3>void SDESItemsHolder::setItem (<b>SDESItemType</b> item, const std::string &amp; val)</h3> <h3>void SDESItemsHolder::setPRIVPrefix (const std::string &amp; val) [inline]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
