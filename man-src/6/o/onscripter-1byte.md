---
title: "onscripter-1byte(6)"
name: "onscripter-1byte"
section: "6"
letter: "o"
url: "/docs/linux/man/6-onscripter-1byte/"
description: "onscripter – NScripter-compatible visual novel games engine"
---

<p>onscripter – NScripter-compatible visual novel games engine</p> <h2>SYNOPSIS</h2>
<pre><code>onscripter [option ...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>onscripter</b> command.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>

<p><b>onscripter</b> is a program that implements the visual novel games engine NScripter. It is able to run Japanese (Shift-JIS encoding) games. <b>onscripter-1byte</b> is built in order to play English games by forcing 1-byte mode.</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>

<dl> 
<dt> <b>--cdaudio</b> </dt> 
<dd>Use CD audio if available.</dd> 
<dt> <b>--cdnumber </b><i>no</i><i> </i></dt> 
<dd>Choose the CD-ROM drive number.</dd> 
<dt><b>-f </b><i>file</i><i> </i><b>--font </b><i>file</i><i> </i></dt> 
<dd>Set a TTF font file.</dd> 
<dt> <b>--registry </b><i>file</i><i> </i></dt> 
<dd>Set a registry file.</dd> 
<dt> <b>--dll </b><i>file</i><i> </i></dt> 
<dd>Set a dll file.</dd> 
<dt><b>-r </b><i>path</i><i> </i><b>--root </b><i>path</i><i> </i></dt> 
<dd>Set the root path to the archives.</dd> 
<dt> <b>--fullscreen</b> </dt> 
<dd>Start in fullscreen mode.</dd> 
<dt> <b>--window</b> </dt> 
<dd>Start in window mode.</dd> 
<dt> <b>--force-button-shortcut</b> </dt> 
<dd>Ignore useescspc and getenter command.</dd> 
<dt> <b>--enable-wheeldown-advance</b> </dt> 
<dd>Advance the text on mouse wheeldown event.</dd> 
<dt> <b>--disable-rescale</b> </dt> 
<dd>Do not rescale the images in the archives when compiled with -DPDA.</dd> 
<dt> <b>--edit</b> </dt> 
<dd>Enable editing the volumes and the variables when 'z' is pressed.</dd> 
<dt> <b>--key-exe </b><i>file</i><i> </i></dt> 
<dd>Set a file (*.EXE) that includes a key table.</dd> 
<dt><b>-h</b> <b>--help</b> </dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b> <b>--version</b> </dt> 
<dd>Show version of program.</dd>
</dl> <h2>EXAMPLE</h2>
<p>After decompressing the game data directory, we call it /path/foo for convient, please use the follow command to perform the game:</p>
<p><b>onscripter -r /path/foo</b></p>
<p>If the game is not containing default.ttf, we can use -f to assign one as following:</p>

<p><b>onscripter -r /path/foo -f /usr/share/fonts/truetype/vlgothic/VL-Gothic-Regular.ttf</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Ying-Chun Liu (PaulLiu) grandpaul@gmail.com for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
