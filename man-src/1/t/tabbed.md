---
title: "tabbed(1)"
name: "tabbed"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tabbed/"
description: "tabbed – generic tabbed interface"
---

<p>tabbed – generic tabbed interface</p> <h2>SYNOPSIS</h2>
<pre><code>tabbed [-c] [-d] [-k] [-s] [-v] [-g geometry] [-n name] [-p [s{+/-}]pos] [-o normbgcol] [-O normfgcol] [-t selbgcol] [-T selfgcol] [-u urgbgcol] [-U urgfgcol] [-r narg] [command ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>tabbed</b> is a simple tabbed container for applications which support XEmbed. Tabbed will then run the provided command with the xid of tabbed as appended argument. (See EXAMPLES.) The automatic spawning of the command can be disabled by providing the -s parameter. If no command is provided tabbed will just print its xid and run no command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>close tabbed when the last tab is closed. Mutually exclusive with -f.</dd> 
<dt><b>-d</b></dt> 
<dd>detaches tabbed from the terminal and prints its XID to stdout.</dd> 
<dt><b>-f</b></dt> 
<dd>fill up tabbed again by spawning the provided command, when the last tab is closed. Mutually exclusive with -c.</dd> 
<dt><b>-g</b><i> geometry</i></dt> 
<dd>defines the X11 geometry string, which will fixate the height and width of tabbed. The syntax is [=][<i>width</i>{xX}<i>height</i>][{+-}<i>xoffset</i>{+-}<i>yoffset</i>]. See <b><a href="/docs/linux/man/3-xparsegeometry/">XParseGeometry</a></b>(3) for further details.</dd> 
<dt><b>-k</b></dt> 
<dd>close foreground tabbed client (instead of tabbed and all clients) when WM_DELETE_WINDOW is sent.</dd> 
<dt><b>-n</b><i> name</i></dt> 
<dd>will set the WM_CLASS attribute to <i>name.</i></dd> 
<dt><b>-p</b> [<b>s</b>{+-}]<b><i>pos</i></b></dt> 
<dd>will set the absolute or relative position of where to start a new tab. When <i>pos</i> is is given without 's' in front it is an absolute position. Then negative numbers will be the position from the last tab, where -1 is the last tab. If 's' is given, then <i>pos</i> is a relative position to the current selected tab. If this reaches the limits of the tabs; those limits then apply.</dd> 
<dt><b>-r</b><i> narg</i></dt> 
<dd>will replace the <i>narg</i> th argument in <i>command</i> with the window id, rather than appending it to the end.</dd> 
<dt><b>-s</b></dt> 
<dd>will disable automatic spawning of the command.</dd> 
<dt><b>-o</b><i> normbgcol</i></dt> 
<dd>defines the normal background color. #<i>RGB</i>, #<i>RRGGBB</i>, and X color names are supported.</dd> 
<dt><b>-O</b><i> normfgcol</i></dt> 
<dd>defines the normal foreground color.</dd> 
<dt><b>-t</b><i> selbgcol</i></dt> 
<dd>defines the selected background color.</dd> 
<dt><b>-T</b><i> selfgbcol</i></dt> 
<dd>defines the selected foreground color.</dd> 
<dt><b>-u</b><i> urgbgcol</i></dt> 
<dd>defines the urgent background color.</dd> 
<dt><b>-U</b><i> urgfgbcol</i></dt> 
<dd>defines the urgent foreground color.</dd> 
<dt><b>-v</b></dt> 
<dd>prints version information to stderr, then exits.</dd>
</dl> <h2>USAGE</h2>
<dl> 
<dt><b>Mod-Shift-Return</b></dt> 
<dd>open new tab</dd> 
<dt><b>Mod-Shift-h</b></dt> 
<dd>previous tab</dd> 
<dt><b>Mod-Shift-l</b></dt> 
<dd>next tab</dd> 
<dt><b>Mod-Shift-j</b></dt> 
<dd>move selected tab one to the left</dd> 
<dt><b>Mod-Shift-k</b></dt> 
<dd>move selected tab one to the right</dd> 
<dt><b>Mod-Shift-u</b></dt> 
<dd>toggle autofocus of urgent tabs</dd> 
<dt><b>Mod-Tab</b></dt> 
<dd>toggle between the selected and last selected tab</dd> 
<dt><b>Mod-`</b></dt> 
<dd>open dmenu to either create a new tab appending the entered string or select an already existing tab.</dd> 
<dt><b>Mod-q</b></dt> 
<dd>close tab</dd> 
<dt><b>Mod-u</b></dt> 
<dd>focus next urgent tab</dd> 
<dt><b>Mod-[0..9]</b></dt> 
<dd>jumps to nth tab</dd> 
<dt><b>F11</b></dt> 
<dd>Toggle fullscreen mode.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ tabbed surf -e</p>
<dl> 
<dt>$ tabbed urxvt -embed</dt> 
 
<dt>$ tabbed xterm -into</dt> 
 
<dt>$ xid=$(tabbed -d);urxvt -embed $xid</dt> 
 
<dt>$ tabbed -r 2 st -w '' -e tmux</dt> 

</dl> <h2>CUSTOMIZATION</h2>
<p><b>tabbed</b> by default uses Ctrl as Mod key and can be customized by creating a custom config.h and (re)compiling the source code. This keeps it fast, secure and simple.</p>
<p>Debian also provides the <b>tabbed.meta</b> alternative which uses the Windows key as Mod key.</p> <h2>AUTHORS</h2>
<p>See the LICENSE file for the authors.</p> <h2>LICENSE</h2>
<p>See the LICENSE file for the terms of redistribution.</p> <h2>SEE ALSO</h2>
<p><b>st</b>(1),</p> <h2>BUGS</h2>
<p>Please report them.</p>
