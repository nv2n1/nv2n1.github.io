---
title: "munch(6)"
name: "munch"
section: "6"
letter: "m"
url: "/docs/linux/man/6-munch/"
description: "munch – munching squares"
---

<p>munch – munching squares</p> <h2>SYNOPSIS</h2>
<pre><code>munch [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--delay usecs] [--xor] [--noxor] [--clear number] [--simul number] [--classic | --mismunch | --random] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>munch</i> program performs the munching squares hack. It picks square size, position, and gravity randomly. It also displays a creatively broken misimplementation of the classic algorithm.</p>
<p>The munching squares hack consists of drawing Y = X XOR T for a range of X and T over and over until all the possible combinations of X and T have come up. It was reportedly discovered by Jackson Wright in 1962 and took 5 instructions of PDP-6 code.</p> <h2>OPTIONS</h2>
<p><i>munch</i> accepts the following options:</p>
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
<dt><b>--delay <i>usecs</i></b></dt> 
<dd>The delay between steps of the animation, in microseconds. Default: 2500.</dd> 
<dt><b>--xor</b></dt> 
<dd>Use the XOR drawing function. This is the default.</dd> 
<dt><b>--no-xor</b></dt> 
<dd>Don't use the XOR drawing function.</dd> 
<dt><b>--clear <i>number</i></b></dt> 
<dd>Number of squares to misdraw before clearing the display. Default: 65.</dd> 
<dt><b>--simul <i>number</i></b></dt> 
<dd>Number of squares to misdraw simultaneously. Default: 5.</dd> 
<dt><b>--classic</b></dt> 
<dd>Draw classic munching squares only.</dd> 
<dt><b>--mismunch</b></dt> 
<dd>Draw &quot;mismunch&quot; only.</dd> 
<dt><b>--random</b></dt> 
<dd>Do one or the other.</dd> 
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
</dl> <h2>HISTORY</h2>
<p><b>HAKMEM: MIT AI Memo 239, Feb. 29, 1972.</b> Beeler, M., Gosper, R.W., and Schroeppel, R.</p>
<p>&quot;Unless otherwise stated, all computer programs are in PDP-6/10 assembly language.&quot;</p> <h3>ITEM 146: MUNCHING SQUARES</h3>
<p>Another simple display program. It is thought that this was discovered by Jackson Wright on the RLE PDP-1 circa 1962.</p>
<pre>	DATAI 2
	ADDB 1,2
	ROTC 2,-22
	XOR 1,2
	JRST .-4

</pre>
<p>2=X, 3=Y. Try things like 1001002 in data switches. This also does interesting things with operations other than XOR, and rotations other than -22. (Try IOR; AND; TSC; FADR; FDV(!); ROT -14, -9, -20, ...)</p> <h3>ITEM 147 (Schroeppel):</h3>
<p>Munching squares is just views of the graph Y = X XOR T for consecutive values of T = time.</p> <h3>ITEM 148 (Cohen, Beeler):</h3>
<p>A modification to munching squares which reveals them in frozen states through opening and closing curtains: insert FADR 2,1 before the XOR. Try data switches =</p>
<pre>	4000,,4    1000,,2002    2000,,4    0,,1002

</pre>
<p>(Notation: &lt;left half&gt;,,&lt;right half&gt;)</p>
<p>Also try the FADR after the XOR, switches = 1001,,1.</p> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <br/> https://www.inwap.com/pdp10/hbaker/hakmem/hakmem.html</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997 Tim Show alter. <br/> Copyright © 2004 Steven Hazel. <br/> Copyright © 1992-2008 Jamie Zawinski.</p>
<p>Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p>
