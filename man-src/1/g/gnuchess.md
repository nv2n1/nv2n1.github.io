---
title: "gnuchess(1)"
name: "gnuchess"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnuchess/"
description: "Chess – GNU Chess"
---

<p>Chess – GNU Chess</p> <h2>SYNOPSIS</h2>
<pre><code>gnuchess [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>GNU Chess 6.2.9 Copyright © 2021 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
<p>Play the game of chess.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display version information and exit</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>make the program silent on startup</dd> 
<dt><b>--silent</b></dt> 
<dd>same as <b>-q</b></dd> 
<dt><b>-x</b>, <b>--xboard</b></dt> 
<dd>start in engine mode</dd> 
<dt><b>-p</b>, <b>--post</b></dt> 
<dd>start up showing thinking</dd> 
<dt><b>-e</b>, <b>--easy</b></dt> 
<dd>disable thinking in opponents time</dd> 
<dt><b>-m</b>, <b>--manual</b></dt> 
<dd>enable manual mode</dd> 
<dt><b>-u</b>, <b>--uci</b></dt> 
<dd>enable UCI protocol (externally behave as UCI engine)</dd> 
<dt><b>-M</b> size, <b>--memory</b>=<i>size</i></dt> 
<dd>specify memory usage in MB for hashtable</dd> 
<dt><b>-a</b> filename, <b>--addbook</b>=<i>filename</i></dt> 
<dd>compile book.bin from pgn book 'filename'</dd> 
<dt><b>-g</b>, <b>--graphic</b></dt> 
<dd>enable graphic mode</dd>
<dd>Options xboard and post are accepted without leading dashes for backward compatibility.</dd> 
 
<dd>Moves are accepted either in standard algebraic notation (SAN) or in coordinate algebraic notation.</dd> 
 
<dd>The file 'gnuchess.ini' allows setting config options if <b>--uci</b> is not used. See 'info gnuchess' for details. The file is looked for in three locations according to this precedence: current directory, the directory pointed to by environment variable GNUCHESS_PKGDATADIR, or the package data directory stated at configure time.</dd></dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gnu-chess@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>Chess</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Chess</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gnuchess</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
