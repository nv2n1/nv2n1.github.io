---
title: "Media::Convert::Normalizer::Bs1770gain(3)"
name: "media-convert-normalizer-bs1770gain"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-normalizer-bs1770gain/"
description: "Media::Convert::Normalizer::Bs1770gain – normalize the audio of a video asset using bs1770gain"
---

<p>Media::Convert::Normalizer::Bs1770gain – normalize the audio of a video asset using bs1770gain</p> <h2>SYNOPSIS</h2>
<pre><code>  Media::Convert::Normalizer::Bs1770gain-&gt;new(input =&gt; Media::Convert::Asset-&gt;new(...), output =&gt; Media::Convert::Asset-&gt;new(...))-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Media::Convert::Normalizer::Bs1770gain&quot; is a class to normalize the audio of a given Media::Convert::Asset asset using bs1770gain.</p> <h2>ATTRIBUTES</h2>
<p>&quot;Media::Convert::Normalizer::Bs1770gain&quot; supports all the attributes of Media::Convert::Normalizer, plus the following extra options:</p> <h3>tempdir</h3>
<p>The directory in which to write temporary files.</p> <h2>METHODS</h2> <h3>run</h3>
<p>Performs the normalization.</p>
