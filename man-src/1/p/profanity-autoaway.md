---
title: "profanity-autoaway(1)"
name: "profanity-autoaway"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-autoaway/"
description: "/autoaway – the Profanity /autoaway command."
---

<p>/autoaway – the Profanity /autoaway command.</p>
 <h2>DESCRIPTION</h2>
<p>Manage autoaway settings for idle time.</p>
 <h2>SYNOPSIS</h2>
<p>/autoaway mode idle|away|off</p><p>/autoaway time away|xa &lt;minutes&gt;</p><p>/autoaway message away|xa &lt;message&gt;|off</p><p>/autoaway check on|off</p><h2>ARGUMENTS</h2>
<p><b>mode idle</b></p>
<p>Sends idle time, status remains online.</p>
<p><b>mode away</b></p>
<p>Sends away and xa presence as well as idle time.</p>
<p><b>mode off</b></p>
<p>Disabled (default).</p>
<p><b>time away &lt;minutes&gt;</b></p>
<p>Number of minutes before the away presence is sent, default: 15.</p>
<p><b>time xa &lt;minutes&gt;</b></p>
<p>Number of minutes before the xa presence is sent, default: 0 (disabled).</p>
<p><b>message away &lt;message&gt;</b></p>
<p>Optional message to send with the away presence, default: off (disabled).</p>
<p><b>message xa &lt;message&gt;</b></p>
<p>Optional message to send with the xa presence, default: off (disabled).</p>
<p><b>message away off</b></p>
<p>Send no message with away presence.</p>
<p><b>message xa off</b></p>
<p>Send no message with xa presence.</p>
<p><b>check on|off</b></p>
<p>When enabled, checks for activity and sends online presence, default: on.</p>
 <h2>EXAMPLES</h2>
<p>/autoaway mode away</p>

<p>/autoaway time away 30</p>

<p>/autoaway message away Away from computer for a while</p>

<p>/autoaway time xa 120</p>

<p>/autoaway message xa Away from computer for a very long time</p>

<p>/autoaway check off</p>
