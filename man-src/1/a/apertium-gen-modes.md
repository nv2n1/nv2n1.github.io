---
title: "apertium-gen-modes(1)"
name: "apertium-gen-modes"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-gen-modes/"
description: "apertium-gen-modes – intermediate mode file generator for Apertium"
---

<p><code>apertium-gen-modes</code> – intermediate mode file generator for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-gen-modes</code></td> <td><var>modes_file</var> [<var>package_name</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This is an intermediate tool from Apertium level 2 engine. You should never have to use it independently.</p>
<p>It creates a series of .mode files from a <var>modes_file</var>; these files are then put into the current directory if they are marked as <i>install</i>, and for modes that are not to be installed, for example debugging modes, these are put into a <i>modes</i> directory inside the linguistic data.</p> <h2>OPTIONS</h2>
<p>If a package name is specified, it creates the modes with the apertium install prefix plus the package name. If you wish to install the modes, you should specify the package name. If you don't want to install the modes, leave it off.</p> <h2>FILES</h2>
<dl> 
<dt><var>modes_file</var></dt> 
<dd>A XML file that tells <code>apertium-gen-modes</code> which scripts must be created in the directory <i>modes</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium-interchunk(1), apertium-postchunk(1), apertium-validate-interchunk(1), apertium-validate-modes(1), apertium-validate-postchunk(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
