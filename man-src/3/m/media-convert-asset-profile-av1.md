---
title: "Media::Convert::Asset::Profile::av1(3)"
name: "media-convert-asset-profile-av1"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-asset-profile-av1/"
description: "Media::Convert::Asset::Profile::av1 – Create an av1/vorbis video"
---

<p>Media::Convert::Asset::Profile::av1 – Create an av1/vorbis video</p> <h2>SYNOPSIS</h2>
<pre><code>  use Media::Convert::Asset;
  use Media::Convert::Asset::ProfileFactory
  use Media::Convert::Pipe;
  my $input = Media::Convert::Asset-&gt;new(url =&gt; $input_filename);
  my $profile = Media::Convert::Asset::ProfileFactory-&gt;create("av1", $input);
  my $output = Media::Convert::Asset-&gt;new(url =&gt; "$output_basename." . $profile-&gt;exten, reference =&gt; $profile);
  Media::Convert::Pipe-&gt;new(inputs =&gt; [$input], output =&gt; $output)-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;av1&quot; profile re-encodes the input video into AV1 with Vorbis audio.</p>
