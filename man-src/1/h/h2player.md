---
title: "h2player(1)"
name: "h2player"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h2player/"
description: "h2player – a CLI player for Hydrogen songs."
---

<p>h2player – a CLI player for <b>Hydrogen</b> songs.</p> <h2>SYNOPSIS</h2>
<pre><code>h2player *.h2song</code></pre><h2>DESCRIPTION</h2>
<p><b>h2player</b> can play a song created with <b>Hydrogen</b> without starting its GUI. It does not support any options but can be controlled via keyboard inputs while running.</p>
<p>You start <b>h2player</b> using a particular song file. It will use all its solo/mute settings as well as audio driver and transport settings from your last Hydrogen session. If you do not hear any sounds, make sure you get some when opening the song in plain Hydrogen and hitting play right away.</p>
<p>While running, the application can be controlled using your keyboard. Typing one of the characters below will result in the following actions:</p>
<dl> 
 
<dd><b>b</b> - Rewind to the beginning of the song.</dd> 
 
<dd><b>p</b> - Start playback.</dd> 
 
<dd><b>s</b> - Stop playback.</dd> 
 
<dd><b>q</b> - Quit h2player.</dd> 
 
<dd><b>f</b> - Show the current transport position in frames.</dd>
</dl> <h2>FILES</h2>
<p>For a comprehensive list of files, configuration, and environmental variables, please see the man page of <b>hydrogen</b> itself.</p> <h2>BUGS &amp; FEATURES REQUEST</h2>
<p>If you find any bug or if you would like to propose a new feature, please report it to https://github.com/hydrogen-music/hydrogen/issues</p> <h2>AUTHORS</h2>
<p>The hydrogen development team. See complete list at Hydrogen's &quot;About&quot; Dialog. You can contact them at &lt;hydrogen-devel@lists.sourceforge.net&gt;.</p>
<dl> 
<dt>Subscription to the mailing list can be done here :</dt> 
<dd>http://lists.sourceforge.net/lists/listinfo/hydrogen-devel .</dd>
</dl> <h2>SEE ALSO</h2>
<p>The main graphical application</p>
<p><b>hydrogen</b>(1)</p>
<p>A CLI tool for exporting songs and batch processing drumkits</p>
<p><b>h2cli</b>(1)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p><b>Copyright (C)</b> 2002-2008 Alessandro Cominu <br/> <b>Copyright (C)</b> 2008-2025 The hydrogen development team</p>
<p><b>Hydrogen</b> is free software; you can redistribute it and/or modify it under the terms of the GPL version 2 or later.</p>
