---
title: "profanity-help(1)"
name: "profanity-help"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-help/"
description: "/help – the Profanity /help command."
---

<p>/help – the Profanity /help command.</p>
 <h2>DESCRIPTION</h2>
<p>Help on using Profanity. Passing no arguments list help areas. For command help, optional arguments are shown using square brackets, arguments representing variables rather than a literal name are surrounded by angle brackets. Arguments that may be one of a number of values are separated by a pipe e.g. val1|val2|val3.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/help [&lt;area&gt;|&lt;command&gt;|search_all|search_any] [&lt;search_terms&gt;]</code></pre><h2>ARGUMENTS</h2>
<p><b>&lt;area&gt;</b></p>
<p>Summary help for commands in a certain area of functionality.</p>
<p><b>&lt;command&gt;</b></p>
<p>Full help for a specific command, for example '/help connect'.</p>
<p><b>search_all &lt;search_terms&gt;</b></p>
<p>Search commands for returning matches that contain all of the search terms.</p>
<p><b>search_any &lt;search_terms&gt;</b></p>
<p>Search commands for returning matches that contain any of the search terms.</p>
 <h2>EXAMPLES</h2>
<p>/help search_all presence online</p>

<p>/help commands</p>

<p>/help presence</p>

<p>/help who</p>
