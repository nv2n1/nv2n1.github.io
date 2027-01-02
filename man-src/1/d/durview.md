---
title: "durview(1)"
name: "durview"
section: "1"
letter: "d"
url: "/docs/linux/man/1-durview/"
description: "durview – manual page for durview 0.29.0"
---

<p>durview – manual page for durview 0.29.0</p> <h2>DESCRIPTION</h2>
<p>usage: durview [-h] [--256color | <b>--16color]</b> [--cp437] [-b] [--wrap WRAP]</p>
<dl> 
 
<dd>[--nomouse] [--theme THEME] [-V] [filename ...]</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>filename</dt> 
<dd>.ANS, .ASC or .dur file(s) to view</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--256color</b></dt> 
<dd>Try 256 color mode</dd> 
<dt><b>--16color</b></dt> 
<dd>Try 16 color mode</dd> 
<dt><b>--cp437</b></dt> 
<dd>Display extended characters on the screen using Code Page 437 (IBM-PC/MS-DOS) encoding instead of Utf-8. (Requires CP437 capable terminal and font) (beta)</dd> 
<dt><b>-b</b>, <b>--blackbg</b></dt> 
<dd>Use a black background color instead of terminal default</dd> 
<dt><b>--wrap</b> WRAP</dt> 
<dd>Number of columns to wrap lines at when loading ASCII and ANSI files (default 80)</dd> 
<dt><b>--nomouse</b></dt> 
<dd>Disable mouse support</dd> 
<dt><b>--theme</b> THEME</dt> 
<dd>Load a custom theme file</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version number and exit</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>durdraw,</b> <b>durfetch</b></p>
