---
title: "cha-mime.types(5)"
name: "cha-mime-types"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cha-mime-types/"
description: "cha-mime.types"
---

<h2>mime.types</h2>
<p>Chawan uses the mime.types file to map file extensions to MIME types (also known as Content-Type).</p>
<p>MIME types in turn are used by mailcap to decide how to present a certain file to the user (display as text, use external viewer, save, etc.) See <b>cha-mailcap</b>(5) for details of how that works.</p> <h3>Search path</h3>
<p>Chawan parses all mime.types files defined in external.mime-types. When no mime.types file is found, the built-in MIME type associations are used.</p>
<p>The default search path for mime.types files is:</p>
<dl> 
 
<dd> <pre>$HOME/.mime.types:/etc/mime.types:/usr/local/etc/mime.types
    </pre> </dd>
</dl> <h3>Format</h3>
<p>The mime.types file is a list of whitespace-separated columns. The first column represents the mime type, all following columns are file extensions.</p>
<p>Lines starting with a hash character (#) are recognized as comments, and are ignored.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># comment
application/x-example	exmpl	ex
    </pre> </dd>
</dl>
<p>This mime.types file would register the file extensions “exmpl” and “ex” to be recognized as the mime type application/x-example.</p> <h3>Note</h3>
<p>Chawan only uses mime.types files for finding mailcap entries; buffers use an internal mime.types file for content type detection instead.</p>
<p>The default mime.types file only includes file formats that buffers can handle, which is rather limited (at the time of writing, 7 file formats). Therefore it is highly recommended to configure at least one external mime.types file if you use mailcap.</p> <h3>See also</h3>
<p><b>cha</b>(1) <b>cha-mailcap</b>(5)</p>
