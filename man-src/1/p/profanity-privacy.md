---
title: "profanity-privacy(1)"
name: "profanity-privacy"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-privacy/"
description: "/privacy – the Profanity /privacy command."
---

<p>/privacy – the Profanity /privacy command.</p>
 <h2>DESCRIPTION</h2>
<p>Configure privacy settings. Also check the the following settings in /account: clientid to set the client identification name session_alarm to configure an alarm when more clients log in.</p>
 <h2>SYNOPSIS</h2>
<p>/privacy logging on|redact|off</p><p>/privacy os on|off</p><h2>ARGUMENTS</h2>
<p><b>logging on|redact|off</b></p>
<p>Switch chat logging. This will also disable logging in the internally used SQL database. Your messages will not be saved anywhere locally. This might have unintended consequences, such as not being able to decrypt OMEMO encrypted messages received later via MAM, and should be used with caution.</p>
<p><b>os on|off</b></p>
<p>Choose whether to include the OS name if a user asks for software information (XEP-0092).</p>
 <h2>EXAMPLES</h2>
<p>/privacy logging off</p>

<p>/privacy os off</p>
