---
title: "profanity-stamp(1)"
name: "profanity-stamp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-stamp/"
description: "/stamp – the Profanity /stamp command."
---

<p>/stamp – the Profanity /stamp command.</p>
 <h2>DESCRIPTION</h2>
<p>Set chat window stamp. The format of line in the chat window is: &quot;&lt;timestamp&gt; &lt;encryption sign&gt; &lt;stamp&gt; &lt;message&gt;&quot; where &lt;stamp&gt; is &quot;me:&quot; for outgoing messages or &quot;username@server/resource&quot; for incoming messages. This command allows to change &lt;stamp&gt; value.</p>
 <h2>SYNOPSIS</h2>
<p>/stamp outgoing &lt;string&gt;</p><p>/stamp incoming &lt;string&gt;</p><p>/stamp unset outgoing|incoming</p><h2>ARGUMENTS</h2>
<p><b>outgoing</b></p>
<p>Set outgoing stamp</p>
<p><b>incoming</b></p>
<p>Set incoming stamp</p>
<p><b>unset outgoing|incoming</b></p>
<p>Use the defaults</p>
 <h2>EXAMPLES</h2>
<p>/stamp outgoing --&gt;</p>

<p>/stamp incoming &lt;--</p>

<p>/stamp unset incoming</p>
