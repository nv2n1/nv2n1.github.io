---
title: "Media::Convert::Asset(3)"
name: "media-convert-asset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-asset/"
description: "Media::Convert::Asset – Media::Convert representation of a media asset"
---

<p>Media::Convert::Asset – Media::Convert representation of a media asset</p> <h2>SYNOPSIS</h2>
<pre><code>  use Media::Convert::Asset;
  use Media::Convert::ProfileFactory;
  use Media::Convert::Pipe;
  # convert any input file to VP9 at recommended settings for vertical resolution and frame rate
  my $input = Media::Convert::Asset-&gt;new(url =&gt; $input_filename);
  my $profile = Media::Convert::ProfileFactory-&gt;new("vp9", $input);
  my $output = Media::Convert::Asset-&gt;new(url =&gt; $output_filename, reference =&gt; $profile);
  Media::Convert::Pipe-&gt;new(inputs =&gt; [$input], output =&gt; $output)-&gt;run();
  # do that again; but this time, force vorbis audio:
  $output = Media::Convert::Asset-&gt;new(url =&gt; $other_filename, reference =&gt; $profile);
  $output-&gt;audio_codec("libvorbis");
  Media::Convert::Pipe-&gt;new(inputs =&gt; [$input], output =&gt; $output)-&gt;run();
  # Merge the video stream from one file with the audio stream from another,
  # and convert to VP9
  use Media::Convert::Map;
  my $input_v = Media::Convert::Asset-&gt;new(url =&gt; $input_video_filename);
  my $input_a = Media::Convert::Asset-&gt;new(url =&gt; $input_audio_filename);
  $profile = Media::Convert::ProfileFactory-&gt;new("vp9", $input);
  $output = Media::Convert::Asset-&gt;new(url =&gt; $merged_filename, reference =&gt; $profile);
  my $map_v = Media::Convert::Map-&gt;new(input =&gt; $input_v, type =&gt; "stream", choice =&gt; "video");
  my $map_a = Media::Convert::Map-&gt;new(input =&gt; $input_a, type =&gt; "stream", choice =&gt; "audio");
  Media::Convert::Pipe-&gt;new(inputs =&gt; [$input_a, $input_v], map =&gt; [$map_a, $map_v], output =&gt; $output)-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Media::Convert::Asset&quot; package is used to represent media assets inside &quot;Media::Convert&quot;. It is a &quot;Moose&quot;-based base class for much of the other classes in &quot;Media::Convert&quot;.</p>
<p>There is one required attribute, &quot;url&quot;, which represents the filename of the asset.</p>
<p>If the &quot;url&quot; attribute points to an existing file and an attempt is made to read any of the codec, framerate, bit rate, or similar attributes (without explicitly writing to them first), then &quot;Media::Convert::Asset&quot; will call &quot;ffprobe&quot; on the file in question, and use that to populate the requested attributes. If it does not, or &quot;ffprobe&quot; is incapable of detecting the requested attribute (which may be the case for things like audio or video bitrate), then the attribute in question will resolve to &quot;undef&quot;.</p>
<p>If the &quot;url&quot; attribute does not point to an existing file and an attempt is made to read any of the codec, framerate, bit rate, or similar attributes (without explicitly writing to them first), then they will resolve to &quot;undef&quot;. However, if the &quot;reference&quot; attribute is populated with another &quot;Media::Convert::Asset&quot; object, then reading any of the codec, framerate, bit rate, or similar attributes (without explicitly writing to them first) will resolve to the value of the requested attribute that is set or detected on the &quot;reference&quot; object.</p>
<p>The return value of &quot;Media::Convert::ProfileFactory-&gt;create()&quot; is also a Media::Convert object, but with different implementations of some of the probing methods; this allows it to choose the correct values for things like bitrate and encoder speed based on properties set in the input object provided to the &quot;Media::Convert::ProfileFactory-&gt;create()&quot; method.</p>
<p>For more information on how to use the files referred to in the &quot;Media::Convert::Asset&quot; object in an ffmpeg command line, please see &quot;Media::Convert::Pipe&quot;.</p> <h2>ATTRIBUTES</h2>
<p>The following attributes are supported by &quot;Media::Convert::Asset&quot;. All attributes will be probed from ffprobe output unless noted otherwise.</p> <h3>url</h3>
<p>The filename of the asset this object should deal with. Required at construction time. Will not be probed.</p> <h3>mtime</h3>
<p>The mtime of the file backing this asset. Only defined if the file exists at the time the attribute is first read, and is not updated later on.</p> <h3>canonical_duration</h3>
<p>Which value to take as the canonical duration while probing the duration of a media file.</p>
<p>Unfortunately, some versions of ffprobe have bugs in that they either read or write corrupt values for some parts of a media file. Sometimes the video stream length is correct but the container length is not, sometimes it is the other way around.</p>
<p>Since, given that, it is not possible to choose a source that will always work as the probed value for the duration attribute, this needs to be configurable in some way.</p>
<p>This option can take the following values:</p>
<dl> 
<dt>container</dt> 
<dd>Uses the duration value that is parsed from the container file, rather than any particular stream. If the parsing of that value is not buggy, this is the right thing to do, and therefore this is also the default.</dd> 
<dt>video</dt> 
<dd>Uses the duration value that is parsed from the first video stream.</dd> 
<dt>audio</dt> 
<dd>Uses the duration value that is parsed from the first audio stream.</dd>
</dl> <h3>duration</h3>
<p>The duration of this asset. See &quot;canonical_duration&quot; for details on how it is probed.</p> <h3>duration_frames</h3>
<p>The number of frames in this asset.</p> <h3>duration_style</h3>
<p>The time unit is used for the &quot;duration&quot; attribute. One of 'seconds' (default) or 'frames'. Will not be probed.</p>
<p>Deprecated; will be removed in a future release. Use duration_frames instead of setting this to a non-default value.</p> <h3>force_key_frames</h3>
<p>Can be set to an expression that can be passed to ffmpeg's &quot;-force_key_frames&quot; parameter. Will not be probed.</p> <h3>video_codec</h3>
<p>The codec in use for the video stream. Note that &quot;ffprobe&quot; will sometimes use a string (e.g., &quot;vp8&quot;) that is not the best choice when instructing &quot;ffmpeg&quot; to transcode video to the said codec (for vp8, the use of &quot;libvpx&quot; is recommended). &quot;Media::Convert::CodecMap&quot; is used to map detected codecs to output codecs and resolve this issue.</p> <h3>audio_codec</h3>
<p>The codec in use for the audio stream. Note that &quot;ffprobe&quot; will sometimes use a string (e.g., &quot;vorbis&quot;) that is not the best choice when instructing &quot;ffmpeg&quot; to transcode audio to the said codec (for vorbis, the use of &quot;libvorbis&quot; is recommended). &quot;Media::Convert::CodecMap&quot; is used to map detected codecs to output codecs and resolve this issue.</p> <h3>video_size</h3>
<p>A string representing the resolution of the video in &quot;WxH&quot; format, where W is the width and H is the height.</p>
<p>This attribute is special in that in contrast to all the other attributes, it is not provided directly by &quot;ffprobe&quot;; instead, when this parameter is read, the &quot;video_width&quot; and &quot;video_height&quot; attributes are read and combined.</p>
<p>That does mean that you should not read this attribute, and based on that possibly set the height and/or width attributes of a video (or vice versa). Instead, you should read <i>either</i> the &quot;video_width&quot; and &quot;video_height&quot; attribute, <i>or</i> this one.</p>
<p>Failure to follow this rule will result in undefined behaviour.</p> <h3>video_width</h3>
<p>The width of the video, in pixels.</p> <h3>video_height</h3>
<p>The height of the video, in pixels.</p> <h3>video_bitrate</h3>
<p>The bit rate of this video, in bits per second.</p>
<p>Note that not all container formats support probing the bitrate of the encoded video or audio; when read on input objects with those that do not, this will resolve to &quot;undef&quot;.</p> <h3>video_minrate</h3>
<p>The minimum bit rate for this video, in bits per second.</p>
<p>Defaults to 0.5 * video_bitrate</p> <h3>video_maxrate</h3>
<p>The maximum bit rate for this video, in bits per second.</p>
<p>Defaults to 1.45 * video_bitrate</p> <h3>video_preset</h3>
<p>The value for the -preset parameter. Used by some codecs, like av1 (and pretty critical there).</p> <h3>aspect_ratio</h3>
<p>The Display Aspect Ratio of a video. Note that with non-square pixels, this is not guaranteed to be what one would expect when reading the &quot;video_size&quot; attribute.</p> <h3>audio_bitrate</h3>
<p>The bit rate of the audio stream on this video, in bits per second</p> <h3>audio_samplerate</h3>
<p>The sample rate of the audio, in samples per second</p> <h3>video_framerate</h3>
<p>The frame rate of the video, as a fraction.</p>
<p>Note that in the weird US frame rate, this could be 30000/1001.</p> <h3>video_frame_length</h3>
<p>The length of a single video frame in seconds, as a floating point number.</p>
<p>Calculated as 1 / (video_framerate numerator / video_framerate denumerator)</p>
<p>Probed from the value of video_framerate. Ignored if set.</p> <h3>fragment_start</h3>
<p>If set, this instructs Media::Convert on read to only read a particular part of the video from this file. Should be specified in seconds; will not be probed.</p> <h3>quality</h3>
<p>The quality used for the video encoding, i.e., the value passed to the &quot;-crf&quot; parameter. Mostly for use by a profile. Will not be probed.</p> <h3>metadata</h3>
<p>Can be used to set video metadata (as per &quot;ffmpeg&quot;'s &quot;-metadata&quot; parameter). Functions &quot;add_metadata&quot; and &quot;drop_metadata&quot; can be used to add or remove individual metedata values. Will not be probed.</p> <h3>reference</h3>
<p>If set to any &quot;Media::Convert::Asset&quot; object, then when any value is being probed, rather than trying to run &quot;ffprobe&quot; on the file pointed to by our &quot;url&quot; attribute, we will use the value reported by the referenced object.</p>
<p>Can be used in &quot;build a file almost like this one, but with these things different&quot; kind of scenarios.</p>
<p>Will not be probed (obviously).</p> <h3>pix_fmt</h3>
<p>The pixel format (e.g., &quot;yuv420p&quot; or the likes) of the video.</p> <h3>astream_id</h3>
<p>Returns the numeric ID for the first audio stream in this file. Useful for the implementation of stream mappings etc; see &quot;Media::Convert::Map&quot;</p> <h3>blackspots</h3>
<p>Returns an array of hashes. Each hash contains a member &quot;start&quot;, &quot;end&quot;, and &quot;duration&quot;, containing the start, end, and duration, respectively, of locations in the video file that are (almost) entirely black.</p>
<p>Could be used by a script for automatic review.</p>
<p>Note that the ffmpeg run required to detect blackness is CPU intensive and may require a very long time to finish.</p> <h3>channel_layouts</h3>
<p>Returns an array of audio channel layouts, as detected by ffprobe.</p> <h3>astream_ids</h3>
<p>Returns an array with the IDs for the audio streams in this file.</p> <h3>astream_count</h3>
<p>Returns the number of audio streams in this file.</p> <h3>audio_channel_count</h3>
<p>Returns the number of channels in the first audio stream</p> <h3>vstream_id</h3>
<p>Returns the numeric ID for the first video stream in this file. Useful for the implementation of stream mappings etc; see &quot;Media::Convert::Map&quot;</p> <h3>extra_params</h3>
<p>Add extra (output) parameters. This should be used sparingly, rather add some abstraction.</p>
<p><i>handles</i></p>
<ul> <li>add_param (adds an extra parameter)</li> <li>drop_param (delete a parameter)</li>
</ul> <h3>input_params</h3>
<p>Add extra input parameters. This should be used sparingly, rather add some abstraction.</p>
<p><i>handles</i></p>
<ul> <li>add_input_param (adds an extra parameter)</li> <li>drop_input_param (delete a parameter)</li>
</ul> <h3>time_offset</h3>
<p>Apply an input time offset to this video (only valid when used as an input video in Media::Convert::Pipe). Can be used to apply A/V sync correction values.</p>
