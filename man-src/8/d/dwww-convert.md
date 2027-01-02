---
title: "dwww-convert(8)"
name: "dwww-convert"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dwww-convert/"
description: "dwww-convert – convert files to HTML for dwww"
---

<p>dwww-convert – convert files to HTML for dwww</p> <h2>SYNOPSIS</h2>
<pre><code>dwww-convert [--no-path-info] type location</code></pre><h2>DESCRIPTION</h2>
<p><b>dwww-convert</b> is part of the dwww package, which provides access to on-line documentation on a Debian system via WWW. <b>dwww-convert</b> converts documentation to HTML so that it can be viewed with a WWW browser. <b>dwww-convert</b> is usually run by the WWW server, but can also be run by hand.</p>
<p>The <i>type</i> argument gives the type of the file, one of:</p>
<dl> 
<dt>file</dt> 
<dd>An arbitrary file; the type is guessed using simple heuristics based on the filename.</dd> 
<dt>dir</dt> 
<dd>A directory. If the directory contains the file <i>index.html</i> or <i>index.htm</i> that file will be returned. Otherwise, A listing of the files in the directory is generated.</dd> 
<dt>html</dt> 
<dd>An HTML file. The file is returned as is.</dd> 
<dt>man</dt> 
<dd>A manual page. The location is the pathname of the nroff source file.</dd> 
<dt>runman</dt> 
<dd>A manual page. The location is the name of the manual page and its section, separated by a slash. For example, the location would be <b>intro/1</b> to refer to the <b><a href="/docs/linux/man/1-intro/">intro</a></b>(1) manual page.</dd> 
<dt>info</dt> 
<dd>An Info file.</dd> 
<dt>text</dt> 
<dd>A plain text file (using the ISO-8859-1 character set).</dd>
</dl>
<p>An unknown file type is treated as <b>text</b>.</p>
<p>The <i>location</i> argument gives the filename of the file. The name must be complete, i.e., it must start at the root directory (/). The name must not contain any symbolic links (cf. <b><a href="/docs/linux/man/1-realpath/">realpath</a></b>(1)). The file must be located in or below a directory that has been allowed by the system administrator; see <b>dwww</b>(7) for more info.</p>
<p>The file may be compressed with <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) or <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1). It is uncompressed automatically and invisibly. Compression is indicated by a filename that ends in `.gz' or `.bz2'.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-path-info</b></dt> 
<dd>Internal option used by the dwww's CGI script to let <b>dwww-convert</b> know, that the arguments following the option do not come from the PATH_INFO variable, but from the QUERY_STRING.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/dwww/dwww.conf</i></dt> 
<dd>Configuration file for dwww. See <b>dwww</b>(7) for more information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dwww</b>(7), <b>dwww-txt2html</b>(8), <b>dwww-build</b>(8), <b>dwww-cache</b>(8).</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius. Modified by Robert Luberda. <br/> See <b>dwww</b>(7) for copyrights and stuff.</p>
