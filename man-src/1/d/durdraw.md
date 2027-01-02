---
title: "durdraw(1)"
name: "durdraw"
section: "1"
letter: "d"
url: "/docs/linux/man/1-durdraw/"
description: "durdraw – versatile ASCII and ANSI Art text editor for drawing in terminal"
---

<p>durdraw – versatile ASCII and ANSI Art text editor for drawing in terminal</p> <h2>SYNOPSIS</h2>
<pre><code>durdraw [-h] [-p PLAY [PLAY ...]] [--startup | -w | -x TIMES] [--256color | --16color] [-b] [-W WIDTH] [-H HEIGHT] [-m] [--nomouse] [--cursor CURSOR] [--notheme] [--theme THEME] [--cp437] [--export-ansi] [-u UNDOSIZE] [-V] [filename]</code></pre><h2>DESCRIPTION</h2>
<p>Durdraw is an ASCII, ANSI and Unicode art editor for UNIX-like systems (Linux, macOS, etc). It runs in modern Utf-8 terminals and supports frame-based animation, custom themes, 256 and 16 color modes, terminal mouse input, DOS ANSI art viewing, CP437 and Unicode mixing and conversion, HTML output, mIRC color output, and other interesting features.</p>
<p>Durdraw is heavily inspired by classic ANSI editing software for MS-DOS and Windows, such as TheDraw, Aciddraw and Pablodraw, but with a modern Unix twist.</p> <h3>positional arguments:</h3>
<dl> 
<dt>filename</dt> 
<dd>.dur or ascii file to load</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-p</b> PLAY [PLAY ...], <b>--play</b> PLAY [PLAY ...]</dt> 
<dd>Just play .dur file or files, then exit</dd> 
<dt><b>--startup</b></dt> 
<dd>Show startup screen</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>Pause at startup screen</dd> 
<dt><b>-x</b> TIMES, <b>--times</b> TIMES</dt> 
<dd>Play X number of times (requires <b>-p</b>)</dd> 
<dt><b>--256color</b></dt> 
<dd>Try 256 color mode</dd> 
<dt><b>--16color</b></dt> 
<dd>Try 16 color mode</dd> 
<dt><b>-b</b>, <b>--blackbg</b></dt> 
<dd>Use a black background color instead of terminal default</dd> 
<dt><b>-W</b> WIDTH, <b>--width</b> WIDTH</dt> 
<dd>Set canvas width</dd> 
<dt><b>-H</b> HEIGHT, <b>--height</b> HEIGHT</dt> 
<dd>Set canvas height</dd> 
<dt><b>-m</b>, <b>--max</b></dt> 
<dd>Maximum canvas size for terminal (overrides <b>-W</b> and <b>-H</b>)</dd> 
<dt><b>--nomouse</b></dt> 
<dd>Disable mouse support</dd> 
<dt><b>--cursor</b> CURSOR</dt> 
<dd>Cursor mode (block, underscore, or pipe)</dd> 
<dt><b>--notheme</b></dt> 
<dd>Disable theme support (use default theme)</dd> 
<dt><b>--theme</b> THEME</dt> 
<dd>Load a custom theme file</dd> 
<dt><b>--cp437</b></dt> 
<dd>Display extended characters on the screen using Code Page 437 (IBM-PC/MS-DOS) encoding instead of Utf-8. (Requires CP437 capable terminal and font) (beta)</dd> 
<dt><b>--export-ansi</b></dt> 
<dd>Export loaded art to an .ansi file and exit</dd> 
<dt><b>-u</b> UNDOSIZE, <b>--undosize</b> UNDOSIZE</dt> 
<dd>Set the number of undo history states - default is 100. More requires more RAM, less saves RAM.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version number and exit</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>durfetch,</b> <b>durview</b></p> <h2>AUTHOR</h2>
<p>Durdraw is primarily written by Sam Foster &lt;samfoster@gmail.com&gt;. For a full list of contributors, please see the Github page: https://github.com/cmang/durdraw</p>
