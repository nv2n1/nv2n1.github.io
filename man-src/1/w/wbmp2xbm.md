---
title: "wbmp2xbm(1)"
name: "wbmp2xbm"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wbmp2xbm/"
description: "wbmp2xbm – converts WBMP to XBM"
---

<p>wbmp2xbm – converts WBMP to XBM</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>wbmp2xbm [-v|--verbose] [--debug=<i>n</i>] <i>file.wbmp</i> <i>...</i></dt> 
 
<dt>wbmp2xbm (-h|--help|--usage)</dt> 
 
<dt>wbmp2xbm (-V|--version)</dt> 

</dl><h2>DESCRIPTION</h2>
<p>wbmp2xbm is a converter from WAP Wireless Bitmaps (WBMP) to X Bitmaps (XBM) written in Perl. It uses the same converting library as the WAP WML browser wApua.</p>
<p>wbmp2xbm needs at least one WBMP file as argument and will save it as XBM file with the same basename but a .xbm suffix.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help, --usage</dt> 
<dd>Shows a summary of options.</dd> 
<dt>-V, --version</dt> 
<dd>Shows the version of wbmp2xbm.</dd> 
<dt>-d <i>n</i>, --debug=<i>n</i></dt> 
<dd>Sets the level of debug output to <i>n</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>wApua</b>(1p), <b>wbmp2xpm</b>(1), <b><a href="/docs/linux/man/1-convert/">convert</a></b>(1).</p>
<p>The wApua FAQ at &lt;https://fsinfo.noone.org/~abe/wApua/FAQ.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000, 2006, 2009 by Axel Beckert &lt;wapua@deuxchevaux.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL. It also came with wApua in the file <i>COPYING</i>.</p> <h2>AUTHOR</h2>
<p>wbmp2xbm was written by Axel Beckert &lt;wapua@deuxchevaux.org&gt;</p>
