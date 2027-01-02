---
title: "sndfile-spectrogram(1)"
name: "sndfile-spectrogram"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndfile-spectrogram/"
description: "sndfile-spectrogram – generate a spectrogram from an input sound file"
---

<p>sndfile-spectrogram – generate a spectrogram from an input sound file</p> <h2>SYNOPSIS</h2>
<pre><code>sndfile-spectrogram [options] &lt;sound file&gt; &lt;img width&gt; &lt;img height&gt; &lt;png name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>sndfile-spectrogram reads a single channel sound file and generates a spectrogram which is written to a PNG file with specified image height and width.</p>
<p>The optional parameters allow the user to specify the dynamic range of the spectrogram plot and/or to disable the drawing of borders, scales, heat map and title. Run &quot;sndfile-spectrogram --help&quot; for more information.</p>
<p>The input file is read using libsndfile (http://www.mega-nerd.com/libsndfile/), the spectrogram is calculated with the help of libfftw and the spectrogram is rendered and written to the output file using libcairo.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Erik de Castro Lopo &lt;erikd@mega-nerd.com&gt;.</p>
