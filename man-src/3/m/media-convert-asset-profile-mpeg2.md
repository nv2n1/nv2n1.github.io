---
title: "Media::Convert::Asset::Profile::mpeg2(3)"
name: "media-convert-asset-profile-mpeg2"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-asset-profile-mpeg2/"
description: "Media::Conert::Asset::Profile::mpeg2 – Create an MPEG-2 video"
---

<p>Media::Conert::Asset::Profile::mpeg2 – Create an MPEG-2 video</p> <h2>SYNOPSIS</h2>
<pre><code>  use Media::Convert::Asset;
  use Media::Convert::Asset::ProfileFactory;
  use Media::Convert::Pipe;
  my $input = Media::Convert::Asset-&gt;new(url =&gt; $input_filename);
  my $profile = Media::Convert::Asset::ProfileFactory-&gt;create("mpeg2", $input);
  my $output = Media::Convert::Asset-new(url =&gt; "$output_basename." .  $profile-&gt;exten, reference =&gt; $profile);
  Media::Convert::Pipe-&gt;new(inputs =&gt; [$input], output =&gt; $output)-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;mpeg2&quot; profile re-encodes the input video into MPEG-2 video with MPEG-2 audio.</p>
