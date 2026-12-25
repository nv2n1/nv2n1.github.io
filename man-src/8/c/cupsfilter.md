---
title: "cupsfilter(8)"
name: "cupsfilter"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cupsfilter/"
description: "cupsfilter – convert a file to another format using cups filters (deprecated)"
---

<p>cupsfilter – convert a file to another format using cups filters (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>cupsfilter [ --list-filters ] [ -D ] [
    -U user ] [ -c config-file ] [ -d
    printer ] [ -e ] [ -i mime/type ] [ -j
    job-id[,N] ] [ -m mime/type ] [ -n copies
    ] [ -o name=value ] [ -p filename.ppd ] [
    -t title ] [ -u ] filename</code></pre><h2>DESCRIPTION</h2>
<p><b>cupsfilter</b> is a front-end to the CUPS filter subsystem which allows you to convert a file to a specific format, just as if you had printed the file through CUPS. By default, <b>cupsfilter</b> generates a PDF file. The converted file is sent to the standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--list-filters</b></dt> 
<dd>Do not actually run the filters, just print the filters used to stdout.</dd> 
<dt><b>-D</b></dt> 
<dd>Delete the input file after conversion.</dd> 
<dt><b>-U </b><i>user</i></dt> 
<dd>Specifies the username passed to the filters. The default is the name of the current user.</dd> 
<dt><b>-c </b><i>config-file</i></dt> 
<dd>Uses the named cups-files.conf configuration file.</dd> 
<dt><b>-d </b><i>printer</i></dt> 
<dd>Uses information from the named printer.</dd> 
<dt><b>-e</b></dt> 
<dd>Use every filter from the PPD file.</dd> 
<dt><b>-i </b><i>mime/type</i></dt> 
<dd>Specifies the source file type. The default file type is guessed using the filename and contents of the file.</dd> 
<dt><b>-j </b><i>job-id[,N]</i></dt> 
<dd>Converts document N from the specified job. If N is omitted, document 1 is converted.</dd> 
<dt><b>-m </b><i>mime/type</i></dt> 
<dd>Specifies the destination file type. The default file type is application/pdf. Use printer/foo to convert to the printer format defined by the filters in the PPD file.</dd> 
<dt><b>-n </b><i>copies</i></dt> 
<dd>Specifies the number of copies to generate.</dd> 
<dt><b>-o </b><i>name=value</i></dt> 
<dd>Specifies options to pass to the CUPS filters.</dd> 
<dt><b>-p </b><i>filename.ppd</i></dt> 
<dd>Specifies the PPD file to use.</dd> 
<dt><b>-t </b><i>title</i></dt> 
<dd>Specifies the document title.</dd> 
<dt><b>-u</b></dt> 
<dd>Delete the PPD file after conversion.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>cupsfilter</b> returns a non-zero exit status on any error.</p> <h2>ENVIRONMENT</h2>
<p>All of the standard <b><a href="/docs/linux/man/1-cups/">cups</a></b>(1) environment variables affect the operation of <b>cupsfilter</b>.</p> <h2>FILES</h2>
<pre>/etc/cups/cups-files.conf
/etc/cups/*.convs
/etc/cups/*.types
/usr/share/cups/mime/*.convs
/usr/share/cups/mime/*.types</pre> <h2>NOTES</h2>
<p>CUPS printer drivers, filters, and backends are deprecated and will no longer be supported in a future feature release of CUPS. Printers that do not support IPP can be supported using applications such as <b><a href="/docs/linux/man/1-ippeveprinter/">ippeveprinter</a></b>(1).</p>
<p>Unlike when printing, filters run using the <b>cupsfilter</b> command use the current user and security session. This may result in different output or unexpected behavior.</p> <h2>EXAMPLE</h2>
<p>The following command will generate a PDF preview of job 42 for a printer named &quot;myprinter&quot; and save it to a file named &quot;preview.pdf&quot;:</p>
<pre>    cupsfilter -m application/pdf -d myprinter -j 42 &gt;preview.pdf</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cups/">cups</a></b>(1), <b>cupsd.conf</b>(5), <b>filter(7),</b> <b>mime.convs</b>(7), <b>mime.types</b>(7), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
