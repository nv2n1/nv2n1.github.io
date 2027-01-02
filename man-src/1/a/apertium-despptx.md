---
title: "apertium-despptx(1)"
name: "apertium-despptx"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-despptx/"
description: "apertium-despptx – Office Open XML Presentation format processor for Apertium"
---

<p><code>apertium-despptx</code> – Office Open XML Presentation format processor for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-despptx</code></td> <td>[<code>-hin</code>] [<var>input_file</var> [<var>output_file</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>apertium-despptx</code> is an PPTX format processor. Data should be passed through this processor before being piped to lt-proc(1). The program takes input in the form of an PPTX document and produces output suitable for processing with lt-proc(1). PPTX tags and other format information are enclosed in brackets so that lt-proc(1) treats them as whitespace between words.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display this help.</dd> 
<dt><code>-i</code></dt> 
<dd>Makes the addition of trailing sentence terminator (‘<code>.</code>’) unconditional, often leading to duplicates.</dd> 
<dt><code>-n</code></dt> 
<dd>Suppresses the addition of a trailing sentence terminator.</dd>
</dl> <h2>EXAMPLES</h2>
<p>You could write the following to show how the word “gener” is analysed:</p>
<p><code>echo &quot;&lt;b&gt;gener&lt;/b&gt;&quot; | apertium-despptx | lt-proc ca-es.automorf.bin</code></p> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-desrtf(1), apertium-destxt(1), lt-proc(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
