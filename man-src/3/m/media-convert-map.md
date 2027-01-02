---
title: "Media::Convert::Map(3)"
name: "media-convert-map"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-map/"
description: "Media::Convert::Map – Map streams and/or channels from an input asset into an output"
---

<p>Media::Convert::Map – Map streams and/or channels from an input asset into an output</p> <h2>SYNOPSIS</h2>
<pre><code>  use Media::Convert::Asset;
  use Media::Convert::Map;
  use Media::Convert::Pipe;
  my $input_video = Media::Convert::Asset-&gt;new(url =&gt; $input_with_video);
  my $input_audio = Media::Convert::Asset-&gt;new(url =&gt; $input_with_two_stereo_audio_streams);
  my $output = Media::Convert::Asset-&gt;new(url =&gt; $output_filename);
  # Merge the video from $input_video with the first audio stream from
  # $input_audio:
  my $map_video = Media::Convert::Map-&gt;new(input =&gt; $input_video, type =&gt; "stream", choice =&gt; "video");
  my $map_audio = Media::Convert::Map-&gt;new(input =&gt; $input_audio, type =&gt; "stream", choice =&gt; "audio");
  Media::Convert::Pipe-&gt;new(input =&gt; [$input_video, $input_audio], map =&gt; [$map_video, $map_audio], output =&gt; $output, vcopy =&gt; 1, acopy =&gt; 1)-&gt;run;
  # or, extract only the first audio stream:
  Media::Convert::Pipe-&gt;new(input =&gt; [$input_audio], map =&gt; [$map_audio], output =&gt; $output, acopy =&gt; 1, vskip =&gt; 1)-&gt;run;
  # or, extract the second audio stream:
  my $map_2nd_audio = Media::Convert::Map-&gt;new(input =&gt; $input_audio, type =&gt; "astream", choice =&gt; "2");
  Media::Convert::Pipe-&gt;new(input =&gt; [$input_audio], map =&gt; [$map_2nd_audio], output =&gt; $output, vskip =&gt; 1, acopy =&gt; 1);
  # or, extract only the left audio channel from the first audio stream
  # into a mono audio asset:
  my $map_left_audio = Media::Convert::Map-&gt;new(input =&gt; $input_audio, type =&gt; "channel", choice =&gt; "left");
  Media::Convert::Pipe-&gt;new(input =&gt; [$input_audio], map =&gt; [$map_left_audio], output =&gt; $output, vskip =&gt; 1, acopy =&gt; 1);</code></pre><h2>DESCRIPTION</h2>
<p>Media::Convert::Map is a helper object used to configure a Media::Asset::Pipe to route various audio or video streams and channels into particular locations.</p>
<p>It has three options: &quot;input&quot;, which must be the Media::Convert::Asset from which we want to map a stream or channel; &quot;type&quot;, which selects the type of routing to configure, and &quot;choice&quot;, which selects which input stream or channel to use from the selected type.</p>
<p>The values for &quot;type&quot; and &quot;choice&quot; work together; the values of &quot;type&quot; define what the valid values of &quot;choice&quot; are.</p> <h2>ATTRIBUTES</h2> <h3>input</h3>
<p>The asset from which we are reading data. <i>Must</i> be passed to the same &quot;Media::Convert::Pipe&quot; as one of the elements in the input array.</p> <h3>type</h3>
<p>The type of map that is being created. Must be one these options:</p>
<p><i>channel</i></p>
<p>Selects an audio channel from the first audio stream in the file, or mixes the first two audio channels from the first audio stream into one mono stream in the output file.</p>
<p>This value is the default.</p>
<p>Valid values for &quot;choice&quot; when this type is selected, are:</p>
<dl> 
<dt>left</dt> 
<dd>Select the left channel in the first audio stream (assuming it is a stereo stream)</dd> 
<dt>right</dt> 
<dd>Select the right channel in the first audio stream</dd> 
<dt>both</dt> 
<dd>Use &quot;-ac 1&quot; to perform a downmix of all audio channels in the first audio stream into a single mono channel.</dd>
</dl>
<p><i>stream</i></p>
<p>Selects either the first audio or the first video stream in the file</p>
<p>Valid values for &quot;choice&quot; when this type is selected, are:</p>
<dl> 
<dt>audio</dt> 
<dd>Select the first audio stream from the input file</dd> 
<dt>video</dt> 
<dd>Select the first video stream from the input file</dd>
</dl>
<p><i>astream</i></p>
<p>Selects a specific audio stream from the file, or allows to merge the first two audio streams into a single audio stream, using the &quot;amix&quot; ffmpeg filter.</p>
<p>Valid values for &quot;choice&quot; when this type is selected, are:</p>
<dl> 
<dt>-1</dt> 
<dd>Use the &quot;amix&quot; ffmpeg filter to downmix the first two audio streams from the file into a single audio stream.</dd> 
<dt>any other number</dt> 
<dd>Select the Nth audio stream from the input file, where N is the number given. <p>It is an error to choose an audio stream with an index that is higher than the total number of audio streams in the input file. To discover the number of audio streams in a file, use the &quot;astream_count&quot; in Media::Convert::Asset method.</p> </dd>
</dl>
<p><i>allcopy</i></p>
<p>Copy all streams.</p>
<p>The default behavior of ffmpeg is to copy only the first audio stream, the first video stream, and the first subtitle stream, from the input file into the output file.</p>
<p>When this is not wanted, a Media::Convert::Map object of type &quot;allcopy&quot; will copy <i>all</i> streams, not just the first of each type, into the output file.</p>
<p>If this option is chosen, no choice value should be selected (any value given is ignored).</p>
<p><i>none</i></p>
<p>No routing is done. This has the same effect as not passing any &quot;Media::Convert::Map&quot; object to &quot;Media::Convert::Pipe&quot;.</p>
