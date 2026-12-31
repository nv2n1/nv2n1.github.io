---
title: "odfmeta(1)"
name: "odfmeta"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odfmeta/"
description: "odfmeta – List or change the metadata of an ODF file"
---

<p>odfmeta – List or change the metadata of an ODF file</p> <h2>SYNOPSIS</h2>
<pre><code>odfmeta [-l] [-v] [-V] [-c] [-d] [-x metafield...] [-X metafield...] [-a metafield...] [-A metafield...] [-I metafield...] [-o path] path</code></pre><h2>DESCRIPTION</h2>
<p><b>odfmeta</b> is a program that will list or change the metadata in an OpenDocument file. This is useful for version control systems. You can change title, keywords, description etc.</p>
<p>“Path” is assumed to be an OpenDocument file of text, spreadsheet or presentation type.</p> <h2>OPTIONS</h2>
<p>-l</p>
<p>List (extract) all known metadata fields.</p>
<p>-v or -V</p>
<p>Print the version number of the ODF document <i>format</i>. If you use -V it will print &quot;version:&quot; before the number for compatibility with -X. The version number can't be modified.</p>
<p>-c</p>
<p>Make field values continuous by normalizing white space. Might be convenient when postprocessing with standard (line oriented) text utilities.</p>
<p>-d</p>
<p>Update the modification date to the current date and time.</p>
<p>-x <i>metafield</i></p>
<p>Extract the contents of this metafield from the file. Known field names are creation-date, creator, date, description, editing-cycles, editing-duration, generator, initial-creator, keyword, language, print-date, printed-by, subject, title, user-defined. All other names are assumed to be user defined.</p>
<p>-X <i>metafield</i></p>
<p>Same as -x, but also preserves/includes the field name.</p>
<p>-a <i>metafield</i></p>
<p>Append a custom metafield to the metadata; but only if a similar field does not exist yet.</p>
<p>-A <i>metafield</i></p>
<p>Append a custom metafield to the metadata in any case.</p>
<p>-I <i>metafield</i></p>
<p>Append a custom metafield to the metadata and remove any existing similar field.</p>
<p>-o <i>path</i></p>
<p>Filename to write modified ODT file to. If no <b>-o</b> option is provided, the ODT file will be written to stdout.</p> <h2>EXAMPLES</h2> <pre>odfmeta -l odf-file.odt
odfmeta -I &quot;title:The Little Engine That Could&quot; -A subject:I-think-I-can -o newfile.odt source.odt</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-formail/">formail</a></b>(1), <b><a href="/docs/linux/man/1-id3tag/">id3tag</a></b>(1)</p> <h2>BUGS</h2>
<p>All known versions of OpenOffice.org keep only four &lt;meta:user-defined&gt; elements. If you add more than those, you'll loose them next time you save with OpenOffice.org. KOffice keeps only one &lt;meta:keyword&gt; element.</p> <h2>AUTHOR</h2>
<p><b>Søren Roug</b></p>
<p>Original author</p>
