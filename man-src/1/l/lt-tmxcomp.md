---
title: "lt-tmxcomp(1)"
name: "lt-tmxcomp"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lt-tmxcomp/"
description: "lt-tmxcomp – translation memories compiler for Apertium"
---

<p><code>lt-tmxcomp</code> – translation memories compiler for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lt-tmxcomp</code></td> <td><var>lang1</var>-<var>lang2</var> <var>tmx_file</var> <var>output_file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lt-comp</code> is the application responsible for compiling translation memories in the TMX format used by lt-tmxproc(1) in Apertium into a compact and efficient representation (a class of finite-state transducers called augmented letter transducers).</p> <h2>OPTIONS</h2>
<dl> 
<dt><var>lang1</var></dt> 
<dd>Input language</dd> 
<dt><var>lang2</var></dt> 
<dd>Output language</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><var>tmx_file</var></dt> 
<dd>The input translation memory, in TMX format.</dd> 
<dt><var>output_file</var></dt> 
<dd>The compiled translation memory (a finite state transducer).</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1), lt-tmxproc(1)</p> <h2>AUTHOR</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
