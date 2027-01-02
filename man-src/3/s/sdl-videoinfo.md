---
title: "SDL::VideoInfo(3)"
name: "sdl-videoinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-videoinfo/"
description: "SDL::VideoInfo – Video Target Information"
---

<p>SDL::VideoInfo – Video Target Information</p> <h3>CATEGORY</h3>
<p>Core, Video, Structure</p> <h2>SYNOPSIS</h2>
<pre><code>        my $video_info = SDL::Video::get_video_info();</code></pre><p>VideoInfo is only accessible "SDL::Video::get_video_info". This module only provides getters to the struct "SDL_VideoInfo".</p><h2>DESCRIPTION</h2>
<p>This object is a read-only structure and is returned by &quot;SDL::Video::get_video_info&quot;. It contains information on either the best available mode if called before &quot;SDL::Video::set_video_mode&quot; or the current video mode if called after &quot;SDL::Video::set_video_mode&quot;.</p> <h2>METHODS</h2> <h3>hw_available</h3>
<pre>        $video_info-&gt;hw_available() # 1 if Hardware Accelerated Surfaces available
</pre>
<p>Is it possible to create hardware surfaces ?</p> <h3>wm_available</h3>
<pre>        $video_info-&gt;wm_available() # 1 if Window Manager available
</pre>
<p>Is there a window manager available ?</p> <h3>blit_hw</h3>
<pre>        $video_info-&gt;blit_hw()
</pre>
<p>Are hardware to hardware blits accelerated ?</p> <h3>blit_hw_CC</h3>
<pre>        $video_info-&gt;blit_hw_CC()
</pre>
<p>Are hardware to hardware colorkey blits accelerated ?</p> <h3>blit_hw_A</h3>
<pre>        $video_info-&gt;blit_hw_A()
</pre>
<p>Are hardware to hardware alpha blits accelerated ?</p> <h3>blit_sw</h3>
<pre>        $video_info-&gt;blit_sw()
</pre>
<p>Are software to hardware blits accelerated ?</p> <h3>blit_sw_CC</h3>
<pre>        $video_info-&gt;blit_sw_CC()
</pre>
<p>Are software to hardware colorkey blits accelerated ?</p> <h3>blit_sw_A</h3>
<pre>        $video_info-&gt;blit_sw_A()
</pre>
<p>Are software to hardware alpha blits accelerated ?</p> <h3>blit_fill</h3>
<pre>        $video_info-&gt;blit_fill()
</pre>
<p>Are color fills accelerated ?</p> <h3>video_mem</h3>
<pre>        my $video_mem = $video_info-&gt;video_mem();
</pre>
<p>Total amount of video memory in Kilobytes, should be accessed only if hw_available == 1, otherwise it is equal to 0</p> <h3>vfmt</h3>
<pre>        my $vd_pixel_format = $video_info-&gt;vfmt();
</pre>
<p>&quot;SDL::PixelFormat&quot; of the video device</p> <h3>current_w, current_h</h3>
<pre>        $video_info-&gt;current_w();
        $video_info-&gt;current_h();
</pre>
<p>Width and height of the current video mode, or of the desktop mode if &quot;SDL_GetVideoInfo&quot; was called before &quot;SDL::Video::set_video_mode&quot; (available since SDL 1.2.10)</p> <h2>SEE ALSO</h2>
<p>SDL::Video, SDL::PixelFormat</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
