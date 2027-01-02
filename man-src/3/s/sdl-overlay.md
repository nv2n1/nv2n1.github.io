---
title: "SDL::Overlay(3)"
name: "sdl-overlay"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-overlay/"
description: "SDL::Overlay – YUV Video overlay"
---

<p>SDL::Overlay – YUV Video overlay</p> <h3>CATEGORY</h3>
<p>Core, Video, Structure</p> <h2>SYNOPSIS</h2>
<p>First import the following modules to get access to constants and functions needed for overlay.</p><pre><code>   use SDL;
   use SDL::Video;
   use SDL::Overlay;</code></pre><p>Init the video subsystem.</p><pre><code>   SDL::Init(SDL_INIT_VIDEO);</code></pre><p>Create a display to use.</p><pre><code>   my $display = SDL::Video::set_video_mode(640, 480, 32, SDL_SWSURFACE);</code></pre><p>Create and attach the display to a new overlay</p><pre><code>   my $overlay = SDL::Overlay-&gt;new( 100, 100, SDL_YV12_OVERLAY, $display);</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;SDL_Overlay&quot; allows for video rendering on an &quot;SDL_Surface&quot; which is a display.</p>
<p>The term 'overlay' is a misnomer since, unless the overlay is created in hardware, the contents for the display surface underneath the area where the overlay is shown will be overwritten when the overlay is displayed.</p> <h2>METHODS</h2> <h3>new ( $width, $height, $YUV_flag, $display)</h3>
<p>The constructor creates a SDL::Overlay of the specified width, height and format (see &quot;YUV_Flags&quot; list below of available formats), for the provided display.</p>
<p>Note the 'display' argument needs to actually be the surface created by &quot;SDL::Video::SetVideoMode&quot; otherwise this function will segfault.</p>

<pre>   my $overlay = SDL::Overlay-&gt;new( $width, $height, $YUV_flag, $display );
</pre>
<p><i>YUV_Flags</i></p>
<p>More information on YUV formats can be found at &lt;http://www.fourcc.org/indexyuv.htm&gt; .</p>
<ul> <li>SDL_YV12_OVERLAY 0x32315659 /* Planar mode: Y + V + U */</li> <li>SDL_IYUV_OVERLAY 0x56555949 /* Planar mode: Y + U + V */</li> <li>SDL_YUY2_OVERLAY 0x32595559 /* Packed mode: Y0+U0+Y1+V0 */</li> <li>SDL_UYVY_OVERLAY 0x59565955 /* Packed mode: U0+Y0+V0+Y1 */</li> <li>SDL_YVYU_OVERLAY 0x55595659 /* Packed mode: Y0+V0+Y1+U0 */</li>
</ul> <h3>format</h3>
<p>Overlay format (see YUV_Flags)</p> <h3>w, h</h3>
<p>Width and height of overlay</p> <h3>planes</h3>
<p>Number of planes in the overlay. Usually either 1 or 3</p> <h3>pitches</h3>
<p>An array of pitches, one for each plane. Pitch is the length of a row in bytes.</p> <h3>pixels</h3>
<p>As of release 2.3 direct right to overlay is disable.</p>
<p>An array of pointers to the data of each plane. The overlay should be locked before these pointers are used.</p>
<p>see SDL::Video::lock_YUV_overlay, SDL::Video::unload_YUV_overlay</p> <h3>hw_overlay</h3>
<p>This will be set to 1 if the overlay is hardware accelerated.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
