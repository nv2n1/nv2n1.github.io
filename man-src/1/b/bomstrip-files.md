---
title: "bomstrip-files(1)"
name: "bomstrip-files"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bomstrip-files/"
description: "bomstrip, bomstrip-files – strip the BOM sequence from UTF-8 files"
---

<p><code>bomstrip</code>, <code>bomstrip-files</code> – strip the BOM sequence from UTF-8 files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bomstrip</code></td> <td></td> </tr>
</table><table> <tr> <td><code>bomstrip-files</code></td> <td><var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>bomstrip</code> utility reads UTF-8 data from its standard input and copies it to its standard output, stripping the BOM (byte-order mark) from the beginning of the text if it is present. There are no command-line options and no parameters.</p>
<p>The <code>bomstrip-files</code> utility removes the UTF-8 BOM from the specified files, saving each file's original contents with a .bom extension. It uses the <code>bomstrip</code> utility, trying to execute it as “<code>bomstrip</code>”; if the <code>bomstrip</code> utility is installed under another name, or if a more complex command is desired, it may be supplied in the <code>BOMSTRIP</code> environment variable.</p> <h2>EXAMPLES</h2>
<p>Strip the BOM, if present, from a text file:</p>

<p><code>bomstrip &lt; bom.txt &gt; nobom.txt</code></p>
<p>Strip the BOM, if present, from all text files, backing them up with a .bom extension:</p>

<p><code>bomstrip-files *.txt</code></p>
<p>Use the OCAML implementation of <code>bomstrip</code>:</p>

<p><code>env BOMSTRIP='ocaml bomstrip.ocaml' bomstrip-files *.txt</code></p> <h2>SEE ALSO</h2>
<p>The <code>bomstrip</code> home page: <code>https://www.ueber.net/who/mjl/projects/bomstrip/</code></p> <h2>HISTORY</h2>
<p>The <code>bomstrip</code> utility (in many languages) was written by Mechiel Lukkien, with implementations in various languages sent to him by others, including Andreas Gohr, Andrew Gerrand, Berteun Damman, Matthijs Bomhoff, Peter Pentchev, and Ruben Smelik. The <code>bomstrip-files</code> utility and this manual page were written by Peter Pentchev in the hope that they reflect the behavior of all the <code>bomstrip</code> implementations in all languages.</p> <h2>AUTHORS</h2>
<p>Mechiel Lukkien ⟨mechiel@ueber.net⟩ <br/> Peter Pentchev ⟨roam@ringlet.net⟩</p>
