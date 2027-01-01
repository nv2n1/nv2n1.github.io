---
title: "fbxine(1)"
name: "fbxine"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fbxine/"
description: "fbxine – fbxine is a frame buffer interface for the xine library."
---

<p>fbxine – fbxine is a frame buffer interface for the xine library.</p> <h2>SYNOPSIS</h2>
<pre><code>fbxine [options] &lt;MRL&gt; ...</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display version.</dd> 
<dt><b>--verbose</b> [=level]</dt> 
<dd>Set verbosity level. Default is 1.</dd> 
<dt><b>-V</b>, <b>--video-driver</b> &lt;drv&gt;</dt> 
<dd>Select video driver: 'vdpau' 'aadxr3' 'dxr3' 'vaapi' 'xv' 'XDirectFB' 'opengl2' 'DirectFB' 'raw' 'opengl' 'aa' 'caca' 'xshm' 'xxmc' 'none' 'sdl' 'fb' 'xvmc'</dd> 
<dt><b>-A</b>, <b>--audio-driver</b> &lt;drv&gt;</dt> 
<dd>Select audio driver: 'pulseaudio' 'alsa' 'oss' 'jack' 'file' 'none'</dd> 
<dt><b>-a</b>, <b>--audio-channel</b> &lt;number&gt;</dt> 
<dd>Select audio channel.</dd> 
<dt><b>-L</b>, <b>--no-lirc</b></dt> 
<dd>Turn off LIRC support.</dd> 
<dt><b>-D</b>, <b>--deinterlace</b></dt> 
<dd>Deinterlace video output. One or more post plugin can be specified, with optional parameters. Syntax is the same as <b>--post</b> option.</dd> 
<dt><b>--stdctl</b></dt> 
<dd>Turn on controlling xine over STDIN.</dd> 
<dt><b>--post</b> &lt;plugin&gt;[:parameter=value][,...]</dt> 
<dd>Load a post plugin. Parameters are comma separated. This option can be used more than one time.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debug messages.</dd>
</dl> <h3>Examples of valid MRL:s (media resource locators):</h3>
<dl> 
<dt>File:</dt> 
<dd>'path/foo.vob' '/path/foo.vob' 'file://path/foo.vob' 'fifo://[[mpeg1|mpeg2]:/]path/foo' 'stdin://[mpeg1|mpeg2]' or '-' (mpeg2 only)</dd> 
<dt>DVD:</dt> 
<dd>'dvd://VTS_01_2.VOB'</dd> 
<dt>VCD:</dt> 
<dd>'vcd://&lt;track number&gt;'</dd>
</dl>
<p>fbxine 0.99.13hg is a frame buffer interface for the xine library. Built with xine library 1.2.12. Found xine library version: 1.2.12.</p>
