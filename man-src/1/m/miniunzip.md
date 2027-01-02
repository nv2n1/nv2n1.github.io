---
title: "miniunzip(1)"
name: "miniunzip"
section: "1"
letter: "m"
url: "/docs/linux/man/1-miniunzip/"
description: "miniunzip – uncompress and examine ZIP archives"
---

<p>miniunzip – uncompress and examine ZIP archives</p> <h2>SYNOPSIS</h2>
<pre><code>miniunzip [-exvlo] zipfile [ files_to_extract ] [-d tempdir]</code></pre><h2>DESCRIPTION</h2>
<p><b>minizip</b> is a simple tool which allows the extraction of compressed file archives in the ZIP format used by the MS-DOS utility PKZIP. It was written as a demonstration of the <i><a href="/docs/linux/man/3-zlib/">zlib</a></i>(3) library and therefore lack many of the features of the <i><a href="/docs/linux/man/1-unzip/">unzip</a></i>(1) program.</p> <h2>OPTIONS</h2>
<p>A number of options are supported. With the exception of <b>-d </b><i>tempdir</i> these must be supplied before any other arguments and are:</p>
<dl> 
<dt><b>-l , --v</b></dt> 
<dd>List the files in the archive without extracting them.</dd> 
<dt><b>-o</b></dt> 
<dd>Overwrite files without prompting for confirmation.</dd> 
<dt><b>-x</b></dt> 
<dd>Extract files (default).</dd>
</dl>
<p>The <i>zipfile</i> argument is the name of the archive to process. The next argument can be used to specify a single file to extract from the archive.</p>
<p>Lastly, the following option can be specified at the end of the command-line:</p>
<dl> 
<dt><b>-d </b><i>tempdir</i></dt> 
<dd>Extract the archive in the directory <i>tempdir</i> rather than the current directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>minizip</b>(1), <b><a href="/docs/linux/man/3-zlib/">zlib</a></b>(3), <b><a href="/docs/linux/man/1-unzip/">unzip</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This program was written by Gilles Vollant. This manual page was written by Mark Brown &lt;broonie@sirena.org.uk&gt;. The -d tempdir option was added by Dirk Eddelbuettel &lt;edd@debian.org&gt;.</p>
