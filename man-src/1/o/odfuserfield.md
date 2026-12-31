---
title: "odfuserfield(1)"
name: "odfuserfield"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odfuserfield/"
description: "odfuserfield – List or change the user-field declarations in an ODF file"
---

<p>odfuserfield – List or change the user-field declarations in an ODF file</p> <h2>SYNOPSIS</h2>
<pre><code>odfuserfield [-l] [-L] [-x field...] [-X field...] [-s field:value...] [-o path] path</code></pre><h2>DESCRIPTION</h2>
<p><b>Odfuserfield</b> is a program that will list or change the user variable declarations in an OpenDocument file. There are two kinds of variables in OpenDocument. Simple variables can take different values at different positions, throughout a document. User variables have the same value throughout a document. Due to the latter's global nature it is safe to change them with an external application.</p>
<p>Use <b>odfuserfield</b> to fill out form letters before printing or giving to the user.</p>
<p>“Path” is assumed to be an OpenDocument file of text, spreadsheet or presentation type.</p> <h2>OPTIONS</h2>
<p>-l</p>
<p>List (extract) all known user-fields.</p>
<p>-L</p>
<p>List (extract) all known user-fields with type and value.</p>
<p>-x <i>field</i></p>
<p>Extract the contents of this field from the file.</p>
<p>-X <i>field</i></p>
<p>Same as -x, but also preserves/includes the field name and type.</p>
<p>-s <i>field:value</i></p>
<p>Set the value of an existing user field. The field type will be the same.</p>
<p>-o <i>path</i></p>
<p>Filename to write modified ODT file to. If no <b>-o</b> option is provided, the ODT file will be written to stdout.</p> <h2>EXAMPLE</h2> <pre>odfuserfield -L odf-file</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-formail/">formail</a></b>(1), <b><a href="/docs/linux/man/1-id3tag/">id3tag</a></b>(1)</p> <h2>TODO</h2>
<p>Implement formulas. See OpenDocument v1.0 specification section 6.3.5. This requires a different syntax for -s arguments.</p> <h2>AUTHORS</h2>
<p><b>Søren Roug</b></p>
<p>Original author</p>
<p><b>Michael Howitz</b> <br/> gocept gmbh &amp; co. kg</p>
<p>Refactoring</p>
