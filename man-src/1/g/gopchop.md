---
title: "gopchop(1)"
name: "gopchop"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gopchop/"
description: "gopchop – Fast, lossless cuts-only editor for MPEG2 video files"
---

<p>gopchop – Fast, lossless cuts-only editor for MPEG2 video files</p> <h2>SYNOPSIS</h2>
<pre><code>gopchop [ options ] [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gopchop</b> cuts and merges MPEG2 video streams. <b>gopchop</b> uses a method to cut streams that does not require re-encoding, and therefore is fast and not prone to the artifacts and degradation of quality inherent in re-encoding. However, cuts are limited to I-frames or group-of-picture (GOP) boundaries. These frames occur frequently enough, and often times at scene transitions, so that <b>gopchop</b>'s method is adequate for many applications.</p>
<p>The typical use is manually editing commercials out of recorded television programs.</p>
<p>Another application is splitting .VOB files from dual-layer DVD rips so that the content can be re-authored such that each half will fit on one single-layer DVD recordable.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Help.</dd> 
<dt><b>-p, --pipe </b><i>CMD</i><b></b></dt> 
<dd>Use external command for output. Recommended: 'mplayer -nocache -novm -'</dd> 
<dt><b>-v, --vo </b><i>DRIVER</i><b></b></dt> 
<dd>Choose internal output driver. Use 'help' as <i>DRIVER</i> for a list.</dd> 
<dt><b>-s, --states</b></dt> 
<dd>Show libmpeg2 decoding states during display. Used mostly for debugging.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display which version of GOPchop is installed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kees Cook, &lt;kees@outflux.net&gt;</p> <h2>SEE ALSO</h2>
<p>gtkspu(1), mpegcat(1)</p>
