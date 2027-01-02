---
title: "apertium-extract-caps(1)"
name: "apertium-extract-caps"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-extract-caps/"
description: "apertium-extract-caps – tool to extract word capitalization to word-bound blanks for Apertium"
---

<p><code>apertium-extract-caps</code> – tool to extract word capitalization to word-bound blanks for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-extract-caps</code></td> <td>[<code>-s</code>] [<code>-z</code>] [<var>input</var> [<var>output</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This is a tool intended to be run in an Apertium pipeline following the part-of-speech tagger. It records the capitalization of the input word and the dictionary entry in the source language in a word-bound blank so that it can be used by apertium-restore-caps(1) to determine the appropriate capitalization in the target language.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-s</code></dt> 
<dd>include the surface form in the output (by default it will be discarded)</dd> 
<dt><code>-z</code></dt> 
<dd>flush buffer on the null character</dd>
</dl> <h2>FILES</h2>
<p>These are the kinds of files that can be used with this command:</p>
<dl> 
<dt><var>input</var>, <var>output</var></dt> 
<dd>Represent the input and output files. By default they are the standard input and standard output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium-restore-caps(1), apertium-compile-caps(1), apertium-validate-crx(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022 Apertium This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
