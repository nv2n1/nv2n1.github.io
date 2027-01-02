---
title: "apertium-interchunk(1)"
name: "apertium-interchunk"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-interchunk/"
description: "apertium-interchunk – intermediate interchunk processor for Apertium"
---

<p><code>apertium-interchunk</code> – intermediate interchunk processor for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-interchunk</code></td> <td>[<code>-tz</code>] <var>trules preproc</var> [<var>input</var> [<var>output</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This is an intermediate tool from Apertium level 2 engine. You should never have to use it independently.</p>
<p>It is the second transfer module of the Apertium level 2 transfer model after apertium-transfer(1) and before apertium-postchunk(1).</p>
<p>It takes care of interchunk processing operations such as chunk reordering, changes in the morphosyntactical features of chunks according to the information in neighboring chunks, or generating new chunks.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-t</code></dt> 
<dd>trace mode</dd> 
<dt><code>-z</code></dt> 
<dd>flush buffer on the null character</dd>
</dl> <h2>FILES</h2>
<p>These are the kinds of files that can be used with this command:</p>
<dl> 
<dt><var>trules</var></dt> 
<dd>A rules file with extension .t2x.</dd> 
<dt><var>preproc</var></dt> 
<dd>A file with extension .t2x.bin that holds the result of preprocessing the <var>trules</var> file with apertium-preprocess-transfer(1).</dd> 
<dt><var>input</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>output</var></dt> 
<dd>Represent the input and output files. By default they are the standard input and standard output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium-gen-modes(1), apertium-postchunk(1), apertium-transfer(1), apertium-validate-interchunk(1), apertium-validate-modes(1), apertium-validate-postchunk(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
