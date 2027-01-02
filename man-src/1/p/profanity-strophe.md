---
title: "profanity-strophe(1)"
name: "profanity-strophe"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-strophe/"
description: "/strophe – the Profanity /strophe command."
---

<p>/strophe – the Profanity /strophe command.</p>
 <h2>DESCRIPTION</h2>
<p>Modify libstrophe settings.</p>
 <h2>SYNOPSIS</h2>
<p>/strophe verbosity 0-3</p><p>/strophe sm on|no-resend|off</p><h2>ARGUMENTS</h2>
<p><b>verbosity 0-3</b></p>
<p>Set libstrophe verbosity level when log level is 'DEBUG'.</p>
<p><b>sm on|no-resend|off</b></p>
<p>Enable or disable Stream-Management (SM) as of XEP-0198. The 'no-resend' option enables SM, but won't re-send un-ACK'ed messages on re-connect.</p>
 <h2>EXAMPLES</h2>
<p>/strophe verbosity 3</p>

<p>/strophe sm no-resend</p>
