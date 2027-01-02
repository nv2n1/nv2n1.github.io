---
title: "ParticipantHandler(3)"
name: "participanthandler"
section: "3"
letter: "p"
url: "/docs/linux/man/3-participanthandler/"
description: "ParticipantHandler – Participant objects modification methods."
---

<p>ParticipantHandler – <b>Participant</b> objects modification methods.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iqueue.h&gt;</code></pre><p>Inherited by MembershipBookkeeping.</p><h3>Public Member Functions</h3><pre><code>void setSDESItem (Participant *part, SDESItemType item, const std::string &amp;val)
void setPRIVPrefix (Participant *part, const std::string val)</code></pre><h3>Protected Member Functions</h3><pre><code>ParticipantHandler ()
virtual ~ParticipantHandler ()</code></pre><h2>Detailed Description</h2>
<p><b>Participant</b> objects modification methods.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>ParticipantHandler::ParticipantHandler () [inline], [protected]</h3> <h3>virtual ParticipantHandler::~ParticipantHandler () [inline], [protected], [virtual]</h3> <h2>Member Function Documentation</h2> <h3>void ParticipantHandler::setPRIVPrefix (<b>Participant</b> * part, const std::string val) [inline]</h3> <h3>void ParticipantHandler::setSDESItem (<b>Participant</b> * part, <b>SDESItemType</b> item, const std::string &amp; val) [inline]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
