---
title: "kyua-about(1)"
name: "kyua-about"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kyua-about/"
description: "kyua about – Shows detailed authors, license, and version information"
---

<p><code>kyua about</code> – Shows detailed authors, license, and version information</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kyua about</code></td> <td>[<var>authors</var> | <var>license</var> | <var>version</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The ‘about’ command provides generic information about the kyua(1) tool. In the default synopsis form (no arguments), the information printed includes:</p>
<ol> <li>The name of the package, which is ‘kyua’.</li> <li>The version number, which is ‘0.14’.</li> <li>License information.</li> <li>Authors information.</li> <li>A link to the project web site.</li>
</ol>
<p>You can customize the information printed by this command by specifying the desired topic as the single argument to the command. This can be one of:</p>
<dl> 
<dt><var>authors</var></dt> 
<dd>Displays the list of authors and contributors only.</dd> 
<dt><var>license</var></dt> 
<dd>Displays the license information and the list of copyrights.</dd> 
<dt><var>version</var></dt> 
<dd>Displays the package name and the version number in a format that is compatible with the output of GNU tools that support a <code>--version</code> flag. Use this whenever you have to query the version number of the package.</dd>
</dl> <h2>FILES</h2>
<p>The following files are read by the <code>kyua about</code> command:</p>
<dl> 
<dt>/usr/share/doc/kyua/AUTHORS</dt> 
<dd>List of authors (aka copyright holders).</dd> 
<dt>/usr/share/doc/kyua/CONTRIBUTORS</dt> 
<dd>List of contributors (aka individuals that have contributed to the project).</dd> 
<dt>/usr/share/doc/kyua/LICENSE</dt> 
<dd>License information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>kyua about</code> command always returns 0.</p>
<p>Additional exit codes may be returned as described in kyua(1).</p> <h2>SEE ALSO</h2>
<p>kyua(1)</p>
