---
title: "ebzipinfo(1)"
name: "ebzipinfo"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ebzipinfo/"
description: "ebzip – compress a CD-ROM book"
---

<p>ebzip – compress a CD-ROM book</p> <h2>SYNOPSIS</h2>
<pre><code>ebzip [option...] [book-directory]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <b>--force-overwrite</b></dt> 
<dd>set overwrite mode to `force' (same as `--overwrite force')</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>display this help, then exit</dd> 
<dt><b>-i</b> <b>--information</b></dt> 
<dd>list information of compressed files</dd> 
<dt><b>-k</b> <b>--keep</b></dt> 
<dd>don't delete original files</dd> 
<dt><b>-l</b> INTEGER <b>--level</b> INTEGER</dt> 
<dd>compression level; 0..5 (default: 0)</dd> 
<dt><b>-n</b> <b>--no-overwrite</b></dt> 
<dd>set overwrite mode to `no' (same as `--overwrite no')</dd> 
<dt><b>-o</b> DIRECTORY <b>--output-directory</b> DIRECTORY</dt> 
<dd>ouput files under DIRECTORY (default: .)</dd> 
<dt><b>-q</b> <b>--quiet</b> <b>--silence</b></dt> 
<dd>suppress all warnings</dd> 
<dt><b>-s</b> TYPE[,TYPE] <b>--skip-content</b> TYPE[,TYPE...]</dt> 
<dd>skip content; font, graphic, sound or movie (default: none is skipped)</dd> 
<dt><b>-S</b> SUBBOOK[,SUBBOOK...] <b>--subbook</b> SUBBOOK[,SUBBOOK...]</dt> 
<dd>target subbook (default: all subbooks)</dd> 
<dt><b>-t</b> <b>--test</b></dt> 
<dd>only check for input files</dd> 
<dt><b>-u</b> <b>--uncompress</b></dt> 
<dd>uncompress files</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>display number, then exit</dd> 
<dt><b>-w</b> MODE <b>--overwrite</b> MODE</dt> 
<dd>set overwrite mode of output files; confirm, force or no (default: confirm)</dd> 
<dt><b>-z</b> <b>--compress</b></dt> 
<dd>compress files</dd>
</dl> <h3>Argument:</h3>
<dl> 
<dt>book-directory</dt> 
<dd>top directory of a CD-ROM book (default: .)</dd>
</dl> <h3>Default action:</h3>
<dl> 
 
<dd>When invoked as `ebunzip', uncompression is the default action. When invoked as `ebzipinfo', listing information is the default action. Otherwise, compression is the default action.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to m-kasahr@sra.co.jp.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997-2006 Motoyuki Kasahara</p>
