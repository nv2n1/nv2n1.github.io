---
title: "Media::Convert::Normalizer::Ffmpeg(3)"
name: "media-convert-normalizer-ffmpeg"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-normalizer-ffmpeg/"
description: "Media::Convert::Normalizer::Ffmpeg – normalize the audio of a video asset using the ffmpeg 'loudnorm' filter"
---

<p>Media::Convert::Normalizer::Ffmpeg – normalize the audio of a video asset using the ffmpeg 'loudnorm' filter</p> <h2>SYNOPSIS</h2>
<pre><code>  Media::Convert::Normalizer::Ffmpeg-&gt;new(input =&gt; Media::Convert::Asset-&gt;new(...), output =&gt; Media::Convert::Asset-&gt;new(...))-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Media::Convert::Normalizer&quot; is a class to normalize the audio of a given &quot;Media::Convert::Asset&quot;. This class is an implementation of the API using the ffmpeg &quot;loudnorm&quot; filter.</p> <h2>ATTRIBUTES</h2>
<p>&quot;Media::Convert::Normalizer::Ffmpeg&quot; supports all the attributes of Media::Convert::Normalizer</p> <h2>METHODS</h2> <h3>run</h3>
<p>Performs the normalization</p>
