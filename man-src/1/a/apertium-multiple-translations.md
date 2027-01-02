---
title: "apertium-multiple-translations(1)"
name: "apertium-multiple-translations"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-multiple-translations/"
description: "apertium-multiple-translations – multi-translation output program for Apertium"
---

<p><code>apertium-multiple-translations</code> – multi-translation output program for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-multiple-translations</code></td> <td><var>preproc biltrans</var> [<var>input</var> [<var>output</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>apertium-multiple-translations</code> is the program that outputs multiple translations of certain words in a text according to the different possible translations of the words in the bilingual dictionary (in a dictionary that supports it). The place to put this program in the modes.xml file is just after apertium-pretransfer(1).</p> <h2>FILES</h2>
<p>These are the four files that can be used with this command:</p>
<dl> 
<dt><var>preproc</var></dt> 
<dd>Result of preprocess trules file</dd> 
<dt><var>biltrans</var></dt> 
<dd>Bilingual letter transducer file</dd> 
<dt><var>infile</var></dt> 
<dd>Input file (stdin by default).</dd> 
<dt><var>outfile</var></dt> 
<dd>Output file (stdout by default).</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1), apertium-transfer(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005–2008 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
