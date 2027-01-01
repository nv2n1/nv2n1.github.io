---
title: "cacaxine(1)"
name: "cacaxine"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cacaxine/"
description: "cacaxine – This is xine (caca ui) - a free video player v0.99.13hg"
---

<p>cacaxine – This is xine (caca ui) - a free video player v0.99.13hg</p> <h2>DESCRIPTION</h2>
<p>usage: cacaxine [cacaxine-options] mrl ... CACAXINE options:</p>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display version.</dd> 
<dt><b>-q</b>, <b>--auto-quit</b></dt> 
<dd>Quit after playing all mrl's.</dd> 
<dt><b>-V</b>, <b>--video-driver</b> &lt;drv&gt;</dt> 
<dd>Select video driver by id. Available drivers: vdpau aadxr3 dxr3 vaapi xv XDirectFB opengl2 DirectFB raw opengl aa caca xshm xxmc none sdl fb xvmc</dd> 
<dt><b>-A</b>, <b>--audio-driver</b> &lt;drv&gt;</dt> 
<dd>Select audio driver by id. Available drivers: pulseaudio alsa oss jack file none</dd> 
<dt><b>-a</b>, <b>--audio-channel</b> &lt;#&gt;</dt> 
<dd>Select audio channel '#'.</dd> 
<dt><b>-P</b>, <b>--post-plugin</b> &lt;name&gt;</dt> 
<dd>Plugin &lt;name&gt; for video less stream animation: (default is the first).</dd>
<dd>fftgraph fftscope goom oscope tdaudioanalyzer</dd></dl>
<dl> 
<dt><b>-N</b>, <b>--no-post</b></dt> 
<dd>Don't use post effect at all</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Show debug messages.</dd>
</dl> <h3>Examples for valid MRLs (media resource locator):</h3>
<dl> 
<dt>File:</dt> 
<dd>'path/foo.vob' '/path/foo.vob' 'file://path/foo.vob' 'fifo://[[mpeg1|mpeg2]:/]path/foo' 'stdin://[mpeg1|mpeg2]' or '-' (mpeg2 only)</dd> 
<dt>DVD:</dt> 
<dd>'dvd://VTS_01_2.VOB'</dd> 
<dt>VCD:</dt> 
<dd>'vcd://&lt;track number&gt;'</dd>
</dl>
<p>(c) 2000-2019 The xine Team.</p>
