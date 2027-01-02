---
title: "profanity-invite(1)"
name: "profanity-invite"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-invite/"
description: "/invite – the Profanity /invite command."
---

<p>/invite – the Profanity /invite command.</p>
 <h2>DESCRIPTION</h2>
<p>Manage room invites. Send an invite to a contact for the current chat room. List received invites. Decline them using /invite decline and accept them using /join.</p>
 <h2>SYNOPSIS</h2>
<p>/invite send &lt;contact&gt; [&lt;message&gt;]</p><p>/invite list</p><p>/invite decline</p><h2>ARGUMENTS</h2>
<p><b>send &lt;contact&gt; [&lt;message&gt;]</b></p>
<p>The contact you wish to invite. And an optional message.</p>
<p><b>list</b></p>
<p>Show all rooms that you have been invited to, and not accepted or declined.</p>
<p><b>decline &lt;room&gt;</b></p>
<p>Decline a chat room invitation.</p>
 <h2>EXAMPLES</h2>
<p>/invite send gustavo@pollos.tx</p>

<p>/invite decline profanity@rooms.dismail.de</p>

<p>/invite list</p>
