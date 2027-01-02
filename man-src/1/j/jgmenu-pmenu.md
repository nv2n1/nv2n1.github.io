---
title: "jgmenu-pmenu(1)"
name: "jgmenu-pmenu"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jgmenu-pmenu/"
description: "jgmenu-pmenu – generate jgmenu flavoured CSV menu data"
---

<p>jgmenu-pmenu – generate jgmenu flavoured CSV menu data</p> <h2>SYNOPSIS</h2>
<p>jgmenu_run pmenu [-h | –help] [–append-file &lt;FILE&gt;]</p><p>[–prepend-file &lt;FILE&gt;] [–locale &lt;LOCALE&gt;]</p><h2>DESCRIPTION</h2>
<p>Generates jgmenu flavoured CSV menu data based on .desktop and .directory files found on the system, but ignores any .menu files. Instead of the structure specified in the .menu file, it simply maps each “.desktop” application onto one of the “.directory” categories. If a matching “.directory” category does not exist, it tries to cross-reference “additional categories” to “related categories” in accordance with the XDG menu-spec. This is a generic approach which avoids Desktop Environment specific rules defined in the .menu file. It ensures that all .desktop files are included in the menu.</p>
<p>The root menu is appended/prepended by the contents of the following files if they exist:</p>
<dl> 
<dt>•</dt> 
<dd>~/.config/jgmenu/append.csv<i></i></dd> 
<dt>•</dt> 
<dd>~/.config/jgmenu/prepend.csv<i></i></dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<i>, --help</i></b></dt> 
<dd>Show this help message and exit</dd>
</dl>

<dl> 
<dt><b>--append-file FILE<i></i></b></dt> 
<dd>Path to menu file to append to the root menu</dd>
</dl>

<dl> 
<dt><b>--prepend-file FILE<i></i></b></dt> 
<dd>Path to menu file to prepend to the root menu</dd>
</dl>

<dl> 
<dt><b>--locale LOCALE<i></i></b></dt> 
<dd>Use a custom locale (e.g. en_US.UTF-8<i>).</i> <i>Available locales can be shown by running locale -a</i>.</dd>
</dl>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>JGMENU_SINGLE_WINDOW<i></i></b></dt> 
<dd>If set, ^checkout()<i> items will be replaced by ^root()</i></dd>
</dl>

<dl> 
<dt><b>JGMENU_NO_DIRS<i></i></b></dt> 
<dd>If set, applications will be listed without a directory structure</dd>
</dl>
 <h2>AUTHORS</h2>
<p>Johan Malm.</p>
