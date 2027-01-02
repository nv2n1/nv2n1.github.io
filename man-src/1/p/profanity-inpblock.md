---
title: "profanity-inpblock(1)"
name: "profanity-inpblock"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-inpblock/"
description: "/inpblock – the Profanity /inpblock command."
---

<p>/inpblock – the Profanity /inpblock command.</p>
 <h2>DESCRIPTION</h2>
<p>How long to wait for keyboard input before checking for new messages or checking for state changes such as 'idle'.</p>
 <h2>SYNOPSIS</h2>
<p>/inpblock timeout &lt;millis&gt;</p><p>/inpblock dynamic on|off</p><h2>ARGUMENTS</h2>
<p><b>timeout &lt;millis&gt;</b></p>
<p>Time to wait (1-1000) in milliseconds before reading input from the terminal buffer, default: 1000.</p>
<p><b>dynamic on|off</b></p>
<p>Start with 0 millis and dynamically increase up to timeout when no activity, default: on.</p>
