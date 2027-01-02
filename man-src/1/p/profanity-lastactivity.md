---
title: "profanity-lastactivity(1)"
name: "profanity-lastactivity"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-lastactivity/"
description: "/lastactivity – the Profanity /lastactivity command."
---

<p>/lastactivity – the Profanity /lastactivity command.</p>
 <h2>DESCRIPTION</h2>
<p>Enable/disable sending last activity, and send last activity requests.</p>
 <h2>SYNOPSIS</h2>
<p>/lastactivity set on|off</p><p>/lastactivity get [&lt;jid&gt;]</p><h2>ARGUMENTS</h2>
<p><b>on|off</b></p>
<p>Enable or disable sending of last activity.</p>
<p><b>&lt;jid&gt;</b></p>
<p>The JID of the entity to query. Omitting the JID will query your server for its uptime.</p>
 <h2>EXAMPLES</h2>
<p>/lastactivity get</p>

<p>/lastactivity set off</p>

<p>/lastactivity get freyja@asgaard.edda</p>

<p>/lastactivity get freyja@asgaard.edda/laptop</p>

<p>/lastactivity get someserver.com</p>
