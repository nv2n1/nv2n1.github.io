---
title: "zlib(3)"
name: "zlib"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zlib/"
description: "zlib - compression/decompression library"
---

zlib - compression/decompression library

<h2>Synopsis</h2>

[see <i>zlib.h</i> for full description]

<h2>Description</h2>

The <i>zlib</i> library is a general purpose data compression library. The code is thread safe, assuming that the standard library functions used are thread safe, such as memory allocation routines. It provides in-memory compression and decompression functions, including integrity checks of the uncompressed data. This version of the library supports only one compression method (deflation) but other algorithms may be added later with the same stream interface. 

 Compression can be done in a single step if the buffers are large enough or can be done by repeated calls of the compression function. In the latter case, the application must provide more input and/or consume the output (providing more output space) before each call. 

 The library also supports reading and writing files in <i><a HREF="/docs/linux/man/1-gzip/">gzip</a></i>(1) (.gz) format with an interface similar to that of stdio. 

 The library does not install any signal handler. The decoder checks the consistency of the compressed data, so the library should never crash even in the case of corrupted input. 

 All functions of the compression library are documented in the file <i>zlib.h</i>. The distribution source includes examples of use of the library in the files <i>test/example.c</i> and <i>test/minigzip.c,</i> as well as other examples in the <i>examples/</i> directory. 

 Changes to this version are documented in the file <i>ChangeLog</i> that accompanies the source. 

 <i>zlib</i> is built in to many languages and operating systems, including but not limited to Java, Python, .NET, PHP, Perl, Ruby, Swift, and Go. 

 An experimental package to read and write files in the .zip format, written on top of <i>zlib</i> by Gilles Vollant (info [at] winimage.com), is available at:
<dl><dd><a rel="nofollow" HREF="http://www.winimage.com/zLibDll/minizip.html">http://www.winimage.com/zLibDll/minizip.html</a> and also in the <i>contrib/minizip</i> directory of the main <i>zlib</i> source distribution.</dd></dl>

<h2>See Also</h2>

The <i>zlib</i> web site can be found at:
<dl><dd><a rel="nofollow" HREF="http://zlib.net/">http://zlib.net/</a></dd></dl>
 

 The data format used by the <i>zlib</i> library is described by RFC (Request for Comments) 1950 to 1952 in the files:
<dl><dd><a rel="nofollow" HREF="http://tools.ietf.org/html/rfc1950">http://tools.ietf.org/html/rfc1950</a> (for the zlib header and trailer format) 
 <a rel="nofollow" HREF="http://tools.ietf.org/html/rfc1951">http://tools.ietf.org/html/rfc1951</a> (for the deflate compressed data format) 
 <a rel="nofollow" HREF="http://tools.ietf.org/html/rfc1952">http://tools.ietf.org/html/rfc1952</a> (for the gzip header and trailer format)</dd></dl>
 

 Mark Nelson wrote an article about <i>zlib</i> for the Jan. 1997 issue of Dr. Dobb's Journal; a copy of the article is available at:
<dl><dd><a rel="nofollow" HREF="http://marknelson.us/1997/01/01/zlib-engine/">http://marknelson.us/1997/01/01/zlib-engine/</a></dd></dl>

<h2>Reporting Problems</h2>

Before reporting a problem, please check the <i>zlib</i> web site to verify that you have the latest version of <i>zlib</i>; otherwise, obtain the latest version and see if the problem still exists. Please read the <i>zlib</i> FAQ at:
<dl><dd><a rel="nofollow" HREF="http://zlib.net/zlib_faq.html">http://zlib.net/zlib_faq.html</a></dd></dl>
 

 before asking for help. Send questions and/or comments to zlib [at] gzip.org, or (for the Windows DLL version) to Gilles Vollant (info [at] winimage.com).

<h2>Authors And License</h2>

Version 1.2.11 

 Copyright (C) 1995-2017 Jean-loup Gailly and Mark Adler 

 This software is provided 'as-is', without any express or implied warranty. In no event will the authors be held liable for any damages arising from the use of this software. 

 Permission is granted to anyone to use this software for any purpose, including commercial applications, and to alter it and redistribute it freely, subject to the following restrictions: 

<dl><dt>step].
</dt><dd>The origin of this software must not be misrepresented; you must not claim that you wrote the original software. If you use this software in a product, an acknowledgment in the product documentation would be appreciated but is not required.
</dd><dt>step].
</dt><dd>Altered source versions must be plainly marked as such, and must not be misrepresented as being the original software.
</dd><dt>step].
</dt><dd>This notice may not be removed or altered from any source distribution.</dd></dl>
 

 Jean-loup Gailly Mark Adler 
 jloup [at] gzip.org madler [at] alumni.caltech.edu 

 The deflate format used by <i>zlib</i> was defined by Phil Katz. The deflate and <i>zlib</i> specifications were written by L. Peter Deutsch. Thanks to all the people who reported problems and suggested various improvements in <i>zlib</i>; who are too numerous to cite here. 

 UNIX manual page by R. P. C. Rodgers, U.S. National Library of Medicine (rodgers [at] nlm.nih.gov).
