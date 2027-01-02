---
title: "compiz-boxmenu-vplist(1)"
name: "compiz-boxmenu-vplist"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compiz-boxmenu-vplist/"
description: "compiz-boxmenu-vplist – tell compiz-boxmenu-daemon to display just a viewport list"
---

<p>compiz-boxmenu-vplist – tell compiz-boxmenu-daemon to display just a viewport list</p> <h2>SYNOPSIS</h2>
<pre><code>compiz-boxmenu-vplist [ -h ] [ -i ] [ -v ICON ] [ -w ]</code></pre><h2>DESCRIPTION</h2>
<p><b>compiz-boxmenu-vplist</b> is a D-Bus client for compiz-boxmenu-daemon that shows a list of all the viewports.</p>
 <h2>OPTIONS</h2>
<p>If no options are given, <b>compiz-boxmenu-vplist</b> will just show a list of all the viewports without any icons and no wrap navigation.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show help options  </dd> 
<dt><b>-i, <b>--images</b></b></dt> 
<dd>Use IMAGES in the viewportlist. Change the viewport icon with <b>-d</b> <i>ICON</i>.  </dd> 
<dt><b>-v <i>ICON</i>, <b>--viewport-icon</b><i>[=ICON]</i></b></dt> 
<dd>Use <i>ICON/FILENAME</i> as the viewport icon.  </dd> 
<dt><b>-w, <b>--wrap</b></b></dt> 
<dd>Turn on viewport wrap navigation  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by ShadowKyogre</p>  <h2>SEE ALSO</h2>
<p>compiz-boxmenu(1), compiz-boxmenu-daemon(1), compiz-boxmenu-editor(1), <br/> compiz-boxmenu-dlist(1), compiz-boxmenu-dplist(1), compiz-boxmenu-wlist(1)</p>
