---
title: "dbfcstocs(1)"
name: "dbfcstocs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbfcstocs/"
description: "dbfcstocs – charset conversion of dbf files"
---

<p>dbfcstocs -- charset conversion of dbf files</p> <h2>FORMAT</h2>
<pre>        dbfcstocs [options] src_encoding dst_encoding [file.dbf outfile.dbf...]
</pre> <h2>SYNOPSIS</h2>
<pre><code>        dbfcstocs il2 1250 table.dbf table1.dbf</code></pre><p>Please see the</p><pre><code>        dbfcstocs --help</code></pre><p>for short usage info.</p><h2>DESCRIPTION</h2>
<p>This script is a wrapper around the cstocs utility, please see its man page first. This program converts charsets in dbf database files. You can also use the --field-names-charset option which will specify to which charset to convert the field names. So you can convert file in Windows-1250 to IOS-8859-2, but have its field names converted to US-ASCII:</p>

<pre>        dbfcstocs --field-names-charset-ascii 1250 il2 table.dbf table1.dbf
</pre>
<p>After the encoding specifications, pass couples of input dbf file, output destination file names.</p> <h2>SEE ALSO</h2>
<p><b>cstocs</b>(1).</p> <h2>AUTHOR</h2>
<p>Jan Pazdziora</p>
