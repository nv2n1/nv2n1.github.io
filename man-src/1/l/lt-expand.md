---
title: "lt-expand(1)"
name: "lt-expand"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lt-expand/"
description: "lt-expand – dictionary expander for Apertium"
---

<p><code>lt-expand</code> – dictionary expander for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lt-expand</code></td> <td>[<code>-a</code> | <code>-v</code> | <code>-l</code> | <code>-r</code> | <code>-m</code> | <code>-h</code>] <var>dictionary_file</var> [<var>output_file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lt-expand</code> is the application responsible for expanding a dictionary into a simple list of input string-output string pairs by eliminating paradigms through substitution and unfolding.</p>
<p>The output goes to <var>output_file</var> if it is present or to standard output if it is missing.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code>, <code>--alt</code></dt> 
<dd>Sets the value of the <b>alt</b> attribute to use in expansion</dd> 
<dt><code>-v</code>, <code>--var</code></dt> 
<dd>Sets the value of the <b>v</b> attribute to use in expansion of monodixes</dd> 
<dt><code>-l</code>, <code>--var-left</code></dt> 
<dd>Sets the value of the <b>vl</b> attribute to use in expansion of bidixes</dd> 
<dt><code>-r</code>, <code>--var-right</code></dt> 
<dd>Sets the value of the <b>vr</b> attribute to use in expansion of bidixes</dd> 
<dt><code>-m</code>, <code>--keep-boundaries</code></dt> 
<dd>Keep any morpheme boundaries defined by the &lt;m/&gt; symbol</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Prints a short help message</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><var>dictionary_file</var></dt> 
<dd>The input dictionary to expand.</dd> 
<dt><var>output_file</var></dt> 
<dd>Text containing the expanded dictionary information.</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-tagger(1), lt-comp(1), lt-proc(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
