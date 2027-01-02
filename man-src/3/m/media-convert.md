---
title: "Media::Convert(3)"
name: "media-convert"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert/"
description: "Media::Convert – a Moose-based library to work with media assets"
---

<p>Media::Convert – a Moose-based library to work with media assets</p> <h2>SYNOPSIS</h2>
<pre><code>  use Media::Convert::Asset;
  use Media::Convert::Pipe;
  my $input = Media::Convert::Asset-&gt;new(url =&gt; $input_filename);
  say "Input video codec is " . $input-&gt;video_codec;
  my $output = Media::Convert::Asset-&gt;new(url =&gt; "output.mkv", video_codec =&gt; "libvpx", audio_codec =&gt; "vorbis");
  my $pipe = Media::Convert::Pipe =&gt; new(inputs =&gt; [$input], output =&gt; $output);
  $pipe-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Media::Convert is a library that allows one to inspect and work with (edit, convert, transcode) media files. Behind the scenes, Media::Convert generates and runs ffmpeg/ffprobe command lines to perform the requested operations.</p>
<p>Media::Convert was originally a part of the SReview web-based video review and transcoding tool, but it was split off for being useful enough in its own right.</p>
<p>Media::Convert uses semver as explained at &lt;https://semver.org&gt;</p> <h2>SEE ALSO</h2>
<p>Media::Convert::Asset, Media::Convert::Pipe, Media::Convert::Asset::ProfileFactory</p>
