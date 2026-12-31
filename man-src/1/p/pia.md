---

title: "pia(1)"
name: "pia"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pia/"
description: "pia – play media files"
---

<p>pia – play media files</p> <h2>SYNOPSIS</h2>
<pre><code>pia [ options ] movie</code></pre><h2>DESCRIPTION</h2>
<p><b>pia</b> is a small X11 tool which plays movie files.</p> <h2>OPTIONS</h2>
<p><b>pia</b> understands the usual toolkit options (-geometry + friends). Additional options are:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>display help text</dd> 
<dt><b>-v</b></dt> 
<dd>be verbose.</dd> 
<dt><b>-debug</b></dt> 
<dd>enable debug messages.</dd> 
<dt><b>-dsp &lt;dev&gt;</b></dt> 
<dd>Use OSS device &lt;dev&gt; for sound.</dd> 
<dt><b>-noxv</b></dt> 
<dd>Disable Xvideo extension.</dd> 
<dt><b>-nogl</b></dt> 
<dd>Disable OpenGL.</dd> 
<dt><b>-noaudio</b></dt> 
<dd>Don't play sound.</dd> 
<dt><b>-novideo</b></dt> 
<dd>Don't play video.</dd> 
<dt><b>-slow n</b></dt> 
<dd>Slowdown video playback by factor n. n=2 doubles playback time, ... This also turns off audio playback.</dd>
</dl> <h2>SUPPORTED MOVIE FORMATS</h2>
<p>Main purpose of this utility is to playback movie files recorded by xawtv, motv and streamer. It should be able to playback every AVI or QuickTime movie written by one of the mentioned utilities. Feel free to submit a bug report if this doesn't work for some file.</p> <h3>QuickTime</h3>
<p><b>pia</b> uses libquicktime to decode quicktime movies, thus it should be able to decode and playback all movies with codecs supported by libquicktime.</p> <h3>AVI</h3>
<p>AVI support is very limited. Video: uncompressed RGB data (15 and 24 bpp) and mjpeg is supported. Audio: only uncompressed PCM data works.</p> <h3>WAV</h3>
<p>WAV files are playable too, with the same limitation like AVI audio: only uncompressed PCM data.</p> <h2>AUTHOR</h2>
<p>Gerd Knorr &lt;kraxel@bytesex.org&gt;</p> <h2>COPYRIGHT</h2>
<p>2002 Gerd Knorr</p>
<p>Copyright (C) 2002 Gerd Knorr &lt;kraxel@bytesex.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
