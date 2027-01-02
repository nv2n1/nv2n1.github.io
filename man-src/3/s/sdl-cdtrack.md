---
title: "SDL::CDTrack(3)"
name: "sdl-cdtrack"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-cdtrack/"
description: "SDL::CDTrack – SDL Bindings for structure SDL_CDTrack"
---

<p>SDL::CDTrack -- SDL Bindings for structure SDL_CDTrack</p> <h2>CATEGORY</h2>
<p>Core, CDROM, Structure</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL;
 use SDL::CDROM;
 use SDL::CD ':status';
 use SDL::CDTrack;
 SDL::init( SDL_INIT_CDROM );
 
 my $drives = SDL::CDROM::num_drives(); 
 if( $drives &gt; 0 )
 {
     my $CD = SDL::CD-&gt;new(0); #first drive's CD
 
     if($CD)
     {
         if( $CD-&gt;status != CD_TRAYEMPTY )
         {
             my $track = SDL::CD-&gt;track(0);
         }
     }
 }</code></pre><h2>CONSTANTS</h2>
<p>The constants are exported by default. You can avoid this by doing:</p>

<pre> use SDL::CDTrack ();
</pre>
<p>and access them directly:</p>

<pre> SDL::CDTrack::SDL_AUDIO_TRACK;
</pre>
<p>or by choosing the export tags below:</p>
<p>Export tag: ':type'</p>

<pre> SDL_AUDIO_TRACK
 SDL_DATA_TRACK
</pre> <h2>METHOD</h2> <h3>id</h3>
<pre> $track-&gt;id() # 0-99
</pre>
<p>Track number</p> <h3>type</h3>
<pre> $track-&gt;type() # SDL_AUDIO_TRACK or SDL_DATA_TRACK
</pre>
<p>Type of track</p> <h3>length</h3>
<pre> $track-&gt;length()
</pre>
<p>Length, in frames, of this track</p> <h3>offset</h3>
<pre> $track-&gt;offset()
</pre>
<p>Frame offset to the beginning of this track</p> <h2>SEE ALSO</h2>
<p>SDL::CDROM, SDL::CD</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
