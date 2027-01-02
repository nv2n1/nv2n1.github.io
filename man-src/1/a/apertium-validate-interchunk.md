---
title: "apertium-validate-interchunk(1)"
name: "apertium-validate-interchunk"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-validate-interchunk/"
description: "apertium-validate-interchunk – intermediate structural interchunk rule validator for Apertium"
---

<p><code>apertium-validate-interchunk</code> – intermediate structural interchunk rule validator for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-validate-interchunk</code></td> <td><var>input_file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This is an intermediate tool from Apertium level 2 engine. You should never have to use it independently.</p>
<p>It is a script that validates a set of structural interchunk rules against the apertium structural interchunk rules DTD using the <a href="/docs/linux/man/1-xmllint/">xmllint</a>(1) utility.</p> <h2>OPTIONS</h2>
<p>It has no options.</p> <h2>FILES</h2>
<dl> 
<dt><var>input_file</var></dt> 
<dd>A interchunk.xml file</dd> 
<dt>modes.dtd</dt> 
<dd>The DTD used to validate the input file.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2005–2007 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
