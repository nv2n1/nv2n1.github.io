---
title: "compiz-boxmenu-daemon(1)"
name: "compiz-boxmenu-daemon"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compiz-boxmenu-daemon/"
description: "compiz-boxmenu-daemon – the daemon that holds Compiz Boxmenu's menus"
---

<p>compiz-boxmenu-daemon – the daemon that holds Compiz Boxmenu's menus</p> <h2>SYNOPSIS</h2>
<pre><code>compiz-boxmenu-daemon [ -h ] [ -c FILE ] [ -p ]</code></pre><h2>DESCRIPTION</h2>
<p><b>compiz-boxmenu-daemon</b> is the D-Bus daemon for Compiz Boxmenu. It preloads the menus specified in <i>FILE</i> , if it's specified.</p>
 <h2>OPTIONS</h2>
<p>If no options are given, <b>compiz-boxmenu-daemon</b> will just show the menus listed in <i>$HOME/.config/boxmenu/precache.ini</i> or <i>/etc/xdg/compiz/boxmenu/precache.ini</i></p>

<dl> 
<dt><b>-h</b></dt> 
<dd>Show help options  </dd> 
<dt><b>-c <i>FILE</i>, <b>--config</b><i>[=FILE]</i></b></dt> 
<dd>Use <i>FILE</i> instead of the default daemon configuration  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by ShadowKyogre</p>  <h2>SEE ALSO</h2>
<p>compiz-boxmenu(1), compiz-boxmenu-editor(1), <br/> compiz-boxmenu-dlist(1), compiz-boxmenu-dplist(1), compiz-boxmenu-vplist(1), compiz-boxmenu-wlist(1)</p>
