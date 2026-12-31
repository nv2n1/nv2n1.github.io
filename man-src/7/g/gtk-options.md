---
title: "gtk-options(7)"
name: "gtk-options"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gtk-options/"
description: "gtk-options – Standard Command Line Options for GTK Programs"
---

<p>gtk-options – Standard Command Line Options for GTK Programs</p> <h2>SYNOPSIS</h2>
<pre><code>program [standard options] [specific options] arguments</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the command line options, which are common to all GTK based applications.</p> <h2>OPTIONS</h2> <h3>GTK OPTIONS</h3>
<dl> 
<dt><b>--gtk-module</b>=<i>MODULE</i></dt> 
<dd>Load an additional Gtk module.</dd> 
<dt><b>--gtk-debug</b>=<i>FLAGS</i></dt> 
<dd>A colon separated list of GTK debugging flags to set. Valid flags are <i>objects</i>, <i>misc</i>, <i>signals</i>, <i>dnd</i>, and <i>plugsocket</i>. The special value <i>all</i> enables all flags.</dd> 
<dt><b>--gtk-no-debug</b>=<i>FLAGS</i></dt> 
<dd>GTK debugging flags to unset. Use this options to override the <i>GTK_DEBUG</i> environment variable.</dd> 
<dt><b>--g-fatal-warnings</b></dt> 
<dd>Make all warnings fatal.</dd>
</dl> <h3>GDK OPTIONS</h3>
<dl> 
<dt><b>--display</b>=<i>DISPLAY</i></dt> 
<dd>Set the X display to use. Use this option to override the <i>DISPLAY</i> environment variable.</dd> 
<dt><b>--screen</b>=<i>SCREEN</i></dt> 
<dd>X screen to use. Use this options to override the screen part of the <i>DISPLAY</i> environment variable (see the <i>DISPLAY NAMES</i> section of the <i><a href="/docs/linux/man/7-x/">X</a></i>(7x) manual page).</dd> 
<dt><b>--sync</b></dt> 
<dd>Make X calls synchronous. This slows down the program considerably, but may be useful for debugging purposes.</dd> 
<dt><b>--no-xshm</b></dt> 
<dd>Do not use the X server´s XSHM shared memory extension. This slows down the program.</dd> 
<dt><b>--name</b>=<i>NAME</i></dt> 
<dd>Program name as used by the window manager.</dd> 
<dt><b>--class</b>=<i>CLASS</i></dt> 
<dd>Program class as used by the window manager.</dd>
</dl>
<p><b>--gxid_host</b>=<i>HOST</i></p>
<p><b>--gxid_port</b>=<i>PORT</i></p>
<p><b>--xim-preedit</b></p>
<dl> 
<dt><b>--xim-status</b></dt> 
<dd>Control the X input method.</dd> 
<dt><b>--gdk-debug</b>=<i>FLAGS</i></dt> 
<dd>A colon-separated list of GDK debugging flags to set. This only works if your GDK library was compile with debugging support. Valid flags are <i>events</i>, <i>misc</i>, <i>dnd</i>, <i>color-context</i>, and <i>xim</i>. The special value <i>all</i> enables all valid flags.</dd> 
<dt><b>--gdk-no-debug</b>=<i>FLAGS</i></dt> 
<dd>A colon-separated list of GDK debugging flags to unset. Use this options to override the <i>GDK_DEBUG</i> environment variable.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-x/">X</a></b>(7x), the GTK documentation, and the GDK documentation.</p>
<p>For most GTK programs there will be additional command line options, which are specific to the program. These will be explained in the application´s documentation.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jochen Voss &lt;voss@debian.org&gt;.</p>
