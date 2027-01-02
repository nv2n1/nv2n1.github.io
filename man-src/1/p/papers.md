---
title: "papers(1)"
name: "papers"
section: "1"
letter: "p"
url: "/docs/linux/man/1-papers/"
description: "papers – GNOME document viewer"
---

<p><b>papers</b> - GNOME document viewer</p>
<p>The Papers Document Viewer application for the GNOME desktop environment</p>
 <h2>SYNTAX</h2>
<p><b>papers</b> [--help] [--page-label=PAGE | --page-index=NUMBER | --named-dest=DEST] [--fullscreen] [--presentation] [filename(s)...]</p> <h2>DESCRIPTION</h2>
<p>Papers is a document viewer capable of displaying multiple and single page document formats like PDF and DjVu. For more general information about Papers please visit our website at https://apps.gnome.org/Papers/</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Prints the command line options.</dd> 
<dt><b>-p, --page-label=PAGE</b></dt> 
<dd>Open the document on the page with the specified page label (or page number).</dd> 
<dt><b>-i, --page-index=NUMBER</b></dt> 
<dd>Open the document on the page with the specified page index (this is the exact page number, not a page label).</dd> 
<dt><b>-n, --named-dest=DEST</b></dt> 
<dd>Open the document on the specified named destination.</dd> 
<dt><b>-f, --fullscreen</b></dt> 
<dd>Run papers in fullscreen mode.</dd> 
<dt><b>-s, --presentation</b></dt> 
<dd>Run papers in presentation mode.</dd> 
<dt><b>filename(s)...</b></dt> 
<dd>Specifies the file to open when Papers starts. If this is not specified, Papers will open a blank window. Multiple files can be loaded if they are separated by spaces. Papers also supports handling of remote files. For example, you can pass the location on the web or load a file from a FTP server, like &quot;ftp://adobe.com/sample.pdf&quot;.  </dd>
</dl> <h2>BUGS</h2>
<p>If you find a bug, please report it at https://gitlab.gnome.org/GNOME/papers/issues.</p>
