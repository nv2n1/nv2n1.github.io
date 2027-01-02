---
title: "compiz-boxmenu(1)"
name: "compiz-boxmenu"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compiz-boxmenu/"
description: "compiz-boxmenu – control Compiz Boxmenu"
---

<p>compiz-boxmenu – control Compiz Boxmenu</p> <h2>SYNOPSIS</h2>
<pre><code>compiz-boxmenu [ -h ] [ -m FILE ] [ -p ]</code></pre><h2>DESCRIPTION</h2>
<p><b>compiz-boxmenu</b> is the main D-Bus client for compiz-boxmenu-daemon. It shows different menus based on the <i>FILE</i> specified. It can also make the menu a window that stays around after you clicked a menu entry to launch a program.</p> <h2>OPTIONS</h2>
<p>If no options are given, <b>compiz-boxmenu</b> will just show the menu stored in <i>$HOME/.config/boxmenu/menu.xml</i> or <i>/etc/xdg/compiz/boxmenu/menu.xml</i></p>

<dl> 
<dt><b>-h</b></dt> 
<dd>Show help options  </dd> 
<dt><b>-m <i>FILE</i>, <b>--menu</b><i>[=FILE]</i></b></dt> 
<dd>Use <i>FILE</i> instead of the default menu file  </dd> 
<dt><b>-p, <b>--pin</b></b></dt> 
<dd>PIN the root menu as soon as it's generated or retrieved</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by ShadowKyogre</p>  <h2>SEE ALSO</h2>
<p>compiz-boxmenu-daemon(1), compiz-boxmenu-editor(1), <br/> compiz-boxmenu-dlist(1), compiz-boxmenu-dplist(1), compiz-boxmenu-vplist(1), compiz-boxmenu-wlist(1)</p>
