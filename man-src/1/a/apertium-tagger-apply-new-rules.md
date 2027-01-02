---
title: "apertium-tagger-apply-new-rules(1)"
name: "apertium-tagger-apply-new-rules"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-tagger-apply-new-rules/"
description: "apertium-tagger-apply-new-rules – rule enforcer for Apertium"
---

<p><code>apertium-tagger-apply-new-rules</code> – rule enforcer for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-tagger-apply-new-rules</code></td> <td><code>-i</code> <var>input_file</var> <code>-o</code> <var>output_file</var> <code>-x</code> <var>rules_file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>apertium-tagger-apply-new-rules</code> is used to forbid and enforce rules which are applied to the given HMM parameters.</p>
<p>Note that the TSX file provided with <code>--tsxfile</code> <i>must</i> be equal, in terms of label definitions, to the one used when training the HMM parameters that are to be modified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-i</code>, <code>--filein</code></dt> 
<dd>Specify the file with the HMM parameter to process</dd> 
<dt><code>-o</code>, <code>--fileout</code></dt> 
<dd>To specify the file to which the HMM will be written</dd> 
<dt><code>-x</code>, <code>--tsxfile</code></dt> 
<dd>File containing the rules to apply</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-tagger(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005–2007 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
