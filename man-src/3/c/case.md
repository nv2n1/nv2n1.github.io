---
title: "case(3)"
name: "case"
section: "3"
letter: "c"
url: "/docs/linux/man/3-case/"
description: "case – Evaluate one of several scripts, depending on a given value"
---

<p>case – Evaluate one of several scripts, depending on a given value</p> <h2>SYNOPSIS</h2>
<p>case string ?in? patList body ?patList body ...?</p><p>case string ?in? {patList body ?patList body ...?}</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><i>Note: the </i><b>case</b><i> command is obsolete and is supported only</i> <i>for backward compatibility. At some point in the future it may be</i> <i>removed entirely. You should use the </i><b>switch</b><i> command instead.</i></p>
<p>The <b>case</b> command matches <i>string</i> against each of the <i>patList</i> arguments in order. Each <i>patList</i> argument is a list of one or more patterns. If any of these patterns matches <i>string</i> then <b>case</b> evaluates the following <i>body</i> argument by passing it recursively to the Tcl interpreter and returns the result of that evaluation. Each <i>patList</i> argument consists of a single pattern or list of patterns. Each pattern may contain any of the wild-cards described under <b>string match</b>. If a <i>patList</i> argument is <b>default</b>, the corresponding body will be evaluated if no <i>patList</i> matches <i>string</i>. If no <i>patList</i> argument matches <i>string</i> and no default is given, then the <b>case</b> command returns an empty string.</p>
<p>Two syntaxes are provided for the <i>patList</i> and <i>body</i> arguments. The first uses a separate argument for each of the patterns and commands; this form is convenient if substitutions are desired on some of the patterns or commands. The second form places all of the patterns and commands together into a single argument; the argument must have proper list structure, with the elements of the list being the patterns and commands. The second form makes it easy to construct multi-line case commands, since the braces around the whole list make it unnecessary to include a backslash at the end of each line. Since the <i>patList</i> arguments are in braces in the second form, no command or variable substitutions are performed on them; this makes the behavior of the second form different than the first form in some cases.</p>
 <h2>SEE ALSO</h2>
<p>switch(3tcl)</p>
 <h2>KEYWORDS</h2>
<p>case, match, regular expression</p>
