---
title: "checkbrack(1)"
name: "checkbrack"
section: "1"
letter: "c"
url: "/docs/linux/man/1-checkbrack/"
description: "checkbrack – check parenthesis and bracket count"
---

<p>checkbrack – check parenthesis and bracket count</p> <h2>Syntax</h2>
<p><b>checkbrack</b> <i>file</i>...</p> <h2>Description</h2>
<p>Displays each line of the file(s), together with their open bracket count that is reached at the end of line. Particularly, it allows you to find missing closing brackets. This is especially helpful because the Perl interpreter for example has problems telling you where exactly something went wrong.</p> <h2>Example</h2>
<pre>$ checkbrack /usr/lib/hxtools/bin/checkbrack | less -S
#   () [] {}
13  0  0  1 foreach my $file (@ARGV) {
14  0  0  1     if (!-f $file) { next; }
15  0  0  1     print &quot;Displaying $file...0;
16  0  0  2     if (!open(IN, &quot;&lt; $file&quot;)) {
17  0  0  2         print &quot;Error opening $file: $!0;
18  0  0  2         next;
19  0  0  1     }</pre>
<p>The numbers at the front are: line number, number of unclosed left parentheses, number of unclosed left square brackets and number of unclosed left square braces.</p>
<p>At the end of line 19, we would need to close one more brace to make it syntactically valid code.</p>
<p>The interesting thing of this, that if GCC, Perl or whatever outputs an error and you do not figure out what it means — that is often the case with missing braces — run checkbrack on the source file, skip to the end, and watch the brace counts.</p>
<p>Scroll up until the brace counts seem normal (i.e. 0 open braces) at outside any function.</p> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
