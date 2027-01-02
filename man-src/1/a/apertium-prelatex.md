---
title: "apertium-prelatex(1)"
name: "apertium-prelatex"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-prelatex/"
description: "apertium-prelatex – LaTeX preprocessor for Apertium"
---

<p><code>apertium-prelatex</code> – LaTeX preprocessor for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-prelatex</code></td> <td>[<var>input_file</var> [<var>output_file</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>apertium-prelatex</code> This filter preprocess LaTeX as input transforming it into a deformatted “XMLish” LaTeX custom format. The output suitable for preprocess with apertium-deslatex(1) deformatter.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display this help.</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-deslatex(1), apertium-postlatex(1), apertium-postlatex-raw(1), apertium-relatex(1), lt-proc(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Complicated constructions in LaTeX (e.g., custom defined tags) are not (yet) supported.</p>
