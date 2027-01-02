---
title: "profanity-who(1)"
name: "profanity-who"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-who/"
description: "/who – the Profanity /who command."
---

<p>/who – the Profanity /who command.</p>
 <h2>DESCRIPTION</h2>
<p>Show contacts or room occupants with chosen status, role or affiliation.</p>
 <h2>SYNOPSIS</h2>
<p>/who</p><p>/who online|offline|away|dnd|xa|chat|available|unavailable|any [&lt;group&gt;]</p><p>/who moderator|participant|visitor</p><p>/who owner|admin|member|none</p><h2>ARGUMENTS</h2>
<p><b>offline|away|dnd|xa|chat</b></p>
<p>Show contacts or room occupants with specified presence.</p>
<p><b>online</b></p>
<p>Contacts that are online, chat, away, xa, dnd.</p>
<p><b>available</b></p>
<p>Contacts that are available for chat - online, chat.</p>
<p><b>unavailable</b></p>
<p>Contacts that are not available for chat - offline, away, xa, dnd.</p>
<p><b>any</b></p>
<p>Contacts with any status (same as calling with no argument).</p>
<p><b>&lt;group&gt;</b></p>
<p>Filter the results by the specified roster group, not applicable in chat rooms.</p>
<p><b>moderator|participant|visitor</b></p>
<p>Room occupants with the specified role.</p>
<p><b>owner|admin|member|none</b></p>
<p>Room occupants with the specified affiliation.</p>
 <h2>EXAMPLES</h2>
<p>/who</p>

<p>/who xa</p>

<p>/who online friends</p>

<p>/who any family</p>

<p>/who participant</p>

<p>/who admin</p>
