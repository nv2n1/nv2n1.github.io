---
title: "demandoc(1)"
name: "demandoc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-demandoc/"
description: "demandoc – emit only text of UNIX manuals"
---

<p><code>demandoc</code> – emit only text of UNIX manuals</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>demandoc</code></td> <td>[<code>-w</code>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>demandoc</code> utility emits only the text portions of well-formed <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and <a href="/docs/linux/man/7-man/">man</a>(7) UNIX manual files.</p>
<p>By default, <code>demandoc</code> parses standard input and outputs only text nodes, preserving line and column position. Escape sequences are omitted from the output.</p>
<p>Its arguments are as follows:</p>
<dl> 
<dt><code>-w</code></dt> 
<dd>Output a word list. This outputs each word of text on its own line. A &quot;word&quot;, in this case, refers to whitespace-delimited terms beginning with at least two letters and not consisting of any escape sequences. Words have their leading and trailing punctuation (double-quotes, sentence punctuation, etc.) stripped.</dd> 
<dt><var>file ...</var></dt> 
<dd>The input files.</dd>
</dl>
<p>If a document is not well-formed, it is skipped.</p>
<p>The <code>-i</code>, <code>-k</code>, <code>-m</code>, and <code>-p</code> flags are silently discarded for calling compatibility with the historical deroff.</p> <h2>EXIT STATUS</h2>
<p>The <code>demandoc</code> utility exits with one of the following values:</p>

<dl> 
<dt>0</dt> 
<dd>No errors occurred.</dd> 
<dt>6</dt> 
<dd>An operating system error occurred, for example memory exhaustion or an error accessing input files. Such errors cause <code>demandoc</code> to exit at once, possibly in the middle of parsing or formatting a file. The output databases are corrupt and should be removed .</dd>
</dl> <h2>EXAMPLES</h2>
<p>The traditional usage of <code>demandoc</code> is for spell-checking manuals on BSD. This is accomplished as follows (assuming British spelling):</p>

<p><code>$ demandoc -w file.1 | spell -b</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), <a href="/docs/linux/man/7-man/">man</a>(7), <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7)</p> <h2>HISTORY</h2>
<p><code>demandoc</code> replaces the historical deroff utility for handling modern <a href="/docs/linux/man/7-man/">man</a>(7) and <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) documents.</p> <h2>AUTHORS</h2>
<p>The <code>demandoc</code> utility was written by Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt;.</p>
