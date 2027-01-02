---
title: "apertium-deslatex(1)"
name: "apertium-deslatex"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-deslatex/"
description: "apertium-deslatex – LaTeX format processor for Apertium"
---

<p><code>apertium-deslatex</code> – LaTeX format processor for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-deslatex</code></td> <td>[<code>-hin</code>] [<var>input_file</var> [<var>output_file</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This tool is part of <a href="https://apertium.org/">the Apertium open-source machine translation toolbox</a>.</p>
<p>The <code>apertium-deslatex</code> filter preprocesses apertium-prelatex(1) output to a deformatted “XMLish” LaTeX custom format. The output is suitable for processing with lt-proc(1). Format information (newlines, tabs, etc.) is enclosed in brackets so that lt-proc(1) treats it as whitespace between words.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display this help.</dd> 
<dt><code>-i</code></dt> 
<dd>Makes the addition of trailing sentence terminator (‘<code>.</code>’) unconditional, often leading to duplicates.</dd> 
<dt><code>-n</code></dt> 
<dd>Suppresses the addition of a trailing sentence terminator.</dd>
</dl> <h2>EXAMPLES</h2>
<p>You could write the following to show how the word “gener” is analysed:</p>
<p><code>echo &quot;&lt;textit/&gt;&lt;CONTENTS&gt;gener&lt;/CONTENTS&gt;&quot; | apertium-deslatex | lt-proc ca-es.automorf.bin</code></p> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-destxt(1), apertium-postlatex(1), apertium-postlatex-raw(1), apertium-prelatex(1), apertium-relatex(1), lt-proc(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Complicated constructions in LaTeX (e.g., custom defined tags) are not (yet) supported.</p>
