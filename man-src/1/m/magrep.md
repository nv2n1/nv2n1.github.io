---
title: "magrep(1)"
name: "magrep"
section: "1"
letter: "m"
url: "/docs/linux/man/1-magrep/"
description: "magrep – search messages matching a pattern"
---

<p><code>magrep</code> – search messages matching a pattern</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>magrep</code></td> <td>[<code>-c</code> | <code>-h</code> | <code>-o</code> | <code>-p</code> | <code>-q</code> | <code>-m</code> <var>max</var>] [<code>-v</code>] [<code>-i</code>] [<code>-l</code>] [<code>-a</code> | <code>-d</code>] <var>header</var><code>:</code><var>regex</var> [<var>msgs ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>magrep</code> prints the names of files from the specified <var>msgs</var> if the value of <var>header</var> matches the POSIX Extended Regular Expression <var>regex</var>. (See mmsg(7) for the message argument syntax.)</p>
<p>If <var>header</var> is empty, <code>magrep</code> matches against the maildir flags of <var>msgs</var>.</p>
<p>If <var>header</var> is ‘<code>*</code>’, <code>magrep</code> searches for the pattern in any header.</p>
<p>If <var>header</var> is ‘<code>/</code>’, <code>magrep</code> searches any plain text parts of the <var>msgs</var> body.</p>
<p>If no <var>msgs</var> are specified and <code>magrep</code> is used interactively, the current sequence will be searched.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Search for <var>regex</var> in RFC 2822 address <var>header</var> parts only.</dd> 
<dt><code>-c</code></dt> 
<dd>Only print a count of matching headers. If <code>-v</code> is specified, count non-matching headers instead.</dd> 
<dt><code>-d</code></dt> 
<dd>Decode the <var>header</var> according to RFC 2047 prior to searching.</dd> 
<dt><code>-h</code></dt> 
<dd>Like <code>-p</code> but do not print the file name.</dd> 
<dt><code>-i</code></dt> 
<dd>Match <var>regex</var> case insensitively.</dd> 
<dt><code>-l</code></dt> 
<dd>Only search a message until a match has been found.</dd> 
<dt><code>-m</code> <var>max</var></dt> 
<dd>Do not show more than <var>max</var> matches.</dd> 
<dt><code>-o</code></dt> 
<dd>Print each match only, not the entire line. This option is ignored if <code>-c</code>, <code>-q</code> or <code>-v</code> is specified.</dd> 
<dt><code>-p</code></dt> 
<dd>Print the filename, the header and the matching line for each of the matched <var>msgs</var>. If <code>-o</code> is specified each match is printed, instead of the matching line. This option is ignored if <code>-c</code>, <code>-q</code> or <code>-v</code> is specified.</dd> 
<dt><code>-q</code></dt> 
<dd>Quiet mode: do not print anything, quit as soon as possible.</dd> 
<dt><code>-v</code></dt> 
<dd>Invert the match; print (or count) all files where <var>regex</var> does not match.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>magrep</code> utility exits 0 on success, 1 if no match was found and &gt;1 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grep/">grep</a>(1), mmsg(7), <a href="/docs/linux/man/7-regex/">regex</a>(7) / <a href="/docs/linux/man/7-re_format/">re_format</a>(7)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>TRIVIA</h2>
<p><code>magrep</code> is not called mgrep because many tools with this name already exist.</p> <h2>LICENSE</h2>
<p><code>magrep</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>
