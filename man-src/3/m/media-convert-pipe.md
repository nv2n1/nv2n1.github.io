---
title: "Media::Convert::Pipe(3)"
name: "media-convert-pipe"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-pipe/"
description: "Media::Convert::Pipe – class to generate ffmpeg command lines with Media::Convert::Asset"
---

<p>Media::Convert::Pipe – class to generate ffmpeg command lines with Media::Convert::Asset</p> <h2>SYNOPSIS</h2>
<pre><code>  use Media::Convert::Asset;
  use Media::Convert::Pipe;
  my $input_audio = Media::Convert::Asset-&gt;new(url =&gt; $input_filename_audio);
  my $input_video = Media::Convert::Asset-&gt;new(url =&gt; $input_filename_video);
  my $output = Media::Convert::Asset-&gt;new(url =&gt; $output_filename);
  my $map_audio = Media::Convert::Map-&gt;new(input =&gt; $input_audio, type =&gt; "stream", choice =&gt; "audio");
  my $map_video = Media::Convert::Map-&gt;new(input =&gt; $input_video, type =&gt; "stream", choice =&gt; "video");
  my $pipe = Media::Convert::Pipe-&gt;new(inputs =&gt; [$input_audio, $input_video], map =&gt; [ $map_audio, $map_video ], output =&gt; $output);
  $pipe-&gt;run();
  # Or, if progress information is wanted:
  sub print_progress {
    my $percentage = shift;
    print "Transcoding progress: $percentage\r";
  }
  $pipe-&gt;progress(\&amp;print_progress);
  $pipe-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Media::Convert::Pipe&quot; is the class in the &quot;Media::Convert&quot; package which does most of the hard work inside &quot;Media::Convert&quot;. It generates and runs the ffmpeg command line, capturing the output where required.</p>
<p>&quot;Media::Convert::Pipe&quot; will compare the properties of the input &quot;Media::Convert::Asset&quot; objects against those of the output &quot;Media::Convert::Asset&quot; object, and will add the necessary parameters to the ffmpeg command line to convert the audio/video material in the input file to the format required by the output file.</p> <h2>ATTRIBUTES</h2>
<p>The following attributes are supported by &quot;Media::Convert::Pipe&quot;.</p> <h3>inputs</h3>
<p>The objects to read from. Must be &quot;Media::Convert::Asset&quot; objects. If more than one object is passed, a value for the &quot;map&quot; attribute may be required to tell ffmpeg which audio/video stream to read from which file.</p>
<p>More input objects can be added using the &quot;add_input&quot; method, and they can all be removed using the &quot;clear_inputs&quot; object.</p> <h3>output</h3>
<p>The object to write to. Must be a &quot;Media::Convert::Asset&quot; object. Required.</p>
<p>If any properties differ between the input objects and the output object (e.g., the codec, pixel format, audio sample frequency, video resolution, etc etc etc), &quot;Media::Convert::Pipe&quot; will add the necessary command-line options to the ffmpeg command line to convert the video from the input file to the output file.</p> <h3>map</h3>
<p>Array of &quot;Media::Convert::Map&quot; objects, used to manipulate which audio and video streams exactly will be written to the output file (and in which order, etc).</p>
<p>For more info: see Media::Convert::Map.</p>
<p>Maps can be cleared with &quot;clear_map&quot; and added to with &quot;add_map&quot;.</p> <h3>vcopy</h3>
<p>Boolean. If true, explicitly tell &quot;Media::Convert&quot; to copy video without transcoding it.</p>
<p>Normally, &quot;Media::Convert&quot; should not request a transcode if all attributes of the input file and the output file are exactly the same. Getting this right may sometimes be problematic, however. In such cases, it can be good to explicitly say that the video should not be transcoded. That's what this property is for.</p> <h3>acopy</h3>
<p>The same as &quot;vcopy&quot;, but for audio rather than video.</p> <h3>vskip</h3>
<p>Tell &quot;Media::Convert&quot; that the output file should not contain any video (i.e., that it should skip handling of any video). This is implied if the output container does not support video streams (e.g., the .wav format), but is required if it does.</p> <h3>askip</h3>
<p>The same as &quot;vskip&quot;, but for audio rather than video.</p> <h3>multipass</h3>
<p>Boolean. If true, the &quot;run&quot; method performs a two-pass encode, rather than a single-pass encode.</p>
<p>Two-pass encodes may generate a better end result, but require more time to perform.</p> <h3>progress</h3>
<p>Normally, &quot;Media::Convert::Pipe&quot; shows (and runs) the ffmpeg command. Any output of the ffmpeg command is shown on stdout.</p>
<p>If this attribute is set to a coderef, then the following happens:</p>
<dl> 
<dt>The ffmpeg command line that is executed gains &quot;-progress /dev/stdout&quot; parameters</dt> 
 
<dt>The output of the ffmpeg command is parsed, and the completion percentage calculated (and all other output suppressed),</dt> 
 
<dt>The coderef that was passed to this attribute is executed with the completion percentage as the only parameter whenever the percentage changes.</dt> 

</dl> <h2>METHODS</h2> <h3>run</h3>
<p>Run the ffmpeg command.</p>
<p>If this method is not run at least once, the object's destructor will issue a warning.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 196:</dt> 
<dd>=over should be: '=over' or '=over positive_number'</dd>
</dl>
