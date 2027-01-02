---
title: "SDL::CD(3)"
name: "sdl-cd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-cd/"
description: "SDL::CD – SDL Bindings for structure SDL_CD"
---

<p>SDL::CD -- SDL Bindings for structure SDL_CD</p> <h2>CATEGORY</h2>
<p>Core, CDROM, Structure</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL;
 use SDL::CDROM;
 use SDL::CD;
 SDL::init(SDL_INIT_CDROM);
 my $drives = SDL::CDROM::num_drives;
 
 if( $drives &gt; 0 )
 {
  my $CD = SDL::CD-&gt;new( 0 );
 
   if($CD)
   {
        ... 
   }
  
 }</code></pre><h2>CONSTANTS</h2>
<p>The constants are exported by default. You can avoid this by doing:</p>

<pre> use SDL::CD ();
</pre>
<p>and access them directly:</p>

<pre> SDL::CD::CD_TRAYEMPTY;
</pre>
<p>or by choosing the export tags below:</p>
<p>Export tag: ':status'</p>

<pre> CD_TRAYEMPTY
 CD_STOPPED
 CD_PLAYING
 CD_PAUSED
 CD_ERROR
</pre>
<p>Export tag: ':defaults'</p>

<pre> CD_FPS
 SDL_MAX_TRACKS
</pre> <h2>METHOD</h2> <h3>new</h3>
<pre> my $CD = SDL::CD-&gt;new($drive)
</pre>
<p>Makes a new SDL::CD object. Returns &quot;undef&quot; if the drive is busy or inaccessible.</p> <h3>status</h3>
<pre> my $status = $CD-&gt;status();
</pre>
<p>Returns the current status of the CD tray</p>
<p>Returns on of the following constants:</p>
<ul> <li>CD_TRAYEMPTY</li> <li>CD_STOPPED</li> <li>CD_PLAYING</li> <li>CD_PAUSED</li> <li>CD_ERROR</li>
</ul> <h3>play_tracks</h3>
<pre> $CD-&gt;play_tracks($start_track, $start_frame, $ntracks, $nframes)
</pre>
<p>Plays the given SDL::CD starting at track $start_track, for $ntracks tracks.</p>
<p>$start_frame is the frame offset, from the beginning of the $start_track, at which to start. $nframes is the frame offset, from the beginning of the last track ($start_track+$ntracks), at which to end playing.</p>
<p><b>play_tracks()</b> should only be called after calling &quot;status&quot; to get information about the CD.</p>
<p><b>Note: Data tracks are ignored.</b></p>
<p>Returns 0, or -1 if there was an error.</p> <h3>play</h3>
<pre> $CD-&gt;play($start, $length);
</pre>
<p>Plays the given SDL::CD , starting a frame $start for $length frames.</p>
<p>Returns 0 on success, -1 on error</p> <h3>pause</h3>
<pre> $CD-&gt;pause();
</pre>
<p>Pauses play on CD</p>
<p>Returns 0 on success, or -1 on an error.</p> <h3>resume</h3>
<pre> $CD-&gt;resume();
</pre>
<p>Returns 0 on success, or -1 on an error.</p> <h3>stop</h3>
<pre> $CD-&gt;stop();
</pre>
<p>Stops play on the CD.</p>
<p>Returns 0 on success, or -1 on an error.</p> <h3>eject</h3>
<pre> $CD-&gt;eject();
</pre>
<p>Ejects the CD.</p>
<p>Returns 0 on success, or -1 on an error.</p> <h3>id</h3>
<pre> $CD-&gt;id();
</pre>
<p>Private drive identifier</p> <h3>num_tracks</h3>
<pre> $CD-&gt;num_tracks();
</pre>
<p>Number of tracks on the CD</p> <h3>cur_track</h3>
<pre> $CD-&gt;cur_track();
</pre>
<p>Current track on the CD;</p> <h3>track</h3>
<pre> my $track =  $CD-&gt;track($number);
</pre>
<p>Retrieves track description of track $number in CD. See SDL::CDTrack.</p> <h3>FRAMES_TO_MSF</h3>
<pre> my ($min, $sec, $fra) = FRAMES_TO_MSF($frames);
</pre>
<p>Conversion functions from frames to Minute/Second/Frames</p> <h3>MSF_TO_FRAMES</h3>
<pre> my $frames = MSF_TO_FRAMES($min, $sec, $fra);
</pre> <h2>SEE ALSO</h2>
<p>SDL::CDROM, SDL::CDTrack</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
