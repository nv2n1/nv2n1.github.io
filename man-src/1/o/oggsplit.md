---
title: "oggsplit(1)"
name: "oggsplit"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggsplit/"
description: "oggSplit – demultiplexes ogv files"
---

<p>oggSplit – demultiplexes ogv files</p> <h2>SYNOPSIS</h2>
<pre><code>oggSplit file.ogv</code></pre><h2>DESCRIPTION</h2>
<p><b>oggSplit</b> demultiplexes a multiplexed ogg file into several files with one stream each.</p>
<p>An ogg video file (with extension .ogv) usually consist of an audio and a video stream. The command line tool oggSplit disjoins these streams into separate files. This is also often called demultiplexing.</p>
<p>After that you have all embedded files of this input file with the following naming:</p>
<p><i>theora_&lt;ID&gt;.ogv:</i> This is the video stream encoded with the theora codec. The &lt;ID&gt; is the stream ID that is created by the encoder to uniquely identify this stream.</p>
<p><i>vorbis_&lt;ID&gt;.oga:</i> This is the audio stream encoded with the vorbis codec. The &lt;ID&gt; is the stream ID that is created by the encoder to uniquely identify this stream.</p>
<p><i>unknown_&lt;ID&gt;.ogv:</i> This is an unknown stream, that could not be interpreted. The &lt;ID&gt; is the stream ID that is created by the encoder to uniquely identify this stream.</p>
<p>All files are fully playable with your favoured video or audio player (except the streams, that are uninterpreted).</p>
 <h2>AUTHOR</h2>
<p>Joern Seger &lt;yorn at gmx dot net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggcut/">oggCut</a></b>(1), <b><a href="/docs/linux/man/1-oggcat/">oggCat</a></b>(1), <b><a href="/docs/linux/man/1-oggjoin/">oggJoin</a></b>(1), <b>oggTranscode</b>(1), <b><a href="/docs/linux/man/1-oggslideshow/">oggSlideshow</a></b>(1), <b><a href="/docs/linux/man/1-oggthumb/">oggThumb</a></b>(1), <b><a href="/docs/linux/man/1-oggsilence/">oggSilence</a></b>(1)</p>
