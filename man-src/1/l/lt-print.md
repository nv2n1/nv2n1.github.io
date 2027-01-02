---
title: "lt-print(1)"
name: "lt-print"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lt-print/"
description: "lt-print – compiled dictionary printer for Apertium"
---

<p><code>lt-print</code> – compiled dictionary printer for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lt-print</code></td> <td>[<code>-a</code> | <code>-H</code>] <var>bin_file</var> [<var>output_file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lt-print</code> is the application responsible for printing compiled dictionaries in ATT format.</p>
<dl> 
<dt><var>bin_file</var></dt> 
<dd>The compiled input file.</dd> 
<dt><var>output_file</var></dt> 
<dd>The transducer in ATT format.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a,</code> <code>--alpha</code></dt> 
<dd>print transducer alphabet instead of transducers</dd> 
 <dd style="width: auto;"> </dd> 
<dt><code>-H</code>, <code>--hfst</code></dt> 
<dd>use HFST-compatible character escapes, e.g. @_SPACE_@ for spaces and @0@ for epsilons.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Prints a short help message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-tagger(1), lt-comp(1), lt-expand(1), lt-proc(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Currently requires a UTF-8 locale (and doesn't crash if it doesn't have one).</p>
