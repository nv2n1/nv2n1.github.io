---
title: "ebfont(1)"
name: "ebfont"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ebfont/"
description: "ebfont – get font data of local defined characters in CD-ROM books"
---

<p>ebfont – get font data of local defined characters in CD-ROM books</p> <h2>SYNOPSIS</h2>
<pre><code>ebfont [option...] [book-directory]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <b>--debug</b> <b>--verbose</b></dt> 
<dd>degug mode</dd> 
<dt><b>-f</b> HEIGHT[,HEIGHT...] <b>--font-height</b> HEIGHT[,HEIGHT...]</dt> 
<dd>generate fonts with HEIGHT; 16, 24, 30 or 48 (default: 16)</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>display this help, then exit</dd> 
<dt><b>-i</b> FORMAT[,FORMAT...] <b>--image-format</b> FORMAT[,FORMAT...]</dt> 
<dd>generate fonts as FORMAT; xbm, xpm, gif, bmp or png (default: xbm)</dd> 
<dt><b>-o</b> DIRECTORY <b>--output-directory</b> DIRECTORY</dt> 
<dd>output fonts under DIRECTORY (default: .)</dd> 
<dt><b>-S</b> SUBBOOK[,SUBBOOK...] <b>--subbook</b> SUBBOOK[,SUBBOOK...]</dt> 
<dd>target subbook (default: all subbooks)</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>display number, then exit</dd>
</dl> <h3>Argument:</h3>
<dl> 
<dt>book-directory</dt> 
<dd>top directory of a CD-ROM book (default: .)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to m-kasahr@sra.co.jp.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997-2006 Motoyuki Kasahara</p>
