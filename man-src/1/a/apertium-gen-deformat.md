---
title: "apertium-gen-deformat(1)"
name: "apertium-gen-deformat"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-gen-deformat/"
description: "apertium-gen-deformat – C++ deformatter generator for Apertium"
---

<p><code>apertium-gen-deformat</code> – C++ deformatter generator for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-gen-deformat</code></td> <td>[<code>-a</code> | <code>-A</code> | <code>-m</code> | <code>-M</code>] <var>input_file output_file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>apertium-gen-deformat</code> is a script which generates a C++ deformatter for a particular format. The deformatter reads in a format specification file in XML and outputs a C++ deformatter using <a href="/docs/linux/man/1-flex/">flex</a>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code></dt> 
<dd>Runs in apertium standard mode.</dd> 
<dt><code>-A</code></dt> 
<dd>Runs in apertium optimised mode (default)</dd> 
<dt><code>-m</code></dt> 
<dd>Runs in matxin standard mode. matxin is another open-source machine translation system: <a href="https://www.sourceforge.net/projects/matxin">https://www.sourceforge.net/projects/matxin</a></dd> 
<dt><code>-M</code></dt> 
<dd>Runs in matxin optimised mode</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display this help.</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-gen-reformat(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
