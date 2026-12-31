---
title: "oggsilence(1)"
name: "oggsilence"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggsilence/"
description: "oggSilence – creates a silence period in vorbis format"
---

<p>oggSilence – creates a silence period in vorbis format</p> <h2>SYNOPSIS</h2>
<pre><code>oggSilence [options] outfile.ogg</code></pre><h2>DESCRIPTION</h2>
<p><b>oggSilence</b> creates a vorbis file with a silence duration which length is specified by the -l option.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-l</dt> 
<dd>Duration of the silence in ms. Default: 60000 <p><i>Example: -l 5000</i></p>  </dd> 
<dt>-r</dt> 
<dd>Sample rate of the output file in Hz. Default: 44100 <p><i>Example: -r 16000</i></p>  </dd> 
<dt>-d</dt> 
<dd>Data rate of the silence file in bit/s. Default: 64000 <p><i>Example: -d 64000</i></p>  </dd> 
<dt>-n</dt> 
<dd>Number of output channels. Default: 2 <p><i>Example: -n 2</i></p> </dd>
</dl> <h2>EXAMPLE</h2>
<p><i>oggSilence -d 32000 -r 16000 -n 2 -l 10000 silence.ogg</i></p>
 <h2>AUTHOR</h2>
<p>Joern Seger &lt;yorn at gmx dot net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggcut/">oggCut</a></b>(1), <b><a href="/docs/linux/man/1-oggcat/">oggCat</a></b>(1), <b><a href="/docs/linux/man/1-oggjoin/">oggJoin</a></b>(1), <b><a href="/docs/linux/man/1-oggsplit/">oggSplit</a></b>(1), <b>oggTranscode</b>(1), <b><a href="/docs/linux/man/1-oggslideshow/">oggSlideshow</a></b>(1), <b><a href="/docs/linux/man/1-oggthumb/">oggThumb</a></b>(1)</p>
