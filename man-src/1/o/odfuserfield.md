---
title: "odfuserfield(1)"
name: "odfuserfield"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odfuserfield/"
description: "odfuserfield – List or change the user-field declarations in an ODF file"
---

<p>odfuserfield &#8211; List or change the user-field declarations in an ODF file</p>
<h2>Synopsis</h2>
<dl>
<dt> <code>odfuserfield</code> [-l] [-L] [-x&nbsp;<i>field</i>&#8230;] [-X&nbsp;<i>field</i>&#8230;] [-s&nbsp;<i>field:value</i>&#8230;] [-o&nbsp;<i>path</i>] <i>path</i></dt></dl>
<h2>Description</h2>
<p> <code>Odfuserfield</code></p>
<dd>is a program that will list or change the user variable declarations in an OpenDocument file. There are two kinds of variables in OpenDocument. Simple variables can take different values at different positions, throughout a document. User variables have the same value throughout a document. Due to the latter&#8217;s global nature it is safe to change them with an external application. </dd>
<p> Use <code>odfuserfield</code> to fill out form letters before printing or giving to the user. </p>
<p> &#8220;Path&#8221; is assumed to be an OpenDocument file of text, spreadsheet or presentation type.</p>
<h2>Options</h2>
<p> -l</p>
<dl>
<dd> List (extract) all known user-fields.</dd></dl>
<p> -L</p>
<dl>
<dd> List (extract) all known user-fields with type and value.</dd></dl>
<p> -x <i>field</i></p>
<dl>
<dd> Extract the contents of this field from the file.</dd></dl>
<p> -X <i>field</i></p>
<dl>
<dd> Same as -x, but also preserves/includes the field name and type.</dd></dl>
<p> -s <i>field:value</i></p>
<dl>
<dd> Set the value of an existing user field. The field type will be the same.</dd></dl>
<p> -o <i>path</i></p>
<dl>
<dd> Filename to write modified ODT file to. If no <code>-o</code> option is provided, the ODT file will be written to stdout.</dd></dl>
<h2>Example</h2>
<dl>

<pre>
odfuserfield -L odf-file
</pre>
<p> </dl>
<p> </p>
<h2>See Also</h2>
<p> <code><a href="/docs/linux/man/1-formail/">formail</a></code>(1), <code><a href="/docs/linux/man/1-id3tag/">id3tag</a></code>(1)</p>
<h2>Todo</h2>
<p> Implement formulas. See OpenDocument v1.0 specification section 6.3.5. This requires a different syntax for -s arguments.</p>
<h2>Authors</h2>
<p> <code>S&oslash;ren Roug</code></p>
<dl>
<dd> Original author</dd></dl>
<p> <code>Michael Howitz</code><br/>
 gocept gmbh &amp; co. kg</p>
<dl>
<dd> Refactoring</dd></dl>
