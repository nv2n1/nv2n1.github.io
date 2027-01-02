---
title: "Media::Convert::Asset::Concat(3)"
name: "media-convert-asset-concat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-asset-concat/"
description: "Media::Convert::Asset::Concat – a Media::Convert::Asset made up of multiple assets"
---

<p>Media::Convert::Asset::Concat – a Media::Convert::Asset made up of multiple assets</p> <h2>SYNOPSIS</h2>
<pre><code>  use Media::Convert::Asset;
  use Media::Convert::Asset::Concat;
  use Media::Convert::Pipe;
  my $file1 = Media::Convert::Asset-&gt;new(url =&gt; $input_file_1);
  my $file2 = Media::Convert::Asset-&gt;new(url =&gt; $input_file_2);
  my $input = Media::Convert::Asset::Concat-&gt;new(url =&gt; "/tmp/concat.txt", components =&gt; [$file1, $file2]);
  my $output = Media::Convert::Asset-&gt;new(url =&gt; $output_file);
  Media::Convert::Pipe-&gt;new(inputs =&gt; [$input], output =&gt; $output, vcopy =&gt; 1, acopy =&gt; 1)-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;ffmpeg&quot; command has a &quot;concat&quot; file format, selected with &quot;-f concat&quot;, which is essentially a text file containing a header, followed by a number of URLs to other files.</p>
<p>When &quot;ffmpeg&quot; is asked to read from such a file, it will start reading from the first file, and then move on to the next file when the data from the first file is complete.</p>
<p>In order for this to work well, note that <i>all files must be the same</i> <i>format</i>, to beyond the level that &quot;Media::Convert::Asset&quot; can detect. It is probably not safe to use &quot;Media::Convert::Asset::Concat&quot; except on files that were created from the same recording.</p>
<p>Since the files <i>should</i> be the same, &quot;Media::Convert::Asset::Concat&quot; assumes that they are, and will run &quot;ffprobe&quot; on only the first of its components when requested.</p> <h2>ATTRIBUTES</h2>
<p>&quot;Media::Convert::Asset::Concat&quot; supports all attributes supported by Media::Convert::Asset plus the following:</p> <h3>components</h3>
<p>Should be an array of Media::Convert::Asset objects making up the contents of this asset.</p>
<p>To add more components, the &quot;add_component&quot; handle exists.</p>
