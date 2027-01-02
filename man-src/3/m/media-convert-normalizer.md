---
title: "Media::Convert::Normalizer(3)"
name: "media-convert-normalizer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-normalizer/"
description: "Media::Convert::Normalizer – normalize the audio of an asset."
---

<p>Media::Convert::Normalizer – normalize the audio of an asset.</p> <h2>SYNOPSIS</h2>
<pre><code>  Media::Convert::Normalizer-&gt;new(input =&gt; Media::Convert::Asset-&gt;new(...), output =&gt; Media::Convert::Asset-&gt;new(...))-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Media::Convert::Normalizer&quot; is a class to normalize the audio of a given Media::Convert::Asset asset, using ffmpeg by default.</p> <h2>ATTRIBUTES</h2>
<p>The following attributes are supported by Media::Convert::Normalizer.</p> <h3>input</h3>
<p>An Media::Convert::Asset object for which the audio should be normalized.</p>
<p>Required.</p> <h3>output</h3>
<p>An Media::Convert::Asset object that the normalized audio will be written to, together with the copied video from the input file (if any).</p>
<p>Required. Must point to a .mkv file.</p> <h3>impl</h3>
<p>The normalizer implementation to use. Defaults to &quot;ffmpeg&quot;. Valid options: any subclass of this module, assumes it is in the &quot;Media::Convert::Normalizer::&quot; namespace.</p> <h2>METHODS</h2> <h3>run</h3>
<p>Performs the normalization.</p>
