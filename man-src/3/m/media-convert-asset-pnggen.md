---
title: "Media::Convert::Asset::PNGGen(3)"
name: "media-convert-asset-pnggen"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-asset-pnggen/"
description: "Media::Convert::Asset::PNGGen – Generate a video from a (list of) PNG files"
---

<p>Media::Convert::Asset::PNGGen – Generate a video from a (list of) PNG files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Media::Convert::Asset;
  use Media::Convert::Asset::PNGGen;
  use Media::Convert::Pipe;
  my $input = Media::Convert::Asset::PNGGen-&gt;new(url =&gt; $input_png_filename);
  my $output = Media::Convert::Asset-&gt;new(url =&gt; $output_filename);
  Media::Convert::Pipe-&gt;new(inputs =&gt; [$input], output =&gt; $output)-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This module uses the lavfi (the &quot;libavfilter input virtual device&quot;, you figure out how that matches the abbreviation) functionality in ffmpeg to convert an image file into a video.</p>
<p>It will automatically match the input framerate to the output framerate; this means that the framerate on the output file <i>must</i> be set, either through a profile or by setting it explicitly.</p> <h2>ATTRIBUTES</h2> <h3>audio_channels</h3>
<p>The option to give to the &quot;channel_layout&quot; attribute of the &quot;anullsrc&quot; audio source. Defaults to &quot;mono&quot;.</p> <h3>loop</h3>
<p>If truthy, loops over the PNG files given. Useful if there is only one PNG file, but then a video length for the output file should be given. If falsy, stops after all the input files are processed.</p>
<p>Defaults to true.</p> <h2>BUGS</h2>
<p>This module does not work correctly with Media::Convert::Map. If you need to create a map, first generate a video with this file and then initialize a regular Media::Convert::Asset object with it.</p>
