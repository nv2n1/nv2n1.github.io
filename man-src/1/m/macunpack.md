---
title: "macunpack(1)"
name: "macunpack"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macunpack/"
description: "macunpack – Macintosh file de-archiver"
---

<p>macunpack – Macintosh file de-archiver</p> <h2>SYNOPSIS</h2>
<pre><code>macunpack [ - options ] [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><i>macunpack</i> takes the Macintosh MacBinary archive specified in <i>file</i> (or standard input if none is specified) and extracts the files it contains subject to the <i>options</i> specified. The program will also accept the data fork of the archive for some kinds of archive as standard input.</p> <h2>OPTIONS</h2>
<p>In the absence of any options, <i>macunpack</i> takes the specified archive and silently extracts the file(s) it contains into MacBinary format, giving the output files &quot;.bin&quot; extensions and placing them in the current working directory. Subdirectories are created for embedded folders.</p>
<dl> 
<dt><b>-3</b></dt> 
<dd>Write files in fork format (.info, .data and .rsrc files.)</dd> 
<dt><b>-f</b></dt> 
<dd>As -3, but empty data and rsrc files are not created.</dd> 
<dt><b>-r</b></dt> 
<dd>Write resource forks only (.rsrc files.)</dd> 
<dt><b>-d</b></dt> 
<dd>Write data forks only (.data files.)</dd> 
<dt><b>-u</b></dt> 
<dd>As -d, but the codes for CR and LF are interchanged, the filename extension is .text.</dd> 
<dt><b>-U</b></dt> 
<dd>As -u, but there is no filename extension.</dd> 
<dt><b>-a</b></dt> 
<dd>Write files in AppleShare format. This option is only valid if the program is compiled with support for some form of AppleShare. The current directory must be a valid AppleShare folder.</dd> 
<dt><b>-s</b></dt> 
<dd>Write extracted files to standard output in MacBinary format.</dd> 
<dt><b>-l</b></dt> 
<dd>List every file extracted (and every directory/folder created etc.)</dd> 
<dt><b>-v</b></dt> 
<dd>Like -l, but more verbose (implies -l.)</dd> 
<dt><b>-i</b></dt> 
<dd>Do not extract, give information only (implies -l.)</dd> 
<dt><b>-q</b></dt> 
<dd>Ask the user for every file/folder whether it should be extracted (implies -l.)</dd> 
<dt><b>-V</b></dt> 
<dd>Gives the patchlevel of the program, and other information. Other options are ignored and the program quits immediately.</dd> 
<dt><b>-H</b></dt> 
<dd>Give short information about the options. Other options are ignored and the program quits immediately.</dd>
</dl> <h2>BUGS</h2>
<p>As this is a beta release, there may still be some problems. Archives that are password protected and multi-file archives are not dealt with.</p> <h2>SEE ALSO</h2>
<p>macutil(1)</p> <h2>AUTHOR</h2>
<p>Dik T. Winter, CWI, Amsterdam, The Netherlands (dik@cwi.nl)</p>
<p>Parts of the code are based on codes from: Steve Davies, Rahul Dhesi, Casper H.S. Dik, Jim McKie, Mark G. Mendel, Haruhiko Okumura, Joe Orost, Samuel H. Smith, Yooichi Tagawa, Spencer W. Thomas, Ken Turkowski, Allan G. Weber, James A. Woods and Haruyasu Yoshizaki.</p>
