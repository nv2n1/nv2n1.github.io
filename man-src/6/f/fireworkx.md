---
title: "fireworkx(6)"
name: "fireworkx"
section: "6"
letter: "f"
url: "/docs/linux/man/6-fireworkx/"
description: "fireworkx – pyrotechnic explosions eye-candy."
---

<p>fireworkx – pyrotechnic explosions eye-candy.</p> <h2>SYNOPSIS</h2>
<pre><code>fireworkx [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--verbose] [--noflash] [--shoot] [--delay number] [--maxlife number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Animates explosions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--noflash</b></dt> 
<dd>Turn off light flash effect. (Runs faster)</dd> 
<dt><b>--shoot</b></dt> 
<dd>Fire shells up using mortar.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Delay between frames. In microseconds. (Default: 10000)</dd> 
<dt><b>--maxlife <i>number</i></b></dt> 
<dd>Maximum decay period for an explosion. (Range: 0-100)</dd> 
<dt><b>--verbose</b></dt> 
<dd>For scientific research purposes only..!</dd> 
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
<p>Copyright © 1999-2013 by Rony B Chandran. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Written by Rony B Chandran &lt;ronybc@gmail.com&gt; https://www.ronybc.com/ <br/> Additional programming and support: <br/> Rugmini R Chandran &lt;rugmini@ronybc.com&gt; <br/> Renuka S &lt;renuka@ronybc.com&gt; <br/> Jean-Pierre Demailly &lt;Jean-Pierre.Demailly@ujf-grenoble.fr&gt; <br/> Nicholas Miell &lt;nmiell@gmail.com&gt;</p>
