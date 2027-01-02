---
title: "apertium-transfer(1)"
name: "apertium-transfer"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-transfer/"
description: "apertium-transfer – language transfer program for Apertium"
---

<p><code>apertium-transfer</code> – language transfer program for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-transfer</code></td> <td>[<code>-n</code> <var>trules preproc biltrans</var> [<var>input</var> [<var>output</var>]]]</td> </tr>
</table><table> <tr> <td><code>apertium-transfer</code></td> <td><var>trules preproc</var> [<var>input</var> [<var>output</var>]]</td> </tr>
</table><table> <tr> <td><code>apertium-transfer</code></td> <td><code>-x</code> <var>extended trules preproc biltrans</var> [<var>input</var> [<var>output</var>]]</td> </tr>
</table><table> <tr> <td><code>apertium-transfer</code></td> <td><code>-c</code> <var>trules preproc biltrans</var> [<var>input</var> [<var>output</var>]]</td> </tr>
</table><table> <tr> <td><code>apertium-transfer</code></td> <td><code>-t</code> <var>trules preproc biltrans</var> [<var>input</var> [<var>output</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>apertium-transfer</code> is the program that performs the transfer from input language into output language. Normally this program will not be used independently, but in combination with other programs.</p> <h2>FILES</h2>
<p>These are the five files that can be used with this command:</p>
<dl> 
<dt><var>trules</var></dt> 
<dd>Transfer rules file</dd> 
<dt><var>preproc</var></dt> 
<dd>Result of preprocess trules file</dd> 
<dt><var>biltrans</var></dt> 
<dd>Bilingual letter transducer file</dd> 
<dt><var>infile</var></dt> 
<dd>Input file (stdin by default).</dd> 
<dt><var>outfile</var></dt> 
<dd>Output file (stdout by default).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><code>-n</code></dt> 
<dd>Do not use a bilingual dictionary to process the input.</dd> 
<dt><code>-x</code> <var>bindix</var></dt> 
<dd>extended mode with user dictionary</dd> 
<dt><code>-c</code></dt> 
<dd>case-sensitiveness while accessing bilingual dictionary</dd> 
<dt><code>-t</code></dt> 
<dd>trace mode: show rule numbers and matched content</dd> 
<dt><code>-T</code></dt> 
<dd>extended trace mode, for use with apertium-transfer-tools</dd> 
<dt><code>-z</code></dt> 
<dd>null-flushing output on</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
