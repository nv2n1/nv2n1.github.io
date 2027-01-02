---
title: "profanity-status(1)"
name: "profanity-status"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-status/"
description: "/status – the Profanity /status command."
---

<p>/status – the Profanity /status command.</p>
 <h2>DESCRIPTION</h2>
<p>/status get: Find out a contact, or room members presence information. /status set: set own status.</p>
 <h2>SYNOPSIS</h2>
<p>/status set &lt;state&gt; ["&lt;message&gt;"]</p><p>/status get &lt;contact&gt;|&lt;nick&gt;</p><h2>ARGUMENTS</h2>
<p><b>&lt;state&gt;</b></p>
<p>Own status. Possible values: chat, online, away, dnd, xa</p>
<p><b>&lt;message&gt;</b></p>
<p>Optional message to use with the status. Needs quotation marks if it's more than one word.</p>
<p><b>&lt;contact&gt;</b></p>
<p>The contact who's presence you which to see.</p>
<p><b>&lt;nick&gt;</b></p>
<p>If in a chat room, the occupant who's presence you wish to see.</p>
 <h2>EXAMPLES</h2>
<p>/status get odin@valhalla.edda</p>

<p>/status get jon</p>

<p>/status set online</p>
