---
title: "apertium-restore-caps(1)"
name: "apertium-restore-caps"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-restore-caps/"
description: "apertium-restore-caps – capitalization restoration module for Apertium"
---

<p><code>apertium-restore-caps</code> – capitalization restoration module for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-restore-caps</code></td> <td>[<code>-z</code>] <var>rule_file</var> [<var>input</var> [<var>output</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This is a tool intended to be run as the final step in an Apertium pipeline which determines the appropriate capitalization of each word on the basis of how it was capitalized in the input text as extracted by apertium-extract-caps(1) earlier in the pipeline and the capitalization of the form listed in the bilingual dictionary.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-z</code></dt> 
<dd>flush buffer on the null character</dd>
</dl> <h2>FILES</h2>
<p>These are the kinds of files that can be used with this command:</p>
<dl> 
<dt><var>rule_file</var></dt> 
<dd>A file with extension .crx.bin that holds the result of compiling the rules using apertium-compile-caps(1).</dd> 
<dt><var>input</var>, <var>output</var></dt> 
<dd>Represent the input and output files. By default they are the standard input and standard output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium-extract-caps(1), apertium-compile-caps(1), apertium-validate-crx(1),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022 Apertium This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
