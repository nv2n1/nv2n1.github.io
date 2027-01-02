---
title: "sndfile-generate-chirp(1)"
name: "sndfile-generate-chirp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndfile-generate-chirp/"
description: "sndfile-generate-chirp – generate a sound file containing a chirp"
---

<p>sndfile-generate-chirp – generate a sound file containing a chirp</p> <h2>SYNOPSIS</h2>
<pre><code>sndfile-generate-chirp [options] &lt;sample rate&gt; &lt;length in seconds&gt; &lt;sound file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>sndfile-generate-chirp generates a sound file containing a sine wave that sweeps from a low starting frequency to a higher ending frequency (ie a chirp). The file is written using libsndfile (http://www.mega-nerd.com/libsndfile/).</p>
<p>The parameters allows the start and end sine wave frequencies to be set as well as specifying the shape of the sweep (ie linear, quadratic or logarithmic). Run &quot;sndfile-generate-chirp --help&quot; for more information.</p>
<p>The format of the output file is determined by the filename extension of the output file.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Erik de Castro Lopo &lt;erikd@mega-nerd.com&gt;.</p>
