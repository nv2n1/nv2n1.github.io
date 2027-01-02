---
title: "lsx-comp(1)"
name: "lsx-comp"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsx-comp/"
description: "lt-comp – augmented letter transducer compiler for Apertium"
---

<p><code>lt-comp</code> – augmented letter transducer compiler for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lt-comp</code></td> <td>[<code>-a</code> | <code>-v</code> | <code>-l</code> | <code>-r</code> | <code>-m</code> | <code>-h</code>] <code>lr</code> | <code>rl</code> <var>dictionary_file</var> <var>output_file</var> [<var>acx_file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>lt-comp</code> is the application responsible for compiling dictionaries used by lt-proc(1) in Apertium into a compact and efficient representation (a class of finite-state transducers called augmented letter transducers).</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code>, <code>--alt</code></dt> 
<dd>Sets the value of the <b>alt</b> attribute to use in compilation. <p>Note that if no value is set, all entries containing an <i>alt</i> attribute are omitted.</p> </dd> 
<dt><code>-v</code>, <code>--var</code></dt> 
<dd>Sets the value of the <b>v</b> attribute to use in compilation. This should only be used with monodixes; for bidixes, see <code>-l</code> and <code>-r</code>. <p>Note that if no value is set, all entries containing a <b>v</b> attribute are considered to be <i>left-to-right</i>.</p> </dd> 
<dt><code>-l</code>, <code>--var-left</code></dt> 
<dd>Sets the value of the <b>vl</b> attribute for use in compilation of bidixes. “Left” here refers to the side of the dictionary, so this option is only valid in <code>rl</code> mode.</dd> 
<dt><code>-r</code>, <code>--var-right</code></dt> 
<dd>Sets the value of the <b>vr</b> attribute for use in compilation of bidixes. “Right” here refers to the side of the dictionary, so this option is only valid in <code>lr</code> mode.</dd> 
<dt><code>-m</code>, <code>--keep-boundaries</code></dt> 
<dd>Keep any morpheme boundaries defined by the '&lt;m/&gt;' symbol</dd> 
<dt><code>-H</code>, <code>--hfst</code></dt> 
<dd>expect HFST symbols</dd> 
<dt><code>-S</code>, <code>--no-split</code></dt> 
<dd>don't attempt to split into word and punctuation transducers</dd> 
<dt><code>-j</code>, <code>--jobs</code></dt> 
<dd>Parallelise minimisation by using one cpu core per section. By default, this also creates a new section after 50.000 entries. You can override this number by setting the environment variable LT_MAX_SECTION_ENTRIES to some number. If set to 0, sections are never split (but kept exactly as in the dix file). You can also set the environment variable LT_JOBS=true if you always want parallel minimisation even if lt-comp was called without this option.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Prints a short help message.</dd> 
<dt><code>lr</code></dt> 
<dd>The resulting transducer will process dictionary entries <i>left-to-right</i>.</dd> 
<dt><code>rl</code></dt> 
<dd>The resulting transducer will process dictionary entries <i>right-to-left</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><var>dictionary_file</var></dt> 
<dd>The input dictionary.</dd> 
<dt><var>output_file</var></dt> 
<dd>The compiled dictionary (a finite state transducer).</dd> 
<dt><var>acx_file</var></dt> 
<dd>Optional XML file of equivalent characters in monodices.</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-tagger(1), lt-expand(1), lt-proc(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
