---
title: "fetch-ebook-metadata(1)"
name: "fetch-ebook-metadata"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fetch-ebook-metadata/"
description: "fetch-ebook-metadata – fetch-ebook-metadata"
---

<p>fetch-ebook-metadata – fetch-ebook-metadata</p> 
<pre>fetch-ebook-metadata [options]
</pre>
<p>Fetch book metadata from online sources. You must specify at least one of title, authors or ISBN.</p>
<p>Whenever you pass arguments to <b>fetch-ebook-metadata</b> that have spaces in them, enclose the arguments in quotation marks. For example: &quot;/some path/with spaces&quot;</p> <h2>[OPTIONS]</h2> <dl> 
<dt><b>--allowed-plugin, -p</b></dt> 
<dd>Specify the name of a metadata download plugin to use. By default, all metadata plugins will be used. Can be specified multiple times for multiple plugins. All plugin names: Google, Google Images, Amazon.com, Edelweiss, Open Library</dd>
</dl><dl> 
<dt><b>--authors, -a</b></dt> 
<dd>Book author(s)</dd>
</dl><dl> 
<dt><b>--cover, -c</b></dt> 
<dd>Specify a filename. The cover, if available, will be saved to it. Without this option, no cover will be downloaded.</dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--identifier, -I</b></dt> 
<dd>Identifiers such as ASIN/Goodreads id etc. Can be specified multiple times for multiple identifiers. For example: <b>--identifier</b> asin:B0082BAJA0</dd>
</dl><dl> 
<dt><b>--isbn, -i</b></dt> 
<dd>Book ISBN</dd>
</dl><dl> 
<dt><b>--opf, -o</b></dt> 
<dd>Output the metadata in OPF format instead of human readable text.</dd>
</dl><dl> 
<dt><b>--timeout, -d</b></dt> 
<dd>Timeout in seconds. Default is 30</dd>
</dl><dl> 
<dt><b>--title, -t</b></dt> 
<dd>Book title</dd>
</dl><dl> 
<dt><b>--verbose, -v</b></dt> 
<dd>Print the log to the console (stderr)</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show program<b>'</b>s version number and exit</dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>Kovid Goyal</p>
