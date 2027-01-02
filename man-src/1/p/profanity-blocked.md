---
title: "profanity-blocked(1)"
name: "profanity-blocked"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-blocked/"
description: "/blocked – the Profanity /blocked command."
---

<p>/blocked – the Profanity /blocked command.</p>
 <h2>DESCRIPTION</h2>
<p>Manage blocked users (XEP-0191), calling with no arguments shows the current list of blocked users. To blog a certain user in a MUC use the following as jid: room@conference.example.org/spammy-userIt is also possible to block and report (XEP-0377) a user with the report-abuse and report-spam commands. For spam reporting, please include the content of the spam message as evidence for the service operator.</p>
 <h2>SYNOPSIS</h2>
<p>/blocked</p><p>/blocked add [&lt;jid&gt;]</p><p>/blocked report-abuse [&lt;jid&gt;] [&lt;message&gt;]</p><p>/blocked report-spam [&lt;jid&gt;] [&lt;message&gt;]</p><p>/blocked remove &lt;jid&gt;</p><h2>ARGUMENTS</h2>
<p><b>add [&lt;jid&gt;]</b></p>
<p>Block the specified Jabber ID. If in a chat window and no jid is specified, the current recipient will be blocked.</p>
<p><b>remove &lt;jid&gt;</b></p>
<p>Remove the specified Jabber ID from the blocked list.</p>
<p><b>report-abuse &lt;jid&gt; [&lt;message&gt;]</b></p>
<p>Report a user for abuse with an optional description of the behavior.</p>
<p><b>report-spam &lt;jid&gt; [&lt;message&gt;]</b></p>
<p>Report a user for spam, including the actual spam message as evidence.</p>
 <h2>EXAMPLES</h2>
<p>/blocked add hel@helheim.edda</p>

<p>/blocked report-abuse hel@helheim.edda Harassing me in MUC</p>

<p>/blocked report-spam spambot@example.com &quot;You won a free prize!&quot;</p>

<p>/blocked add profanity@rooms.dismail.de/spammy-user</p>
