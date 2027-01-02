---
title: "Members(3)"
name: "members"
section: "3"
letter: "m"
url: "/docs/linux/man/3-members/"
description: "Members – members and senders accounting"
---

<p>Members – members and senders accounting</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iqueue.h&gt;</code></pre><p>Inherited by MembershipBookkeeping [private].</p><h3>Public Member Functions</h3><p>void setMembersCount (uint32 n) void increaseMembersCount () void decreaseMembersCount () uint32 getMembersCount () const void setSendersCount (uint32 n) void increaseSendersCount () void decreaseSendersCount () uint32 getSendersCount () const</p><h3>Protected Member Functions</h3><pre><code>Members ()
virtual ~Members ()</code></pre><h2>Detailed Description</h2>
<p>members and senders accounting</p>
<p>Records the number of members as well as active senders. For now, it is too simple.</p>

<p><b>Author</b></p>
<p>Federico Montesino Pouzols fedemp@altern.org</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>Members::Members () [inline], [protected]</h3> <h3>virtual Members::~Members () [inline], [protected], [virtual]</h3> <h2>Member Function Documentation</h2> <h3>void Members::decreaseMembersCount () [inline]</h3> <h3>void Members::decreaseSendersCount () [inline]</h3> <h3>uint32 Members::getMembersCount () const [inline]</h3> <h3>uint32 Members::getSendersCount () const [inline]</h3> <h3>void Members::increaseMembersCount () [inline]</h3> <h3>void Members::increaseSendersCount () [inline]</h3> <h3>void Members::setMembersCount (uint32 n) [inline]</h3> <h3>void Members::setSendersCount (uint32 n) [inline]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
