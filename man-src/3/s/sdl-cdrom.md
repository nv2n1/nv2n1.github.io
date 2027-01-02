---
title: "SDL::CDROM(3)"
name: "sdl-cdrom"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-cdrom/"
description: "SDL::CDROM – SDL Bindings for the CDROM device"
---

<p>SDL::CDROM -- SDL Bindings for the CDROM device</p> <h2>CATEGORY</h2>
<p>Core, CDROM</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL ':init';
 use SDL::CDROM;
 
 SDL::init(SDL_INIT_CDROM);
 
 print SDL::CDROM::num_drives();
 
 print SDL::CDROM::name(0);
 
 SDL::quit();</code></pre><h2>METHODS</h2> <h3>num_drives</h3>
<pre> my $drives = SDL::CDROM::num_drives();
</pre>
<p>Returns number of drives available on the system</p> <h3>name</h3>
<pre> my $drive_name = SDL::CDROM::name($drive_num);
</pre>
<p>Returns human readable name for CDROM device</p>
<p>Examples:</p>
<ul> <li>'/dev/cdrom'</li> <li>'E:'</li> <li>'/dev/disk/ide/1/master'</li>
</ul> <h2>See Also</h2>
<p>SDL::CD, SDL::CDTrack</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
