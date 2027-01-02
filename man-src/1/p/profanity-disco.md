---
title: "profanity-disco(1)"
name: "profanity-disco"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-disco/"
description: "/disco – the Profanity /disco command."
---

<p>/disco – the Profanity /disco command.</p>
 <h2>DESCRIPTION</h2>
<p>Find out information about an entities supported services. Calling with no arguments will query the server you are currently connected to. This includes discovering contact addresses for XMPP services (XEP-0157).</p>
 <h2>SYNOPSIS</h2>
<p>/disco info [&lt;jid&gt;]</p><p>/disco items [&lt;jid&gt;]</p><h2>ARGUMENTS</h2>
<p><b>info [&lt;jid&gt;]</b></p>
<p>List protocols and features supported by an entity.</p>
<p><b>items [&lt;jid&gt;]</b></p>
<p>List items associated with an entity.</p>
 <h2>EXAMPLES</h2>
<p>/disco info</p>

<p>/disco items myserver.org</p>

<p>/disco items conference.jabber.org</p>

<p>/disco info odin@valhalla.edda/laptop</p>
