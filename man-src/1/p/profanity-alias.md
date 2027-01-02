---
title: "profanity-alias(1)"
name: "profanity-alias"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-alias/"
description: "/alias – the Profanity /alias command."
---

<p>/alias – the Profanity /alias command.</p>
 <h2>DESCRIPTION</h2>
<p>Add, remove or list command aliases.</p>
 <h2>SYNOPSIS</h2>
<p>/alias list</p><p>/alias add &lt;name&gt; &lt;value&gt;</p><p>/alias remove &lt;name&gt;</p><h2>ARGUMENTS</h2>
<p><b>list</b></p>
<p>List all aliases.</p>
<p><b>add &lt;name&gt; &lt;value&gt;</b></p>
<p>Add a new command alias. The alias name must not contain any space characters.</p>
<p><b>remove &lt;name&gt;</b></p>
<p>Remove a command alias.</p>
 <h2>EXAMPLES</h2>
<p>/alias add friends /who online friends</p>

<p>/alias add /q /quit</p>

<p>/alias add urg /msg odin@valhalla.edda [URGENT]</p>

<p>/alias add afk /status set away &quot;Away From Keyboard&quot;</p>

<p>/alias remove q</p>

<p>/alias list</p>
