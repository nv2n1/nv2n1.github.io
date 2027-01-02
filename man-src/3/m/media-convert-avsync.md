---
title: "Media::Convert::AvSync(3)"
name: "media-convert-avsync"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-avsync/"
description: "Media::Convert::AvSync – Helper module to fix A/V synchronization issues."
---

<p>Media::Convert::AvSync – Helper module to fix A/V synchronization issues.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Media::Convert::Asset;
  use Media::Convert::AvSync;
  
  my $input = Media::Convert::Asset-&gt;new(url =&gt; $input_filename);
  my $output = Media::Convert::Asset-&gt;new(url =&gt; $output_filename);
  Media::Convert::AvSync-&gt;new(input =&gt; $input, output =&gt; $output, audio_delay =&gt; 0.1)-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>Media::Convert::AvSync is a higher-level helper module to correct audio/video synchronization issues.</p>
<p>It does this by instructing ffmpeg to read the input asset twice (once for audio, once for video), and to apply a time offset to the audio stream. This offset may be negative, in case audio precedes video.</p>
<p>Note that after A/V sync correction, the asset file will be reduced in length by twice the length of the correction value; this is because otherwise, in the case of audio preceding video, the resulting media file would end up with a snippet of audio with no video at the start, and one of video with no audio at the end (and vice versa for a correction value for video preceding audio).</p> <h2>ATTRIBUTES</h2>
<p>The following attributes are supported by Media::Convert::AvSync:</p> <h3>input</h3>
<p>The input asset. Must be a Media::Convert::Asset object.</p> <h3>output</h3>
<p>The output asset. Must be a Media::Convert::Asset object.</p> <h3>audio_delay</h3>
<p>The delay that should be applied to the audio in the input asset. Should be expressed in seconds; may be a fractional and/or negative value.</p>
<p>Postive values delay the audio; negative values delay the video.</p>
