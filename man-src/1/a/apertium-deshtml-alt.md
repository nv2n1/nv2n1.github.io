---
title: "apertium-deshtml-alt(1)"
name: "apertium-deshtml-alt"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-deshtml-alt/"
description: "apertium-deshtml-alt – HTML format processor for Apertium with alt-translation"
---

<p><code>apertium-deshtml-alt</code> – HTML format processor for Apertium with alt-translation</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-deshtml-alt</code></td> <td>[<code>-hino</code>] [<var>input_file</var> [<var>output_file</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This tool is part of <a href="https://apertium.org/">the Apertium open-source machine translation toolbox</a>.</p>
<p><code>apertium-deshtml-alt</code> is an HTML format processor. Data should be passed through this processor before being piped to lt-proc(1). The program takes input in the form of an HTML document and produces output suitable for processing with lt-proc(1). HTML tags and other format information are enclosed in brackets so that lt-proc(1) treats them as whitespace between words. Unlike apertium-deshtml(1) it unwraps the alt-attribute of images, letting the alt-text be translated.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display this help.</dd> 
<dt><code>-i</code></dt> 
<dd>Makes the addition of trailing sentence terminator (‘<code>.</code>’) unconditional, often leading to duplicates.</dd> 
<dt><code>-n</code></dt> 
<dd>Suppresses the addition of a trailing sentence terminator.</dd> 
<dt><code>-o</code></dt> 
<dd>Inserts a &quot;❡&quot; (U+2761 CURVED STEM PARAGRAPH SIGN ORNAMENT) at the end of &lt;h[1–6]&gt; and &lt;title&gt; tags.</dd>
</dl> <h2>EXAMPLES</h2>
<p>You could write the following to show how the word “gener” is analysed:</p>
<p><code>echo &quot;&lt;b&gt;gener&lt;/b&gt;&lt;img alt=&quot;gener&quot;/&gt;&quot; | apertium-deshtml-alt | lt-proc ca-es.automorf.bin</code></p> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-desrtf(1), apertium-destxt(1), apertium-rehtml(1), apertium-rehtml-noent(1), lt-proc(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2019 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
