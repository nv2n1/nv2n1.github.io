---
title: "cloudlife(6)"
name: "cloudlife"
section: "6"
letter: "c"
url: "/docs/linux/man/6-cloudlife/"
description: "cloudlife – a cellular automaton based on Conway's Life"
---

<p>cloudlife – a cellular automaton based on Conway's Life</p> <h2>SYNOPSIS</h2>
<p>cloudlife [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--ncolors integer] [--cycle-delay microseconds] [--cycle-colors integer][--cell-size integer] [--initial-density integer] [--max-age integer]</p><p>[--fps]</p><h2>DESCRIPTION</h2>
<p>The <i>cloudlife</i> program draws a cellular automaton based on Conway's Life, except that cells have a maximum age, and only one pixel per cell is drawn every tick.</p> <h2>OPTIONS</h2>
<p><i>cloudlife</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--mono</b></dt> 
<dd>If on a color display, pretend we're on a monochrome display.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--cycle-delay <i>integer</i></b></dt> 
<dd>Time in microseconds to sleep between ticks. Default 25000.</dd> 
<dt><b>--cycle-colors <i>integer</i></b></dt> 
<dd>How many ticks should elapse between cycling colors. 0 to disable color cycling. Default 2.</dd> 
<dt><b>--ncolors <i>integer</i></b></dt> 
<dd>How many colors should be used (if possible). Default 64. The colors are chosen randomly.</dd> 
<dt><b>--cell-size <i>integer</i></b></dt> 
<dd>Size of each cell, in powers of 2. Default 3 (8-pixel cells).</dd> 
<dt><b>--initial-density <i>integer</i></b></dt> 
<dd>Percentage of cells that are alive at start and when the field is repopulated. Default 30.</dd> 
<dt><b>--max-age <i>integer</i></b></dt> 
<dd>Maximum age for a cell. Default 64.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b><a href="/docs/linux/man/1-xlock/">xlock</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 by Don Marti. Based on examples from the hacks directory of xscreensaver, Copyright (c) 1997, 1998, 2002 Jamie Zawinski &lt;jwz@jwz.org&gt;</p>
<p>This man page based on the man page of sierpinski, Copyright © 1996 by Desmond Daignault.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p> <h2>AUTHOR</h2>
<p>Don Marti &lt;dmarti@zgp.org&gt; 20 May 2003.</p>
