---
title: "Media::Convert::Asset::Profile::mp4(3)"
name: "media-convert-asset-profile-mp4"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-asset-profile-mp4/"
description: "Media::Convert::Asset::Profile::mp4 – Create an H.264/AAC video"
---

<p>Media::Convert::Asset::Profile::mp4 – Create an H.264/AAC video</p> <h2>SYNOPSIS</h2>
<pre><code>  use Media::Convert::Asset;
  use Media::Convert::Asset::ProfileFactory
  use Media::Convert::Pipe;
  my $input = Media::Convert::Asset-&gt;new(url =&gt; $input_filename);
  my $profile = Media::Convert::Asset::ProfileFactory-&gt;create("mp4", $input);
  my $output = Media::Convert::Asset-&gt;new(url =&gt; "$output_basename." . $profile-&gt;exten, reference =&gt; $profile);
  Media::Convert::Pipe-&gt;new(inputs =&gt; [$input], output =&gt; $output)-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;mp4&quot; profile re-encodes the input video into MPEG-4 H.264 with AAC audio.</p>
