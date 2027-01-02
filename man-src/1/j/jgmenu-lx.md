---
title: "jgmenu-lx(1)"
name: "jgmenu-lx"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jgmenu-lx/"
description: "jgmenu-lx – generate jgmenu flavoured CSV menu data"
---

<p>jgmenu-lx – generate jgmenu flavoured CSV menu data</p> <h2>SYNOPSIS</h2>
<pre><code>jgmenu_run lx</code></pre><h2>DESCRIPTION</h2>
<p>jgmenu_run lx generates jgmenu flavoured CSV menu data for freedesktop.org defined application menus, using LXDE's libmenu-cache.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>XDG_MENU_PREFIX</b></dt> 
<dd>This can be used to specity a .menu file. For example, XDG_MENU_PREFIX=lxde- will load lxde-applications.menu</dd>
</dl>

<dl> 
<dt><b>JGMENU_NO_DIRS</b></dt> 
<dd>If set, applications will be listed without a directory structure</dd>
</dl>

<dl> 
<dt><b>JGMENU_NO_PEND</b></dt> 
<dd>Do not read append.csv or prepend.csv</dd>
</dl>

<dl> 
<dt><b>JGMENU_NAME_FORMAT</b></dt> 
<dd>See csv_name_format in jgmenu(1)</dd>
</dl>
 <h2>KNOWN ISSUES</h2>
<p>xfce-applications.menu is not parsed correctly.</p> <h2>AUTHORS</h2>
<p>Johan Malm.</p>
