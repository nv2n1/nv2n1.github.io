---
title: "pong(6)"
name: "pong"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pong/"
description: "pong – Pong Home Video Game Emulator"
---

<p>pong – Pong Home Video Game Emulator</p> <h2>SYNOPSIS</h2>
<pre><code>pong [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--clock float] [--noise] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pong</i> program simulates an ancient Pong home video game, as well as various artifacts from displaying it on a color TV set.</p> <h2>OPTIONS</h2>
<p><i>pong</i> accepts the following options:</p>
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
<dt><b>--clock</b></dt> 
<dd>The score of the game will be the current time.</dd> 
<dt><b>--noise <i>float</i></b></dt> 
<dd>How noisy the video signal should be (between 0.0 and 4.0 or so).</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd> 
<dt><b>(-p1 | --p2) <i>mode</i></b></dt> 
<dd>Set a player to either <i>ai</i>, <i>mouse</i>, <i>tablet</i>, <i>kbleft</i> (for W and S), or <i>kbright</i> (or just <i>kb</i>, for arrow keys).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>X RESOURCES</h2>
<p>Notable X resources supported include the following which correspond to standard TV controls: <b>analogTVTint</b>, <b>analogTVColor</b>, <b>analogTVBrightness</b>, and <b>analogTVContrast</b>. They range from 0 to 100, except for tint which is an angle between -180 and +180.</p> <h2>TRADEMARKS</h2>
<p>Pong may be a trademark.</p>
 <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>xanalogtv</b>(6x), <b>apple2</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>2003 by Jeremy English. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Original Pong program by Jeremy English &lt;jenglish@myself.com&gt;. Scoring and television emulation by Trevor Blackwell &lt;tlb@tlb.org&gt;.</p>
