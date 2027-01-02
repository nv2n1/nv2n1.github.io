---
title: "barcode(6)"
name: "barcode"
section: "6"
letter: "b"
url: "/docs/linux/man/6-barcode/"
description: "barcode – draws a random sequence of barcodes for the products you enjoy"
---

<p>barcode – draws a random sequence of barcodes for the products you enjoy</p> <h2>SYNOPSIS</h2>
<pre><code>barcode [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--clock] [--clock24] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This draws a random sequence of colorful barcodes scrolling across your screen.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 10000 (0.02 seconds.).</dd> 
<dt><b>--clock</b></dt> 
<dd>Instead of drawing a stream of barcodes, draw a barcode-based digital clock.</dd> 
<dt><b>--clock24</b></dt> 
<dd>Same as <i>--clock</i>, but display 24-hour time instead of 12-hour time.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 by Dan Bornstein. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Dan Bornstein &lt;danfuzz@milk.com&gt;</p>
