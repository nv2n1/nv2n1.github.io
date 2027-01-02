---
title: "compiz-boxmenu-dplist(1)"
name: "compiz-boxmenu-dplist"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compiz-boxmenu-dplist/"
description: "compiz-boxmenu-dplist – tell compiz-boxmenu-daemon to display just a desktop list"
---

<p>compiz-boxmenu-dplist – tell compiz-boxmenu-daemon to display just a desktop list</p> <h2>SYNOPSIS</h2>
<pre><code>compiz-boxmenu-dplist [ -h ] [ -i ] [ -d ICON ]</code></pre><h2>DESCRIPTION</h2>
<p><b>compiz-boxmenu-dplist</b> is a D-Bus client for compiz-boxmenu-daemon that shows a list of all the desktops.</p>
 <h2>OPTIONS</h2>
<p>If no options are given, <b>compiz-boxmenu-dplist</b> will just show a list of all the desktops without any icons.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show help options  </dd> 
<dt><b>-i, <b>--images</b></b></dt> 
<dd>Use IMAGES in the desktoplist. Change the desktop icon with <b>-d</b> <i>ICON</i>.  </dd> 
<dt><b>-d <i>ICON</i>, <b>--desktop-icon</b><i>[=ICON]</i></b></dt> 
<dd>Use <i>ICON/FILENAME</i> as the desktop icon.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by ShadowKyogre</p>  <h2>SEE ALSO</h2>
<p>compiz-boxmenu(1), compiz-boxmenu-daemon(1), compiz-boxmenu-editor(1), <br/> compiz-boxmenu-dlist(1), compiz-boxmenu-vplist(1), compiz-boxmenu-wlist(1)</p>
