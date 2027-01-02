---
title: "anemone(6)"
name: "anemone"
section: "6"
letter: "a"
url: "/docs/linux/man/6-anemone/"
description: "anemone – wiggling tentacles."
---

<p>anemone – wiggling tentacles.</p> <h2>SYNOPSIS</h2>
<pre><code>anemone [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--arms number] [--finpoints number] [--width number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Wiggling tentacles.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 40000 (0.04 seconds.).</dd> 
<dt><b>--arms <i>number</i></b></dt> 
<dd>Arms. 2 - 500. Default: 128.</dd> 
<dt><b>--finpoints <i>number</i></b></dt> 
<dd>Tentacles. 3 - 200. Default: 64.</dd> 
<dt><b>--withdraw <i>number</i></b></dt> 
<dd>Frequency that the arms withdraw. Arms withdraw on randomly generated values between 1 and 11; this value determines the maximum value of that range. So 100 spends a lot of time withdrawn, while 1000,000 tends not to withdraw at all. Default: 1200.</dd> 
<dt><b>--turnspeed <i>number</i></b></dt> 
<dd>How fast it turns. At zero, not at all, all they way up to thousands which are very fast indeed. Default: 50.</dd> 
<dt><b>--width <i>number</i></b></dt> 
<dd>Thickness. 1 - 10. Default: 2.</dd> 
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
<p>Copyright © 2002 by Gabriel Finch. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Gabriel Finch.</p>
