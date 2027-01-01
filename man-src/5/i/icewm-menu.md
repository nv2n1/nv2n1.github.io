---
title: "icewm-menu(5)"
name: "icewm-menu"
section: "5"
letter: "i"
url: "/docs/linux/man/5-icewm-menu/"
description: "icewm-menu – The menu file is responsible for configuring most of the icewm(1) root menu and the start menu."
---

<h3>NAME</h3>
<pre> icewm-menu - icewm menu configuration file
</pre> <h3>SYNOPSIS</h3>
<pre> $ICEWM_PRIVCFG/menu
 $XDG_CONFIG_HOME/icewm/menu
 $HOME/.icewm/menu
 /etc/X11/icewm/menu
 /usr/share/icewm/menu
</pre> <h3>DESCRIPTION</h3>
<p>The <i>menu</i> file is responsible for configuring most of the <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) root menu and the start menu.</p>
<p>A menu that gives access to applications; usually customized by the user. The <b><a href="/docs/linux/man/1-icewm-menu-fdo/">icewm-menu-fdo</a></b>(1) program generates a default menu that contains most of the systems desktop applications. Similar programs are <b>xdg_menu</b>(1), <b>mmaker</b>(1), <b>xde-menu</b>(1) and <b>xdgmenumaker</b>(1).</p> <h3>FORMAT</h3>
<p>The file contains lines with the following syntax:</p>
<dl> 
<dt><b>prog</b> <b>&quot;</b><i>title</i><b>&quot;</b> <i>icon</i> <i>program</i> <i>options</i></dt> 
<dd>Specifies a program to execute when the menu item is selected.</dd> 
<dt><b>restart</b> <b>&quot;</b><i>title</i><b>&quot;</b> <i>icon</i> <i>program</i> <i>options</i></dt> 
<dd>Specifies a program to replace the window manager when the menu item is selected. This is for launching other window managers from within <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1).</dd> 
<dt><b>runonce</b> <b>&quot;</b><i>title</i><b>&quot;</b> <i>icon</i> <b>&quot;</b>[<i>name</i>][<b>.</b><i>class</i>]<b>&quot;</b> <i>program</i> <i>options</i></dt> 
<dd>Specifies a program to execute when the menu item is selected; however, if a window of the specified <i>name</i> and <i>class</i> is present, the program will not be run again.</dd> 
<dt><b>menu</b> <b>&quot;</b><i>title</i><b>&quot;</b> <i>icon</i> <b>{</b> # contained items <b>}</b></dt> 
<dd>Specifies a sub-menu. The lines that appear between the braces can be any menu item described here.</dd> 
<dt><b>menufile</b> <b>&quot;</b><i>title</i><b>&quot;</b> <i>icon</i> <b>&quot;</b><i>filename</i><b>&quot;</b></dt> 
<dd>Specifies a file from which to collect sub-menu items (lines) and place them at this point in the menu.</dd> 
<dt><b>menuprog</b> <b>&quot;</b><i>title</i><b>&quot;</b> <i>icon</i> <i>program</i> <i>options</i></dt> 
<dd>Specifies a program that will print sub-menu items on standard output, which will be collected and placed in the sub-menu at this point.</dd> 
<dt><b>menuprogreload</b> <b>&quot;</b><i>title</i><b>&quot;</b> <i>icon</i> <i>timeout</i> <i>program</i> <i>options</i></dt> 
<dd>Similar to <b>menuprog</b>, but after at least <i>timeout</i> seconds the menu is regenerated.</dd> 
<dt><b>include</b> <b>&quot;</b><i>filename</i><b>&quot;</b></dt> 
<dd>Read additional entries from the file <i>filename</i></dd> 
<dt><b>includeprog</b> <i>program</i> <i>options</i></dt> 
<dd>Read additional entries from the output of <i>program</i> <i>options</i>.</dd> 
<dt><b>separator</b></dt> 
<dd>A separator for menu items.</dd>
</dl>
<p>Where</p>
<dl> 
<dt><b>prog</b>, <b>restart</b>, <b>runonce</b>, <b>menu</b>, <b>menufile</b>, <b>menuprog</b>, <b>menuprogreload</b>, <b>include</b>, <b>includeprog</b>, <b>separator</b></dt> 
<dd>These are literal string keywords.</dd> 
<dt><b>&quot;</b><i>title</i><b>&quot;</b></dt> 
<dd>This is the <i>title</i> string associated with the menu item that is displayed in the menu. When the <i>title</i> contains spaces, the title must be surrounded by double quotes (&quot;&quot;).</dd> 
<dt><i>icon</i></dt> 
<dd>Is the name of the icon file (with or without extension) or the full path to an icon file.</dd> 
<dt><b>&quot;</b>[<i>name</i>][<b>.</b><i>class</i>]<b>&quot;</b></dt> 
<dd><i>name</i> is the resource name of a window launched by <i>program</i> and <i>class</i> is the resource class of the window. Only one of <i>name</i> or <i>class</i> need be specified. This is used to determine whether the program is already running and is used with the <b>runonce</b> keyword.</dd> 
<dt><i>program</i> <i>options</i></dt> 
<dd><i>program</i> is the name of the executable or full path to the executable file that will be run in response to selecting the menu item. When used with the <b>menuprog</b> keyword, the <i>program</i> must print on standard output the contents of the menu and is used for dynamic menus. <p><i>options</i> are the options and arguments passed to the <i>program</i> verbatim.</p> </dd> 
<dt><i>filename</i></dt> 
<dd><i>filename</i> is the name of the file relative to one of the <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) configuration directories, or the full path to a file. The file is used with the <b>menufile</b> keyword and specifies the file from which to read further menu items.</dd>
</dl> <h3>EXAMPLES</h3>
<p>Following is the example <i>menu</i> file that ships with <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1):</p>

<pre> # This is an example for IceWM's menu definition file.
 #
 # Place your variants in /etc/X11/icewm or in $HOME/.icewm
 # since modifications to this file will be discarded when you
 # (re)install icewm.
 #
 prog xterm xterm xterm
 prog rxvt xterm rxvt -bg black -cr green -fg white -C -fn 9x15 -sl 500
 prog fte fte fte
 prog NEdit nedit nedit
 prog Mozilla mozilla mozilla
 prog XChat xchat xchat
 prog Gimp gimp gimp
 separator
 menuprog &quot;Desktop Apps&quot; folder icewm-menu-fdo
 menufile Programs folder programs
 menufile Tool_bar folder toolbar
</pre> <h3>FILES</h3>
<p>Locations for the <i>menu</i> file are as follows:</p>

<pre> $ICEWM_PRIVCFG/menu
 $XDG_CONFIG_HOME/icewm/menu
 $HOME/.icewm/menu
 /etc/X11/icewm/menu
 /usr/share/icewm/menu
</pre>
<p>The locations are searched in the order listed; the first file found is read and the remainder ignored.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b><a href="/docs/linux/man/1-icewm-menu-fdo/">icewm-menu-fdo</a></b>(1).</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution.</p>
