---
title: "tobin(1)"
name: "tobin"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tobin/"
description: "tobin – convert a series of files into a series of macbinary files"
---

<p>tobin – convert a series of files into a series of macbinary files</p> <h2>SYNOPSIS</h2>
<pre><code>tobin [-resfilename] [-type4-character-string] [-creator4-character-string] file...</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>tobin</b> reads a series of files and wraps them up in a macbinary wrapper. On the mac it read the resource fork and file create/type flags from the filesystem (as one would expect). On non-mac systems (where these concepts do not exist) you may specify these on the command line with options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-res filename</b></dt> 
<dd>Specify the name of a file from which a &quot;resource fork&quot; should be read. This argument should precede the data file with which it is associated (if you want a file with no data fork, you may omit the data file).</dd> 
<dt><b>-type 4-character-string</b></dt> 
<dd>Specify the a mac 4 character type string used to tell the finder what kind of file it is. This argument should precede the data or resource file with which it is associated.</dd> 
<dt><b>-creator 4-character-string</b></dt> 
<dd>Specify the a mac 4 character type string used to tell the finder what application is associated with this file. This argument should precede the data or resource file with which it is associated.</dd>
</dl> <h2>AUTHOR</h2>
<p>George Williams (gww@silcom.com).</p>
