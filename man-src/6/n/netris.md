---
title: "netris(6)"
name: "netris"
section: "6"
letter: "n"
url: "/docs/linux/man/6-netris/"
description: "netris – networked version of tetris"
---

<p>netris – networked version of tetris</p> <h2>SYNOPSIS</h2>
<pre><code>netris [-wFDSCHR] [-c host] [-p port] [-k keys] [-i sec] [-r robot] [-s seed]</code></pre><h2>DESCRIPTION</h2>
<p>The object of the game Tetris is to fit the shapes together forming complete rows, which then vanish. When the shapes fill up to the top, the game ends. This version of Tetris can be played against other people over a network.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b></dt> 
<dd>Wait for connection from another host running netris.</dd> 
<dt><b>-c  host</b></dt> 
<dd>Initiate connection to waiting netris running on <i>host</i>.</dd> 
<dt><b>-p  port</b></dt> 
<dd>Set the port number to use for connecting to netris, the default port is 9284.</dd> 
<dt><b>-k  keys</b></dt> 
<dd>Remap keys, the argument is a prefix of the string containing the keys in order: left, rotate, right, drop, down-faster, toggle-spying, pause, faster, redraw and new game. Use the &quot;^&quot; character to prefixes controls. The default is to use &quot;jkl mspf^ln&quot;.</dd> 
<dt><b>-i  sec</b></dt> 
<dd>Set the step-down interval, in seconds.</dd> 
<dt><b>-r  robot</b></dt> 
<dd>Execute <i>robot</i> (a command) as a robot controlling the game instead of the keyboard.</dd> 
<dt><b>-F</b></dt> 
<dd>Use fair robot interface.</dd> 
<dt><b>-s  seed</b></dt> 
<dd>Start with given random seed.</dd> 
<dt><b>-D</b></dt> 
<dd>Drops go into drop mode, this means that sliding off a cliff after a drop causes another drop automatically.</dd> 
<dt><b>-S</b></dt> 
<dd>Disable inverse/bold/color for slow terminals.</dd> 
<dt><b>-C</b></dt> 
<dd>Disable color.</dd> 
<dt><b>-H</b></dt> 
<dd>Show distribution and warranty information.</dd> 
<dt><b>-R</b></dt> 
<dd>Show the rules of the game.</dd>
</dl> <h2>RULES</h2> <h3>Two player mode</h3>
<p>It's just like normal Tetris except that when you clear more than one row with a single piece, the other player's board is moved up and junk rows are added to the bottom. If you clear 2, 3 or 4 rows, 1, 2 or 4 junk rows are added to your opponent's board, respectively. The junk rows have exactly one empty column. For each group of junk rows given, the empty columns will line up. This is intentional.</p>
<p>The longest surviving player wins the game.</p>
 <h3>One player mode</h3>
<p>This mode is currently very boring, because there's no scoring and it never gets any faster. This will be rectified at some point. I'm not very motivated to do it right now because I'm sick of one player Tetris. For now, use the &quot;f&quot; key (by default) to make the game go faster. Speed-ups cannot be reversed for the remainder of the game.</p>
 <h2>AUTHORS</h2>
<p>Netris was written by Mark H. Weaver &lt;mhw@netris.org&gt;.</p>
<p>This manual page was written by Edward Betts &lt;edward@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
