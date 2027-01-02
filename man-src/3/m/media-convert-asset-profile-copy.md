---
title: "Media::Convert::Asset::Profile::copy(3)"
name: "media-convert-asset-profile-copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-asset-profile-copy/"
description: "Media::Convert::Asset::Profile::copy – Profile that merely copies all data, unmodified."
---

<p>Media::Convert::Asset::Profile::copy – Profile that merely copies all data, unmodified.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Media::Convert::Asset;
  use Media::Convert::Asset::ProfileFactory;
  use Media::Convert::Pipe;
  my $input = Media::Convert::Asset-&gt;new(url =&gt; $input_filename);
  my $profile = Media::Convert::Asset::ProfileFactory-&gt;create("copy", $input);
  my $output = Media::Convert::Asset-&gt;new(url =&gt; "$output_basename." . $profile-&gt;exten, reference =&gt; $profile);
  Media::Convert::Pipe-&gt;new(inputs =&gt; [$input], output =&gt; $output)-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;copy&quot; profile copies the input video into the output container, without any re-encoding.</p>
<p>It only works in one of the following conditions:</p>
<ul> <li>the video codec is VP9 and the audio codec is opus (the extension will be .webm)</li> <li>the video codec is VP8 and the audio codec is vorbis (the extension will be .webm)</li> <li>the video codec is H.264 and the audio codec is AAC (the extension will be .mp4)</li>
</ul>
<p>All other cases are currently unsupported (but could be added if required).</p>
<p>The &quot;copy&quot; profile has the exact same effect as using the &quot;vcopy&quot; in Media::Convert::Pipe and &quot;acopy&quot; in Media::Convert::Pipe options on &quot;Media::Convert::Pipe&quot;, but is expressed as a profile.</p>
