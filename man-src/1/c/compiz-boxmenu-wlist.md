---
title: "compiz-boxmenu-wlist(1)"
name: "compiz-boxmenu-wlist"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compiz-boxmenu-wlist/"
description: "compiz-boxmenu-wlist – tell compiz-boxmenu-daemon to display just a window list"
---

<p>compiz-boxmenu-wlist – tell compiz-boxmenu-daemon to display just a window list</p> <h2>SYNOPSIS</h2>
<pre><code>compiz-boxmenu-wlist [ -h ] [ -i ] [ -m ] [ -c ]</code></pre><h2>DESCRIPTION</h2>
<p><b>compiz-boxmenu-wlist</b> is a D-Bus client for compiz-boxmenu-daemon that shows a list of all the windows.</p>
 <h2>OPTIONS</h2>
<p>If no options are given, <b>compiz-boxmenu-wlist</b> will just show a list of all the windows across all viewports without any icons.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show help options  </dd> 
<dt><b>-i, <b>--images</b></b></dt> 
<dd>Use IMAGES in the window list  </dd> 
<dt><b>-m, <b>--minimized</b></b></dt> 
<dd>Show only MINIMIZED windows in the window list  </dd> 
<dt><b>-c, <b>--current-viewport</b></b></dt> 
<dd>Show only windows in CURRENT VIEWPORT in the window list  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by ShadowKyogre</p>  <h2>SEE ALSO</h2>
<p>compiz-boxmenu(1), compiz-boxmenu-daemon(1), compiz-boxmenu-editor(1), <br/> compiz-boxmenu-dlist(1), compiz-boxmenu-dplist(1), compiz-boxmenu-vplist(1)</p>
