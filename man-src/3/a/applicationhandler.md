---
title: "ApplicationHandler(3)"
name: "applicationhandler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-applicationhandler/"
description: "ApplicationHandler – Application objects modification methods."
---

<p>ApplicationHandler – Application objects modification methods.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iqueue.h&gt;</code></pre><p>Inherited by MembershipBookkeeping.</p><h3>Public Member Functions</h3><pre><code>void addParticipant (RTPApplication &amp;app, Participant &amp;part)
void removeParticipant (RTPApplication &amp;app, RTPApplication::ParticipantLink *pl)</code></pre><h3>Protected Member Functions</h3><pre><code>ApplicationHandler ()
virtual ~ApplicationHandler ()</code></pre><h2>Detailed Description</h2>
<p>Application objects modification methods.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>ApplicationHandler::ApplicationHandler () [inline], [protected]</h3> <h3>virtual ApplicationHandler::~ApplicationHandler () [inline], [protected], [virtual]</h3> <h2>Member Function Documentation</h2> <h3>void ApplicationHandler::addParticipant (<b>RTPApplication</b> &amp; app, <b>Participant</b> &amp; part) [inline]</h3> <h3>void ApplicationHandler::removeParticipant (<b>RTPApplication</b> &amp; app, RTPApplication::ParticipantLink * pl) [inline]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
