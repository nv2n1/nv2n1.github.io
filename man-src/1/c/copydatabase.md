---

title: "copydatabase(1)"
name: "copydatabase"
section: "1"
letter: "c"
url: "/docs/linux/man/1-copydatabase/"
description: "copydatabase – Perform a document-by-document copy of one or more Xapian databases"
---

<p>copydatabase – Perform a document-by-document copy of one or more Xapian databases</p> <h2>SYNOPSIS</h2>
<pre><code>copydatabase SOURCE_DATABASE... DESTINATION_DATABASE</code></pre><h2>DESCRIPTION</h2>
<p>copydatabase - Perform a document-by-document copy of one or more Xapian databases</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-renumber</b></dt> 
<dd>Preserve the numbering of document ids (useful if you have external references to them, or have set them to match unique ids from an external source). If multiple source databases are specified and the same docid occurs in more one, the last occurrence will be the one which ends up in the destination database.</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
