---
title: "ffmpeg_harvid(1)"
name: "ffmpeg_harvid"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffmpeg_harvid/"
description: "ffmpeg – ffmpeg media converter"
---

<p>ffmpeg – ffmpeg media converter</p> <h2>SYNOPSIS</h2>
<pre><code>ffmpeg [global_options] {[input_file_options] -i input_url} ... {[output_file_options] output_url} ...</code></pre><h2>DESCRIPTION</h2>
<p><b>ffmpeg</b> is a universal media converter. It can read a wide variety of inputs - including live grabbing/recording devices - filter, and transcode them into a plethora of output formats.</p>
<p><b>ffmpeg</b> reads from an arbitrary number of inputs (which can be regular files, pipes, network streams, grabbing devices, etc.), specified by the &quot;-i&quot; option, and writes to an arbitrary number of outputs, which are specified by a plain output url. Anything found on the command line which cannot be interpreted as an option is considered to be an output url.</p>
<p>Each input or output can, in principle, contain any number of elementary streams of different types (video/audio/subtitle/attachment/data), though the allowed stream counts and/or types may be limited by the container format. Selecting which streams from which inputs will go into which output is either done automatically or with the &quot;-map&quot; option (see the <b>Stream selection</b> chapter).</p>
<p>To refer to inputs/outputs in options, you must use their indices (0-based). E.g. the first input is 0, the second is 1, etc. Similarly, streams within an input/output are referred to by their indices. E.g. &quot;2:3&quot; refers to the fourth stream in the third input or output. Also see the <b>Stream specifiers</b> chapter.</p>
<p>As a general rule, options are applied to the next specified file. Therefore, order is important, and you can have the same option on the command line multiple times. Each occurrence is then applied to the next input or output file. Exceptions from this rule are the global options (e.g. verbosity level), which should be specified first.</p>
<p>Do not mix input and output files -- first specify all input files, then all output files. Also do not mix options which belong to different files. All options apply ONLY to the next input or output file and are reset between files.</p>
<p>Some simple examples follow.</p>
<ul> <li>Convert an input media file to a different format, by re-encoding media streams:  <pre>        ffmpeg -i input.avi output.mp4
    </pre> </li> <li>Set the video bitrate of the output file to 64 kbit/s:  <pre>        ffmpeg -i input.avi -b:v 64k -bufsize 64k output.mp4
    </pre> </li> <li>Force the frame rate of the output file to 24 fps:  <pre>        ffmpeg -i input.avi -r 24 output.mp4
    </pre> </li> <li>Force the frame rate of the input file (valid for raw formats only) to 1 fps and the frame rate of the output file to 24 fps:  <pre>        ffmpeg -r 1 -i input.m2v -r 24 output.mp4
    </pre> </li>
</ul>
<p>The format option may be needed for raw input files.</p> <h2>DETAILED DESCRIPTION</h2>
<p><b>ffmpeg</b> builds a transcoding pipeline out of the components listed below. The program's operation then consists of input data chunks flowing from the sources down the pipes towards the sinks, while being transformed by the components they encounter along the way.</p>
<p>The following kinds of components are available:</p>
<dl> 
<dt>•</dt> 
<dd><i>Demuxers</i> (short for &quot;demultiplexers&quot;) read an input source in order to extract</dd>
</dl> <ul> <li>global properties such as metadata or chapters;</li> <li>list of input elementary streams and their properties</li>
</ul> <p>One demuxer instance is created for each <b>-i</b> option, and sends encoded <i>packets</i> to <i>decoders</i> or <i>muxers</i>.</p>
<p>In other literature, demuxers are sometimes called <i>splitters</i>, because their main function is splitting a file into elementary streams (though some files only contain one elementary stream).</p>
<p>A schematic representation of a demuxer looks like this:</p>

<pre>        ┌──────────┬───────────────────────┐
        │ demuxer  │                       │ packets for stream 0
        ╞══════════╡ elementary stream 0   ├──────────────────────►
        │          │                       │
        │  global  ├───────────────────────┤
        │properties│                       │ packets for stream 1
        │   and    │ elementary stream 1   ├──────────────────────►
        │ metadata │                       │
        │          ├───────────────────────┤
        │          │                       │
        │          │     ...........       │
        │          │                       │
        │          ├───────────────────────┤
        │          │                       │ packets for stream N
        │          │ elementary stream N   ├──────────────────────►
        │          │                       │
        └──────────┴───────────────────────┘
             ▲
             │
             │ read from file, network stream,
             │     grabbing device, etc.
             │
</pre> <ul> <li><i>Decoders</i> receive encoded (compressed) <i>packets</i> for an audio, video, or subtitle elementary stream, and decode them into raw <i>frames</i> (arrays of pixels for video, PCM for audio). A decoder is typically associated with (and receives its input from) an elementary stream in a <i>demuxer</i>, but sometimes may also exist on its own (see <b>Loopback decoders</b>). <p>A schematic representation of a decoder looks like this:</p>  <pre>                  ┌─────────┐
         packets  │         │ raw frames
        ─────────►│ decoder ├────────────►
                  │         │
                  └─────────┘
    </pre> </li> <li><i>Filtergraphs</i> process and transform raw audio or video <i>frames</i>. A filtergraph consists of one or more individual <i>filters</i> linked into a graph. Filtergraphs come in two flavors - <i>simple</i> and <i>complex</i>, configured with the <b>-filter</b> and <b>-filter_complex</b> options, respectively. <p>A simple filtergraph is associated with an <i>output elementary stream</i>; it receives the input to be filtered from a <i>decoder</i> and sends filtered output to that output stream's <i>encoder</i>.</p> <p>A simple video filtergraph that performs deinterlacing (using the &quot;yadif&quot; deinterlacer) followed by resizing (using the &quot;scale&quot; filter) can look like this:</p>  <pre>                     ┌────────────────────────┐
                     │  simple filtergraph    │
         frames from ╞════════════════════════╡ frames for
         a decoder   │  ┌───────┐  ┌───────┐  │ an encoder
        ────────────►├─►│ yadif ├─►│ scale ├─►│────────────►
                     │  └───────┘  └───────┘  │
                     └────────────────────────┘
    </pre> <p>A complex filtergraph is standalone and not associated with any specific stream. It may have multiple (or zero) inputs, potentially of different types (audio or video), each of which receiving data either from a decoder or another complex filtergraph's output. It also has one or more outputs that feed either an encoder or another complex filtergraph's input.</p> <p>The following example diagram represents a complex filtergraph with 3 inputs and 2 outputs (all video):</p>  <pre>                  ┌─────────────────────────────────────────────────┐
                  │               complex filtergraph               │
                  ╞═════════════════════════════════════════════════╡
         frames   ├───────┐  ┌─────────┐      ┌─────────┐  ┌────────┤ frames
        ─────────►│input 0├─►│ overlay ├─────►│ overlay ├─►│output 0├────────►
                  ├───────┘  │         │      │         │  └────────┤
         frames   ├───────┐╭►│         │    ╭►│         │           │
        ─────────►│input 1├╯ └─────────┘    │ └─────────┘           │
                  ├───────┘                 │                       │
         frames   ├───────┐ ┌─────┐ ┌─────┬─╯              ┌────────┤ frames
        ─────────►│input 2├►│scale├►│split├───────────────►│output 1├────────►
                  ├───────┘ └─────┘ └─────┘                └────────┤
                  └─────────────────────────────────────────────────┘
    </pre> <p>Frames from second input are overlaid over those from the first. Frames from the third input are rescaled, then the duplicated into two identical streams. One of them is overlaid over the combined first two inputs, with the result exposed as the filtergraph's first output. The other duplicate ends up being the filtergraph's second output.</p> </li> <li><i>Encoders</i> receive raw audio, video, or subtitle <i>frames</i> and encode them into encoded <i>packets</i>. The encoding (compression) process is typically <i>lossy</i> - it degrades stream quality to make the output smaller; some encoders are <i>lossless</i>, but at the cost of much higher output size. A video or audio encoder receives its input from some filtergraph's output, subtitle encoders receive input from a decoder (since subtitle filtering is not supported yet). Every encoder is associated with some muxer's <i>output</i> <i>elementary stream</i> and sends its output to that muxer. <p>A schematic representation of an encoder looks like this:</p>  <pre>                     ┌─────────┐
         raw frames  │         │ packets
        ────────────►│ encoder ├─────────►
                     │         │
                     └─────────┘
    </pre> </li> <li><i>Muxers</i> (short for &quot;multiplexers&quot;) receive encoded <i>packets</i> for their elementary streams from encoders (the <i>transcoding</i> path) or directly from demuxers (the <i>streamcopy</i> path), interleave them (when there is more than one elementary stream), and write the resulting bytes into the output file (or pipe, network stream, etc.). <p>A schematic representation of a muxer looks like this:</p>  <pre>                               ┌──────────────────────┬───────────┐
         packets for stream 0  │                      │   muxer   │
        ──────────────────────►│  elementary stream 0 ╞═══════════╡
                               │                      │           │
                               ├──────────────────────┤  global   │
         packets for stream 1  │                      │properties │
        ──────────────────────►│  elementary stream 1 │   and     │
                               │                      │ metadata  │
                               ├──────────────────────┤           │
                               │                      │           │
                               │     ...........      │           │
                               │                      │           │
                               ├──────────────────────┤           │
         packets for stream N  │                      │           │
        ──────────────────────►│  elementary stream N │           │
                               │                      │           │
                               └──────────────────────┴─────┬─────┘
                                                            │
                             write to file, network stream, │
                                 grabbing device, etc.      │
                                                            │
                                                            ▼
    </pre> </li>
</ul> <h3>Streamcopy</h3>
<p>The simplest pipeline in <b>ffmpeg</b> is single-stream <i>streamcopy</i>, that is copying one <i>input elementary stream</i>'s packets without decoding, filtering, or encoding them. As an example, consider an input file called <i>INPUT.mkv</i> with 3 elementary streams, from which we take the second and write it to file <i>OUTPUT.mp4</i>. A schematic representation of such a pipeline looks like this:</p>

<pre>        ┌──────────┬─────────────────────┐
        │ demuxer  │                     │ unused
        ╞══════════╡ elementary stream 0 ├────────╳
        │          │                     │
        │INPUT.mkv ├─────────────────────┤          ┌──────────────────────┬───────────┐
        │          │                     │ packets  │                      │   muxer   │
        │          │ elementary stream 1 ├─────────►│  elementary stream 0 ╞═══════════╡
        │          │                     │          │                      │OUTPUT.mp4 │
        │          ├─────────────────────┤          └──────────────────────┴───────────┘
        │          │                     │ unused
        │          │ elementary stream 2 ├────────╳
        │          │                     │
        └──────────┴─────────────────────┘
</pre>
<p>The above pipeline can be constructed with the following commandline:</p>

<pre>        ffmpeg -i INPUT.mkv -map 0:1 -c copy OUTPUT.mp4
</pre>
<p>In this commandline</p>
<ul> <li>there is a single input <i>INPUT.mkv</i>;</li> <li>there are no input options for this input;</li> <li>there is a single output <i>OUTPUT.mp4</i>;</li> <li>there are two output options for this output:</li>
</ul> <ul> <li>&quot;-map 0:1&quot; selects the input stream to be used - from input with index 0 (i.e. the first one) the stream with index 1 (i.e. the second one);</li> <li>&quot;-c copy&quot; selects the &quot;copy&quot; encoder, i.e. streamcopy with no decoding or encoding.</li>
</ul> 
<p>Streamcopy is useful for changing the elementary stream count, container format, or modifying container-level metadata. Since there is no decoding or encoding, it is very fast and there is no quality loss. However, it might not work in some cases because of a variety of factors (e.g. certain information required by the target container is not available in the source). Applying filters is obviously also impossible, since filters work on decoded frames.</p>
<p>More complex streamcopy scenarios can be constructed - e.g. combining streams from two input files into a single output:</p>

<pre>        ┌──────────┬────────────────────┐         ┌────────────────────┬───────────┐
        │ demuxer 0│                    │ packets │                    │   muxer   │
        ╞══════════╡elementary stream 0 ├────────►│elementary stream 0 ╞═══════════╡
        │INPUT0.mkv│                    │         │                    │OUTPUT.mp4 │
        └──────────┴────────────────────┘         ├────────────────────┤           │
        ┌──────────┬────────────────────┐         │                    │           │
        │ demuxer 1│                    │ packets │elementary stream 1 │           │
        ╞══════════╡elementary stream 0 ├────────►│                    │           │
        │INPUT1.aac│                    │         └────────────────────┴───────────┘
        └──────────┴────────────────────┘
</pre>
<p>that can be built by the commandline</p>

<pre>        ffmpeg -i INPUT0.mkv -i INPUT1.aac -map 0:0 -map 1:0 -c copy OUTPUT.mp4
</pre>
<p>The output <b>-map</b> option is used twice here, creating two streams in the output file - one fed by the first input and one by the second. The single instance of the <b>-c</b> option selects streamcopy for both of those streams. You could also use multiple instances of this option together with <b>Stream specifiers</b> to apply different values to each stream, as will be demonstrated in following sections.</p>
<p>A converse scenario is splitting multiple streams from a single input into multiple outputs:</p>

<pre>        ┌──────────┬─────────────────────┐          ┌───────────────────┬───────────┐
        │ demuxer  │                     │ packets  │                   │ muxer 0   │
        ╞══════════╡ elementary stream 0 ├─────────►│elementary stream 0╞═══════════╡
        │          │                     │          │                   │OUTPUT0.mp4│
        │INPUT.mkv ├─────────────────────┤          └───────────────────┴───────────┘
        │          │                     │ packets  ┌───────────────────┬───────────┐
        │          │ elementary stream 1 ├─────────►│                   │ muxer 1   │
        │          │                     │          │elementary stream 0╞═══════════╡
        └──────────┴─────────────────────┘          │                   │OUTPUT1.mp4│
                                                    └───────────────────┴───────────┘
</pre>
<p>built with</p>

<pre>        ffmpeg -i INPUT.mkv -map 0:0 -c copy OUTPUT0.mp4 -map 0:1 -c copy OUTPUT1.mp4
</pre>
<p>Note how a separate instance of the <b>-c</b> option is needed for every output file even though their values are the same. This is because non-global options (which is most of them) only apply in the context of the file before which they are placed.</p>
<p>These examples can of course be further generalized into arbitrary remappings of any number of inputs into any number of outputs.</p> <h3>Transcoding</h3>
<p><i>Transcoding</i> is the process of decoding a stream and then encoding it again. Since encoding tends to be computationally expensive and in most cases degrades the stream quality (i.e. it is <i>lossy</i>), you should only transcode when you need to and perform streamcopy otherwise. Typical reasons to transcode are:</p>
<ul> <li>applying filters - e.g. resizing, deinterlacing, or overlaying video; resampling or mixing audio;</li> <li>you want to feed the stream to something that cannot decode the original codec.</li>
</ul>
<p>Note that <b>ffmpeg</b> will transcode all audio, video, and subtitle streams unless you specify <b>-c copy</b> for them.</p>
<p>Consider an example pipeline that reads an input file with one audio and one video stream, transcodes the video and copies the audio into a single output file. This can be schematically represented as follows</p>

<pre>        ┌──────────┬─────────────────────┐
        │ demuxer  │                     │       audio packets
        ╞══════════╡ stream 0 (audio)    ├─────────────────────────────────────╮
        │          │                     │                                     │
        │INPUT.mkv ├─────────────────────┤ video    ┌─────────┐     raw        │
        │          │                     │ packets  │  video  │ video frames   │
        │          │ stream 1 (video)    ├─────────►│ decoder ├──────────────╮ │
        │          │                     │          │         │              │ │
        └──────────┴─────────────────────┘          └─────────┘              │ │
                                                                             ▼ ▼
                                                                             │ │
        ┌──────────┬─────────────────────┐ video    ┌─────────┐              │ │
        │ muxer    │                     │ packets  │  video  │              │ │
        ╞══════════╡ stream 0 (video)    │◄─────────┤ encoder ├──────────────╯ │
        │          │                     │          │(libx264)│                │
        │OUTPUT.mp4├─────────────────────┤          └─────────┘                │
        │          │                     │                                     │
        │          │ stream 1 (audio)    │◄────────────────────────────────────╯
        │          │                     │
        └──────────┴─────────────────────┘
</pre>
<p>and implemented with the following commandline:</p>

<pre>        ffmpeg -i INPUT.mkv -map 0:v -map 0:a -c:v libx264 -c:a copy OUTPUT.mp4
</pre>
<p>Note how it uses stream specifiers &quot;:v&quot; and &quot;:a&quot; to select input streams and apply different values of the <b>-c</b> option to them; see the <b>Stream specifiers</b> section for more details.</p> <h3>Filtering</h3>
<p>When transcoding, audio and video streams can be filtered before encoding, with either a <i>simple</i> or <i>complex</i> filtergraph.</p>
<p><i>Simple filtergraphs</i></p>
<p>Simple filtergraphs are those that have exactly one input and output, both of the same type (audio or video). They are configured with the per-stream <b>-filter</b> option (with <b>-vf</b> and <b>-af</b> aliases for <b>-filter:v</b> (video) and <b>-filter:a</b> (audio) respectively). Note that simple filtergraphs are tied to their output stream, so e.g. if you have multiple audio streams, <b>-af</b> will create a separate filtergraph for each one.</p>
<p>Taking the transcoding example from above, adding filtering (and omitting audio, for clarity) makes it look like this:</p>

<pre>        ┌──────────┬───────────────┐
        │ demuxer  │               │          ┌─────────┐
        ╞══════════╡ video stream  │ packets  │  video  │ frames
        │INPUT.mkv │               ├─────────►│ decoder ├─────►───╮
        │          │               │          └─────────┘         │
        └──────────┴───────────────┘                              │
                                          ╭───────────◄───────────╯
                                          │   ┌────────────────────────┐
                                          │   │  simple filtergraph    │
                                          │   ╞════════════════════════╡
                                          │   │  ┌───────┐  ┌───────┐  │
                                          ╰──►├─►│ yadif ├─►│ scale ├─►├╮
                                              │  └───────┘  └───────┘  ││
                                              └────────────────────────┘│
                                                                        │
                                                                        │
        ┌──────────┬───────────────┐ video    ┌─────────┐               │
        │ muxer    │               │ packets  │  video  │               │
        ╞══════════╡ video stream  │◄─────────┤ encoder ├───────◄───────╯
        │OUTPUT.mp4│               │          │         │
        │          │               │          └─────────┘
        └──────────┴───────────────┘
</pre>
<p><i>Complex filtergraphs</i></p>
<p>Complex filtergraphs are those which cannot be described as simply a linear processing chain applied to one stream. This is the case, for example, when the graph has more than one input and/or output, or when output stream type is different from input. Complex filtergraphs are configured with the <b>-filter_complex</b> option. Note that this option is global, since a complex filtergraph, by its nature, cannot be unambiguously associated with a single stream or file. Each instance of <b>-filter_complex</b> creates a new complex filtergraph, and there can be any number of them.</p>
<p>A trivial example of a complex filtergraph is the &quot;overlay&quot; filter, which has two video inputs and one video output, containing one video overlaid on top of the other. Its audio counterpart is the &quot;amix&quot; filter.</p> <h3>Loopback decoders</h3>
<p>While decoders are normally associated with demuxer streams, it is also possible to create &quot;loopback&quot; decoders that decode the output from some encoder and allow it to be fed back to complex filtergraphs. This is done with the &quot;-dec&quot; directive, which takes as a parameter the index of the output stream that should be decoded. Every such directive creates a new loopback decoder, indexed with successive integers starting at zero. These indices should then be used to refer to loopback decoders in complex filtergraph link labels, as described in the documentation for <b>-filter_complex</b>.</p>
<p>Decoding AVOptions can be passed to loopback decoders by placing them before &quot;-dec&quot;, analogously to input/output options.</p>
<p>E.g. the following example:</p>

<pre>        ffmpeg -i INPUT                                        \
          -map 0:v:0 -c:v libx264 -crf 45 -f null -            \
          -threads 3 -dec 0:0                                  \
          -filter_complex '[0:v][dec:0]hstack[stack]'          \
          -map '[stack]' -c:v ffv1 OUTPUT
</pre>
<p>reads an input video and</p>
<ul> <li>(line 2) encodes it with &quot;libx264&quot; at low quality;</li> <li>(line 3) decodes this encoded stream using 3 threads;</li> <li>(line 4) places decoded video side by side with the original input video;</li> <li>(line 5) combined video is then losslessly encoded and written into <i>OUTPUT</i>.</li>
</ul>
<p>Such a transcoding pipeline can be represented with the following diagram:</p>

<pre>        ┌──────────┬───────────────┐
        │ demuxer  │               │   ┌─────────┐            ┌─────────┐    ┌────────────────────┐
        ╞══════════╡ video stream  │   │  video  │            │  video  │    │ null muxer         │
        │   INPUT  │               ├──►│ decoder ├──┬────────►│ encoder ├─┬─►│(discards its input)│
        │          │               │   └─────────┘  │         │(libx264)│ │  └────────────────────┘
        └──────────┴───────────────┘                │         └─────────┘ │
                                         ╭───────◄──╯   ┌─────────┐       │
                                         │              │loopback │       │
                                         │ ╭─────◄──────┤ decoder ├────◄──╯
                                         │ │            └─────────┘
                                         │ │
                                         │ │
                                         │ │  ┌───────────────────┐
                                         │ │  │complex filtergraph│
                                         │ │  ╞═══════════════════╡
                                         │ │  │  ┌─────────────┐  │
                                         ╰─╫─►├─►│   hstack    ├─►├╮
                                           ╰─►├─►│             │  ││
                                              │  └─────────────┘  ││
                                              └───────────────────┘│
                                                                   │
        ┌──────────┬───────────────┐  ┌─────────┐                  │
        │ muxer    │               │  │  video  │                  │
        ╞══════════╡ video stream  │◄─┤ encoder ├───────◄──────────╯
        │  OUTPUT  │               │  │ (ffv1)  │
        │          │               │  └─────────┘
        └──────────┴───────────────┘
</pre> <h2>STREAM SELECTION</h2>
<p><b>ffmpeg</b> provides the &quot;-map&quot; option for manual control of stream selection in each output file. Users can skip &quot;-map&quot; and let ffmpeg perform automatic stream selection as described below. The &quot;-vn / -an / -sn / -dn&quot; options can be used to skip inclusion of video, audio, subtitle and data streams respectively, whether manually mapped or automatically selected, except for those streams which are outputs of complex filtergraphs.</p> <h3>Description</h3>
<p>The sub-sections that follow describe the various rules that are involved in stream selection. The examples that follow next show how these rules are applied in practice.</p>
<p>While every effort is made to accurately reflect the behavior of the program, FFmpeg is under continuous development and the code may have changed since the time of this writing.</p>
<p><i>Automatic stream selection</i></p>
<p>In the absence of any map options for a particular output file, ffmpeg inspects the output format to check which type of streams can be included in it, viz. video, audio and/or subtitles. For each acceptable stream type, ffmpeg will pick one stream, when available, from among all the inputs.</p>
<p>It will select that stream based upon the following criteria:</p>
<ul> <li>for video, it is the stream with the highest resolution,</li> <li>for audio, it is the stream with the most channels,</li> <li>for subtitles, it is the first subtitle stream found but there's a caveat. The output format's default subtitle encoder can be either text-based or image-based, and only a subtitle stream of the same type will be chosen.</li>
</ul>
<p>In the case where several streams of the same type rate equally, the stream with the lowest index is chosen.</p>
<p>Data or attachment streams are not automatically selected and can only be included using &quot;-map&quot;.</p>
<p><i>Manual stream selection</i></p>
<p>When &quot;-map&quot; is used, only user-mapped streams are included in that output file, with one possible exception for filtergraph outputs described below.</p>
<p><i>Complex filtergraphs</i></p>
<p>If there are any complex filtergraph output streams with unlabeled pads, they will be added to the first output file. This will lead to a fatal error if the stream type is not supported by the output format. In the absence of the map option, the inclusion of these streams leads to the automatic stream selection of their types being skipped. If map options are present, these filtergraph streams are included in addition to the mapped streams.</p>
<p>Complex filtergraph output streams with labeled pads must be mapped once and exactly once.</p>
<p><i>Stream handling</i></p>
<p>Stream handling is independent of stream selection, with an exception for subtitles described below. Stream handling is set via the &quot;-codec&quot; option addressed to streams within a specific <i>output</i> file. In particular, codec options are applied by ffmpeg after the stream selection process and thus do not influence the latter. If no &quot;-codec&quot; option is specified for a stream type, ffmpeg will select the default encoder registered by the output file muxer.</p>
<p>An exception exists for subtitles. If a subtitle encoder is specified for an output file, the first subtitle stream found of any type, text or image, will be included. ffmpeg does not validate if the specified encoder can convert the selected stream or if the converted stream is acceptable within the output format. This applies generally as well: when the user sets an encoder manually, the stream selection process cannot check if the encoded stream can be muxed into the output file. If it cannot, ffmpeg will abort and <i>all</i> output files will fail to be processed.</p> <h3>Examples</h3>
<p>The following examples illustrate the behavior, quirks and limitations of ffmpeg's stream selection methods.</p>
<p>They assume the following three input files.</p>

<pre>        input file 'A.avi'
              stream 0: video 640x360
              stream 1: audio 2 channels
        
        input file 'B.mp4'
              stream 0: video 1920x1080
              stream 1: audio 2 channels
              stream 2: subtitles (text)
              stream 3: audio 5.1 channels
              stream 4: subtitles (text)
        
        input file 'C.mkv'
              stream 0: video 1280x720
              stream 1: audio 2 channels
              stream 2: subtitles (image)
</pre>
<p>Example: automatic stream selection</p>

<pre>        ffmpeg -i A.avi -i B.mp4 out1.mkv out2.wav -map 1:a -c:a copy out3.mov
</pre>
<p>There are three output files specified, and for the first two, no &quot;-map&quot; options are set, so ffmpeg will select streams for these two files automatically.</p>
<p><i>out1.mkv</i> is a Matroska container file and accepts video, audio and subtitle streams, so ffmpeg will try to select one of each type.For video, it will select &quot;stream 0&quot; from <i>B.mp4</i>, which has the highest resolution among all the input video streams.For audio, it will select &quot;stream 3&quot; from <i>B.mp4</i>, since it has the greatest number of channels.For subtitles, it will select &quot;stream 2&quot; from <i>B.mp4</i>, which is the first subtitle stream from among <i>A.avi</i> and <i>B.mp4</i>.</p>
<p><i>out2.wav</i> accepts only audio streams, so only &quot;stream 3&quot; from <i>B.mp4</i> is selected.</p>
<p>For <i>out3.mov</i>, since a &quot;-map&quot; option is set, no automatic stream selection will occur. The &quot;-map 1:a&quot; option will select all audio streams from the second input <i>B.mp4</i>. No other streams will be included in this output file.</p>
<p>For the first two outputs, all included streams will be transcoded. The encoders chosen will be the default ones registered by each output format, which may not match the codec of the selected input streams.</p>
<p>For the third output, codec option for audio streams has been set to &quot;copy&quot;, so no decoding-filtering-encoding operations will occur, or <i>can</i> occur. Packets of selected streams shall be conveyed from the input file and muxed within the output file.</p>
<p>Example: automatic subtitles selection</p>

<pre>        ffmpeg -i C.mkv out1.mkv -c:s dvdsub -an out2.mkv
</pre>
<p>Although <i>out1.mkv</i> is a Matroska container file which accepts subtitle streams, only a video and audio stream shall be selected. The subtitle stream of <i>C.mkv</i> is image-based and the default subtitle encoder of the Matroska muxer is text-based, so a transcode operation for the subtitles is expected to fail and hence the stream isn't selected. However, in <i>out2.mkv</i>, a subtitle encoder is specified in the command and so, the subtitle stream is selected, in addition to the video stream. The presence of &quot;-an&quot; disables audio stream selection for <i>out2.mkv</i>.</p>
<p>Example: unlabeled filtergraph outputs</p>

<pre>        ffmpeg -i A.avi -i C.mkv -i B.mp4 -filter_complex &quot;overlay&quot; out1.mp4 out2.srt
</pre>
<p>A filtergraph is setup here using the &quot;-filter_complex&quot; option and consists of a single video filter. The &quot;overlay&quot; filter requires exactly two video inputs, but none are specified, so the first two available video streams are used, those of <i>A.avi</i> and <i>C.mkv</i>. The output pad of the filter has no label and so is sent to the first output file <i>out1.mp4</i>. Due to this, automatic selection of the video stream is skipped, which would have selected the stream in <i>B.mp4</i>. The audio stream with most channels viz. &quot;stream 3&quot; in <i>B.mp4</i>, is chosen automatically. No subtitle stream is chosen however, since the MP4 format has no default subtitle encoder registered, and the user hasn't specified a subtitle encoder.</p>
<p>The 2nd output file, <i>out2.srt</i>, only accepts text-based subtitle streams. So, even though the first subtitle stream available belongs to <i>C.mkv</i>, it is image-based and hence skipped. The selected stream, &quot;stream 2&quot; in <i>B.mp4</i>, is the first text-based subtitle stream.</p>
<p>Example: labeled filtergraph outputs</p>

<pre>        ffmpeg -i A.avi -i B.mp4 -i C.mkv -filter_complex &quot;[1:v]hue=s=0[outv];overlay;aresample&quot; \
               -map '[outv]' -an        out1.mp4 \
                                        out2.mkv \
               -map '[outv]' -map 1:a:0 out3.mkv
</pre>
<p>The above command will fail, as the output pad labelled &quot;[outv]&quot; has been mapped twice. None of the output files shall be processed.</p>

<pre>        ffmpeg -i A.avi -i B.mp4 -i C.mkv -filter_complex &quot;[1:v]hue=s=0[outv];overlay;aresample&quot; \
               -an        out1.mp4 \
                          out2.mkv \
               -map 1:a:0 out3.mkv
</pre>
<p>This command above will also fail as the hue filter output has a label, &quot;[outv]&quot;, and hasn't been mapped anywhere.</p>
<p>The command should be modified as follows,</p>

<pre>        ffmpeg -i A.avi -i B.mp4 -i C.mkv -filter_complex &quot;[1:v]hue=s=0,split=2[outv1][outv2];overlay;aresample&quot; \
                -map '[outv1]' -an        out1.mp4 \
                                          out2.mkv \
                -map '[outv2]' -map 1:a:0 out3.mkv
</pre>
<p>The video stream from <i>B.mp4</i> is sent to the hue filter, whose output is cloned once using the split filter, and both outputs labelled. Then a copy each is mapped to the first and third output files.</p>
<p>The overlay filter, requiring two video inputs, uses the first two unused video streams. Those are the streams from <i>A.avi</i> and <i>C.mkv</i>. The overlay output isn't labelled, so it is sent to the first output file <i>out1.mp4</i>, regardless of the presence of the &quot;-map&quot; option.</p>
<p>The aresample filter is sent the first unused audio stream, that of <i>A.avi</i>. Since this filter output is also unlabelled, it too is mapped to the first output file. The presence of &quot;-an&quot; only suppresses automatic or manual stream selection of audio streams, not outputs sent from filtergraphs. Both these mapped streams shall be ordered before the mapped stream in <i>out1.mp4</i>.</p>
<p>The video, audio and subtitle streams mapped to &quot;out2.mkv&quot; are entirely determined by automatic stream selection.</p>
<p><i>out3.mkv</i> consists of the cloned video output from the hue filter and the first audio stream from <i>B.mp4</i>.</p> <h2>OPTIONS</h2>
<p>All the numerical options, if not specified otherwise, accept a string representing a number as input, which may be followed by one of the SI unit prefixes, for example: 'K', 'M', or 'G'.</p>
<p>If 'i' is appended to the SI unit prefix, the complete prefix will be interpreted as a unit prefix for binary multiples, which are based on powers of 1024 instead of powers of 1000. Appending 'B' to the SI unit prefix multiplies the value by 8. This allows using, for example: 'KB', 'MiB', 'G' and 'B' as number suffixes.</p>
<p>Options which do not take arguments are boolean options, and set the corresponding value to true. They can be set to false by prefixing the option name with &quot;no&quot;. For example using &quot;-nofoo&quot; will set the boolean option with name &quot;foo&quot; to false.</p>
<p>Options that take arguments support a special syntax where the argument given on the command line is interpreted as a path to the file from which the actual argument value is loaded. To use this feature, add a forward slash '/' immediately before the option name (after the leading dash). E.g.</p>

<pre>        ffmpeg -i INPUT -/filter:v filter.script OUTPUT
</pre>
<p>will load a filtergraph description from the file named <i>filter.script</i>.</p> <h3>Stream specifiers</h3>
<p>Some options are applied per-stream, e.g. bitrate or codec. Stream specifiers are used to precisely specify which stream(s) a given option belongs to.</p>
<p>A stream specifier is a string generally appended to the option name and separated from it by a colon. E.g. &quot;-codec:a:1 ac3&quot; contains the &quot;a:1&quot; stream specifier, which matches the second audio stream. Therefore, it would select the ac3 codec for the second audio stream.</p>
<p>A stream specifier can match several streams, so that the option is applied to all of them. E.g. the stream specifier in &quot;-b:a 128k&quot; matches all audio streams.</p>
<p>An empty stream specifier matches all streams. For example, &quot;-codec copy&quot; or &quot;-codec: copy&quot; would copy all the streams without reencoding.</p>
<p>Possible forms of stream specifiers are:</p>
<dl> 
<dt><i>stream_index</i></dt> 
<dd>Matches the stream with this index. E.g. &quot;-threads:1 4&quot; would set the thread count for the second stream to 4. If <i>stream_index</i> is used as an additional stream specifier (see below), then it selects stream number <i>stream_index</i> from the matching streams. Stream numbering is based on the order of the streams as detected by libavformat except when a stream group specifier or program ID is also specified. In this case it is based on the ordering of the streams in the group or program.</dd> 
<dt><i>stream_type</i><b>[:</b><i>additional_stream_specifier</i><b>]</b></dt> 
<dd><i>stream_type</i> is one of following: 'v' or 'V' for video, 'a' for audio, 's' for subtitle, 'd' for data, and 't' for attachments. 'v' matches all video streams, 'V' only matches video streams which are not attached pictures, video thumbnails or cover arts. If <i>additional_stream_specifier</i> is used, then it matches streams which both have this type and match the <i>additional_stream_specifier</i>. Otherwise, it matches all streams of the specified type.</dd> 
<dt><b>g:</b><i>group_specifier</i><b>[:</b><i>additional_stream_specifier</i><b>]</b></dt> 
<dd>Matches streams which are in the group with the specifier <i>group_specifier</i>. if <i>additional_stream_specifier</i> is used, then it matches streams which both are part of the group and match the <i>additional_stream_specifier</i>. <i>group_specifier</i> may be one of the following:</dd>
</dl> <dl> 
<dt><i>group_index</i></dt> 
<dd>Match the stream with this group index.</dd> 
<dt><b>#</b><i>group_id</i> <b>or i:</b><i>group_id</i></dt> 
<dd>Match the stream with this group id.</dd>
</dl> 
<dl> 
<dt><b>p:</b><i>program_id</i><b>[:</b><i>additional_stream_specifier</i><b>]</b></dt> 
<dd>Matches streams which are in the program with the id <i>program_id</i>. If <i>additional_stream_specifier</i> is used, then it matches streams which both are part of the program and match the <i>additional_stream_specifier</i>.</dd> 
<dt><b>#</b><i>stream_id</i> <b>or i:</b><i>stream_id</i></dt> 
<dd>Match the stream by stream id (e.g. PID in MPEG-TS container).</dd> 
<dt><b>m:</b><i>key</i><b>[:</b><i>value</i><b>]</b></dt> 
<dd>Matches streams with the metadata tag <i>key</i> having the specified value. If <i>value</i> is not given, matches streams that contain the given tag with any value. The colon character ':' in <i>key</i> or <i>value</i> needs to be backslash-escaped.</dd> 
<dt><b>disp:</b><i>dispositions</i><b>[:</b><i>additional_stream_specifier</i><b>]</b></dt> 
<dd>Matches streams with the given disposition(s). <i>dispositions</i> is a list of one or more dispositions (as printed by the <b>-dispositions</b> option) joined with '+'.</dd> 
<dt><b>u</b></dt> 
<dd>Matches streams with usable configuration, the codec must be defined and the essential information such as video dimension or audio sample rate must be present. <p>Note that in <b>ffmpeg</b>, matching by metadata will only work properly for input files.</p> </dd>
</dl> <h3>Generic options</h3>
<p>These options are shared amongst the ff* tools.</p>
<dl> 
<dt><b>-L, -license</b></dt> 
<dd>Show license.</dd> 
<dt><b>-h, -?, -help, --help [</b><i>arg</i><b>]</b></dt> 
<dd>Show help. An optional parameter may be specified to print help about a specific item. If no argument is specified, only basic (non advanced) tool options are shown. <p>Possible values of <i>arg</i> are:</p> </dd>
</dl> <dl> 
<dt><b>long</b></dt> 
<dd>Print advanced tool options in addition to the basic tool options.</dd> 
<dt><b>full</b></dt> 
<dd>Print complete list of options, including shared and private options for encoders, decoders, demuxers, muxers, filters, etc.</dd> 
<dt><b>decoder=</b><i>decoder_name</i></dt> 
<dd>Print detailed information about the decoder named <i>decoder_name</i>. Use the <b>-decoders</b> option to get a list of all decoders.</dd> 
<dt><b>encoder=</b><i>encoder_name</i></dt> 
<dd>Print detailed information about the encoder named <i>encoder_name</i>. Use the <b>-encoders</b> option to get a list of all encoders.</dd> 
<dt><b>demuxer=</b><i>demuxer_name</i></dt> 
<dd>Print detailed information about the demuxer named <i>demuxer_name</i>. Use the <b>-formats</b> option to get a list of all demuxers and muxers.</dd> 
<dt><b>muxer=</b><i>muxer_name</i></dt> 
<dd>Print detailed information about the muxer named <i>muxer_name</i>. Use the <b>-formats</b> option to get a list of all muxers and demuxers.</dd> 
<dt><b>filter=</b><i>filter_name</i></dt> 
<dd>Print detailed information about the filter named <i>filter_name</i>. Use the <b>-filters</b> option to get a list of all filters.</dd> 
<dt><b>bsf=</b><i>bitstream_filter_name</i></dt> 
<dd>Print detailed information about the bitstream filter named <i>bitstream_filter_name</i>. Use the <b>-bsfs</b> option to get a list of all bitstream filters.</dd> 
<dt><b>protocol=</b><i>protocol_name</i></dt> 
<dd>Print detailed information about the protocol named <i>protocol_name</i>. Use the <b>-protocols</b> option to get a list of all protocols.</dd>
</dl> 
<dl> 
<dt><b>-version</b></dt> 
<dd>Show version.</dd> 
<dt><b>-buildconf</b></dt> 
<dd>Show the build configuration, one option per line.</dd> 
<dt><b>-formats</b></dt> 
<dd>Show available formats (including devices).</dd> 
<dt><b>-demuxers</b></dt> 
<dd>Show available demuxers.</dd> 
<dt><b>-muxers</b></dt> 
<dd>Show available muxers.</dd> 
<dt><b>-devices</b></dt> 
<dd>Show available devices.</dd> 
<dt><b>-codecs</b></dt> 
<dd>Show all codecs known to libavcodec. <p>Note that the term 'codec' is used throughout this documentation as a shortcut for what is more correctly called a media bitstream format.</p> </dd> 
<dt><b>-decoders</b></dt> 
<dd>Show available decoders.</dd> 
<dt><b>-encoders</b></dt> 
<dd>Show all available encoders.</dd> 
<dt><b>-bsfs</b></dt> 
<dd>Show available bitstream filters.</dd> 
<dt><b>-protocols</b></dt> 
<dd>Show available protocols.</dd> 
<dt><b>-filters</b></dt> 
<dd>Show available libavfilter filters.</dd> 
<dt><b>-pix_fmts</b></dt> 
<dd>Show available pixel formats.</dd> 
<dt><b>-sample_fmts</b></dt> 
<dd>Show available sample formats.</dd> 
<dt><b>-layouts</b></dt> 
<dd>Show channel names and standard channel layouts.</dd> 
<dt><b>-dispositions</b></dt> 
<dd>Show stream dispositions.</dd> 
<dt><b>-colors</b></dt> 
<dd>Show recognized color names.</dd> 
<dt><b>-sources</b> <i>device</i><b>[,</b><i>opt1</i><b>=</b><i>val1</i><b>[,</b><i>opt2</i><b>=</b><i>val2</i><b>]...]</b></dt> 
<dd>Show autodetected sources of the input device. Some devices may provide system-dependent source names that cannot be autodetected. The returned list cannot be assumed to be always complete.  <pre>        ffmpeg -sources pulse,server=192.168.0.4
    </pre> </dd> 
<dt><b>-sinks</b> <i>device</i><b>[,</b><i>opt1</i><b>=</b><i>val1</i><b>[,</b><i>opt2</i><b>=</b><i>val2</i><b>]...]</b></dt> 
<dd>Show autodetected sinks of the output device. Some devices may provide system-dependent sink names that cannot be autodetected. The returned list cannot be assumed to be always complete.  <pre>        ffmpeg -sinks pulse,server=192.168.0.4
    </pre> </dd> 
<dt><b>-loglevel [</b><i>flags</i><b>+]</b><i>loglevel</i> <b>| -v [</b><i>flags</i><b>+]</b><i>loglevel</i></dt> 
<dd>Set logging level and flags used by the library. <p>The optional <i>flags</i> prefix can consist of the following values:</p> </dd>
</dl> <dl> 
<dt><b>repeat</b></dt> 
<dd>Indicates that repeated log output should not be compressed to the first line and the &quot;Last message repeated n times&quot; line will be omitted.</dd> 
<dt><b>level</b></dt> 
<dd>Indicates that log output should add a &quot;[level]&quot; prefix to each message line. This can be used as an alternative to log coloring, e.g. when dumping the log to file.</dd> 
<dt><b>time</b></dt> 
<dd>Indicates that log lines should be prefixed with time information.</dd> 
<dt><b>datetime</b></dt> 
<dd>Indicates that log lines should be prefixed with date and time information.</dd>
</dl> <p>Flags can also be used alone by adding a '+'/'-' prefix to set/reset a single flag without affecting other <i>flags</i> or changing <i>loglevel</i>. When setting both <i>flags</i> and <i>loglevel</i>, a '+' separator is expected between the last <i>flags</i> value and before <i>loglevel</i>.</p>
<p><i>loglevel</i> is a string or a number containing one of the following values:</p>
<dl> 
<dt><b>quiet, -8</b></dt> 
<dd>Show nothing at all; be silent.</dd> 
<dt><b>panic, 0</b></dt> 
<dd>Only show fatal errors which could lead the process to crash, such as an assertion failure. This is not currently used for anything.</dd> 
<dt><b>fatal, 8</b></dt> 
<dd>Only show fatal errors. These are errors after which the process absolutely cannot continue.</dd> 
<dt><b>error, 16</b></dt> 
<dd>Show all errors, including ones which can be recovered from.</dd> 
<dt><b>warning, 24</b></dt> 
<dd>Show all warnings and errors. Any message related to possibly incorrect or unexpected events will be shown.</dd> 
<dt><b>info, 32</b></dt> 
<dd>Show informative messages during processing. This is in addition to warnings and errors. This is the default value.</dd> 
<dt><b>verbose, 40</b></dt> 
<dd>Same as &quot;info&quot;, except more verbose.</dd> 
<dt><b>debug, 48</b></dt> 
<dd>Show everything, including debugging information.</dd> 
<dt><b>trace, 56</b></dt> 

</dl> <p>For example to enable repeated log output, add the &quot;level&quot; prefix, and set <i>loglevel</i> to &quot;verbose&quot;:</p>

<pre>        ffmpeg -loglevel repeat+level+verbose -i input output
</pre>
<p>Another example that enables repeated log output without affecting current state of &quot;level&quot; prefix flag or <i>loglevel</i>:</p>

<pre>        ffmpeg [...] -loglevel +repeat
</pre>
<p>By default the program logs to stderr. If coloring is supported by the terminal, colors are used to mark errors and warnings. Log coloring can be disabled setting the environment variable <b>AV_LOG_FORCE_NOCOLOR</b>, or can be forced setting the environment variable <b>AV_LOG_FORCE_COLOR</b>.</p> <dl> 
<dt><b>-report</b></dt> 
<dd>Dump full command line and log output to a file named &quot;<i>program</i>-<i>YYYYMMDD</i>-<i>HHMMSS</i>.log&quot; in the current directory. This file can be useful for bug reports. It also implies &quot;-loglevel debug&quot;. <p>Setting the environment variable <b>FFREPORT</b> to any value has the same effect. If the value is a ':'-separated key=value sequence, these options will affect the report; option values must be escaped if they contain special characters or the options delimiter ':' (see the ``Quoting and escaping'' section in the ffmpeg-utils manual).</p> <p>The following options are recognized:</p> </dd>
</dl> <dl> 
<dt><b>file</b></dt> 
<dd>set the file name to use for the report; %p is expanded to the name of the program, %t is expanded to a timestamp, &quot;%%&quot; is expanded to a plain &quot;%&quot;</dd> 
<dt><b>level</b></dt> 
<dd>set the log verbosity level using a numerical value (see &quot;-loglevel&quot;).</dd>
</dl> <p>For example, to output a report to a file named <i>ffreport.log</i> using a log level of 32 (alias for log level &quot;info&quot;):</p>

<pre>        FFREPORT=file=ffreport.log:level=32 ffmpeg -i input output
</pre>
<p>Errors in parsing the environment variable are not fatal, and will not appear in the report.</p> <dl> 
<dt><b>-hide_banner</b></dt> 
<dd>Suppress printing banner. <p>All FFmpeg tools will normally show a copyright notice, build options and library versions. This option can be used to suppress printing this information.</p> </dd> 
<dt><b>-cpuflags flags (</b><i>global</i><b>)</b></dt> 
<dd>Allows setting and clearing cpu flags. This option is intended for testing. Do not use it unless you know what you're doing.  <pre>        ffmpeg -cpuflags -sse+mmx ...
        ffmpeg -cpuflags mmx ...
        ffmpeg -cpuflags 0 ...
    </pre> <p>Possible flags for this option are:</p> </dd>
</dl> <dl> 
<dt><b>x86</b></dt> 

</dl> <dl> 
<dt><b>mmx</b></dt> 
 
<dt><b>mmxext</b></dt> 
 
<dt><b>sse</b></dt> 
 
<dt><b>sse2</b></dt> 
 
<dt><b>sse2slow</b></dt> 
 
<dt><b>sse3</b></dt> 
 
<dt><b>sse3slow</b></dt> 
 
<dt><b>ssse3</b></dt> 
 
<dt><b>atom</b></dt> 
 
<dt><b>sse4.1</b></dt> 
 
<dt><b>sse4.2</b></dt> 
 
<dt><b>avx</b></dt> 
 
<dt><b>avx2</b></dt> 
 
<dt><b>xop</b></dt> 
 
<dt><b>fma3</b></dt> 
 
<dt><b>fma4</b></dt> 
 
<dt><b>3dnow</b></dt> 
 
<dt><b>3dnowext</b></dt> 
 
<dt><b>bmi1</b></dt> 
 
<dt><b>bmi2</b></dt> 
 
<dt><b>cmov</b></dt> 

</dl> 
<dl> 
<dt><b>ARM</b></dt> 

</dl> <dl> 
<dt><b>armv5te</b></dt> 
 
<dt><b>armv6</b></dt> 
 
<dt><b>armv6t2</b></dt> 
 
<dt><b>vfp</b></dt> 
 
<dt><b>vfpv3</b></dt> 
 
<dt><b>neon</b></dt> 
 
<dt><b>setend</b></dt> 

</dl> 
<dl> 
<dt><b>AArch64</b></dt> 

</dl> <dl> 
<dt><b>armv8</b></dt> 
 
<dt><b>vfp</b></dt> 
 
<dt><b>neon</b></dt> 

</dl> 
<dl> 
<dt><b>PowerPC</b></dt> 

</dl> <dl> 
<dt><b>altivec</b></dt> 

</dl> 
<dl> 
<dt><b>Specific Processors</b></dt> 

</dl> <dl> 
<dt><b>pentium2</b></dt> 
 
<dt><b>pentium3</b></dt> 
 
<dt><b>pentium4</b></dt> 
 
<dt><b>k6</b></dt> 
 
<dt><b>k62</b></dt> 
 
<dt><b>athlon</b></dt> 
 
<dt><b>athlonxp</b></dt> 
 
<dt><b>k8</b></dt> 

</dl>  
<dl> 
<dt><b>-cpucount</b> <i>count</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Override detection of CPU count. This option is intended for testing. Do not use it unless you know what you're doing.  <pre>        ffmpeg -cpucount 2
    </pre> </dd> 
<dt><b>-max_alloc</b> <i>bytes</i></dt> 
<dd>Set the maximum size limit for allocating a block on the heap by ffmpeg's family of malloc functions. Exercise <b>extreme caution</b> when using this option. Don't use if you do not understand the full consequence of doing so. Default is INT_MAX.</dd>
</dl> <h3>AVOptions</h3>
<p>These options are provided directly by the libavformat, libavdevice and libavcodec libraries. To see the list of available AVOptions, use the <b>-help</b> option. They are separated into two categories:</p>
<dl> 
<dt><b>generic</b></dt> 
<dd>These options can be set for any container, codec or device. Generic options are listed under AVFormatContext options for containers/devices and under AVCodecContext options for codecs.</dd> 
<dt><b>private</b></dt> 
<dd>These options are specific to the given container, device or codec. Private options are listed under their corresponding containers/devices/codecs.</dd>
</dl>
<p>For example to write an ID3v2.3 header instead of a default ID3v2.4 to an MP3 file, use the <b>id3v2_version</b> private option of the MP3 muxer:</p>

<pre>        ffmpeg -i input.flac -id3v2_version 3 out.mp3
</pre>
<p>All codec AVOptions are per-stream, and thus a stream specifier should be attached to them:</p>

<pre>        ffmpeg -i multichannel.mxf -map 0:v:0 -map 0:a:0 -map 0:a:0 -c:a:0 ac3 -b:a:0 640k -ac:a:1 2 -c:a:1 aac -b:2 128k out.mp4
</pre>
<p>In the above example, a multichannel audio stream is mapped twice for output. The first instance is encoded with codec ac3 and bitrate 640k. The second instance is downmixed to 2 channels and encoded with codec aac. A bitrate of 128k is specified for it using absolute index of the output stream.</p>
<p>Note: the <b>-nooption</b> syntax cannot be used for boolean AVOptions, use <b>-option 0</b>/<b>-option 1</b>.</p>
<p>Note: the old undocumented way of specifying per-stream AVOptions by prepending v/a/s to the options name is now obsolete and will be removed soon.</p> <h3>Main options</h3>
<dl> 
<dt><b>-f</b> <i>fmt</i> <b>(</b><i>input/output</i><b>)</b></dt> 
<dd>Force input or output file format. The format is normally auto detected for input files and guessed from the file extension for output files, so this option is not needed in most cases.</dd> 
<dt><b>-i</b> <i>url</i> <b>(</b><i>input</i><b>)</b></dt> 
<dd>input file url</dd> 
<dt><b>-y (</b><i>global</i><b>)</b></dt> 
<dd>Overwrite output files without asking.</dd> 
<dt><b>-n (</b><i>global</i><b>)</b></dt> 
<dd>Do not overwrite output files, and exit immediately if a specified output file already exists.</dd> 
<dt><b>-stream_loop</b> <i>number</i> <b>(</b><i>input</i><b>)</b></dt> 
<dd>Set number of times input stream shall be looped. Loop 0 means no loop, loop -1 means infinite loop.</dd> 
<dt><b>-recast_media (</b><i>global</i><b>)</b></dt> 
<dd>Allow forcing a decoder of a different media type than the one detected or designated by the demuxer. Useful for decoding media data muxed as data streams.</dd> 
<dt><b>-c[:</b><i>stream_specifier</i><b>]</b> <i>codec</i> <b>(</b><i>input/output,per-stream</i><b>)</b></dt> 
 
<dt><b>-codec[:</b><i>stream_specifier</i><b>]</b> <i>codec</i> <b>(</b><i>input/output,per-stream</i><b>)</b></dt> 
<dd>Select an encoder (when used before an output file) or a decoder (when used before an input file) for one or more streams. <i>codec</i> is the name of a decoder/encoder or a special value &quot;copy&quot; (output only) to indicate that the stream is not to be re-encoded. <p>For example</p>  <pre>        ffmpeg -i INPUT -map 0 -c:v libx264 -c:a copy OUTPUT
    </pre> <p>encodes all video streams with libx264 and copies all audio streams.</p> <p>For each stream, the last matching &quot;c&quot; option is applied, so</p>  <pre>        ffmpeg -i INPUT -map 0 -c copy -c:v:1 libx264 -c:a:137 libvorbis OUTPUT
    </pre> <p>will copy all the streams except the second video, which will be encoded with libx264, and the 138th audio, which will be encoded with libvorbis.</p> </dd> 
<dt><b>-t</b> <i>duration</i> <b>(</b><i>input/output</i><b>)</b></dt> 
<dd>When used as an input option (before &quot;-i&quot;), limit the <i>duration</i> of data read from the input file. <p>When used as an output option (before an output url), stop writing the output after its duration reaches <i>duration</i>.</p> <p><i>duration</i> must be a time duration specification, see <b>the Time duration section in the <a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a>(1) manual</b>.</p> <p>-to and -t are mutually exclusive and -t has priority.</p> </dd> 
<dt><b>-to</b> <i>position</i> <b>(</b><i>input/output</i><b>)</b></dt> 
<dd>Stop writing the output or reading the input at <i>position</i>. <i>position</i> must be a time duration specification, see <b>the Time duration section in the <a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a>(1) manual</b>. <p>-to and -t are mutually exclusive and -t has priority.</p> </dd> 
<dt><b>-fs</b> <i>limit_size</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Set the file size limit, expressed in bytes. No further chunk of bytes is written after the limit is exceeded. The size of the output file is slightly more than the requested file size.</dd> 
<dt><b>-ss</b> <i>position</i> <b>(</b><i>input/output</i><b>)</b></dt> 
<dd>When used as an input option (before &quot;-i&quot;), seeks in this input file to <i>position</i>. Note that in most formats it is not possible to seek exactly, so <b>ffmpeg</b> will seek to the closest seek point before <i>position</i>. When transcoding and <b>-accurate_seek</b> is enabled (the default), this extra segment between the seek point and <i>position</i> will be decoded and discarded. When doing stream copy or when <b>-noaccurate_seek</b> is used, it will be preserved. <p>When used as an output option (before an output url), decodes but discards input until the timestamps reach <i>position</i>.</p> <p><i>position</i> must be a time duration specification, see <b>the Time duration section in the <a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a>(1) manual</b>.</p> </dd> 
<dt><b>-sseof</b> <i>position</i> <b>(</b><i>input</i><b>)</b></dt> 
<dd>Like the &quot;-ss&quot; option but relative to the &quot;end of file&quot;. That is negative values are earlier in the file, 0 is at EOF.</dd> 
<dt><b>-isync</b> <i>input_index</i> <b>(</b><i>input</i><b>)</b></dt> 
<dd>Assign an input as a sync source. <p>This will take the difference between the start times of the target and reference inputs and offset the timestamps of the target file by that difference. The source timestamps of the two inputs should derive from the same clock source for expected results. If &quot;copyts&quot; is set then &quot;start_at_zero&quot; must also be set. If either of the inputs has no starting timestamp then no sync adjustment is made.</p> <p>Acceptable values are those that refer to a valid ffmpeg input index. If the sync reference is the target index itself or <i>-1</i>, then no adjustment is made to target timestamps. A sync reference may not itself be synced to any other input.</p> <p>Default value is <i>-1</i>.</p> </dd> 
<dt><b>-itsoffset</b> <i>offset</i> <b>(</b><i>input</i><b>)</b></dt> 
<dd>Set the input time offset. <p><i>offset</i> must be a time duration specification, see <b>the Time duration section in the <a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a>(1) manual</b>.</p> <p>The offset is added to the timestamps of the input files. Specifying a positive offset means that the corresponding streams are delayed by the time duration specified in <i>offset</i>.</p> </dd> 
<dt><b>-itsscale</b> <i>scale</i> <b>(</b><i>input,per-stream</i><b>)</b></dt> 
<dd>Rescale input timestamps. <i>scale</i> should be a floating point number.</dd> 
<dt><b>-timestamp</b> <i>date</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Set the recording timestamp in the container. <p><i>date</i> must be a date specification, see <b>the Date section in the <a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a>(1) manual</b>.</p> </dd> 
<dt><b>-metadata[:metadata_specifier]</b> <i>key</i><b>=</b><i>value</i> <b>(</b><i>output,per-metadata</i><b>)</b></dt> 
<dd>Set a metadata key/value pair. <p>An optional <i>metadata_specifier</i> may be given to set metadata on streams, chapters or programs. See &quot;-map_metadata&quot; documentation for details.</p> <p>This option overrides metadata set with &quot;-map_metadata&quot;. It is also possible to delete metadata by using an empty value.</p> <p>For example, for setting the title in the output file:</p>  <pre>        ffmpeg -i in.avi -metadata title=&quot;my title&quot; out.flv
    </pre> <p>To set the language of the first audio stream:</p>  <pre>        ffmpeg -i INPUT -metadata:s:a:0 language=eng OUTPUT
    </pre> </dd> 
<dt><b>-disposition[:stream_specifier]</b> <i>value</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Sets the disposition flags for a stream. <p>Default value: by default, all disposition flags are copied from the input stream, unless the output stream this option applies to is fed by a complex filtergraph - in that case no disposition flags are set by default.</p> <p><i>value</i> is a sequence of disposition flags separated by '+' or '-'. A '+' prefix adds the given disposition, '-' removes it. If the first flag is also prefixed with '+' or '-', the resulting disposition is the default value updated by <i>value</i>. If the first flag is not prefixed, the resulting disposition is <i>value</i>. It is also possible to clear the disposition by setting it to 0.</p> <p>If no &quot;-disposition&quot; options were specified for an output file, ffmpeg will automatically set the 'default' disposition flag on the first stream of each type, when there are multiple streams of this type in the output file and no stream of that type is already marked as default.</p> <p>The &quot;-dispositions&quot; option lists the known disposition flags.</p> <p>For example, to make the second audio stream the default stream:</p>  <pre>        ffmpeg -i in.mkv -c copy -disposition:a:1 default out.mkv
    </pre> <p>To make the second subtitle stream the default stream and remove the default disposition from the first subtitle stream:</p>  <pre>        ffmpeg -i in.mkv -c copy -disposition:s:0 0 -disposition:s:1 default out.mkv
    </pre> <p>To add an embedded cover/thumbnail:</p>  <pre>        ffmpeg -i in.mp4 -i IMAGE -map 0 -map 1 -c copy -c:v:1 png -disposition:v:1 attached_pic out.mp4
    </pre> <p>To add the 'original' and remove the 'comment' disposition flag from the first audio stream without removing its other disposition flags:</p>  <pre>        ffmpeg -i in.mkv -c copy -disposition:a:0 +original-comment out.mkv
    </pre> <p>To remove the 'original' and add the 'comment' disposition flag to the first audio stream without removing its other disposition flags:</p>  <pre>        ffmpeg -i in.mkv -c copy -disposition:a:0 -original+comment out.mkv
    </pre> <p>To set only the 'original' and 'comment' disposition flags on the first audio stream (and remove its other disposition flags):</p>  <pre>        ffmpeg -i in.mkv -c copy -disposition:a:0 original+comment out.mkv
    </pre> <p>To remove all disposition flags from the first audio stream:</p>  <pre>        ffmpeg -i in.mkv -c copy -disposition:a:0 0 out.mkv
    </pre> <p>Not all muxers support embedded thumbnails, and those who do, only support a few formats, like JPEG or PNG.</p> </dd> 
<dt><b>-program [title=</b><i>title</i><b>:][program_num=</b><i>program_num</i><b>:]st=</b><i>stream</i><b>[:st=</b><i>stream</i><b>...] (</b><i>output</i><b>)</b></dt> 
<dd>Creates a program with the specified <i>title</i>, <i>program_num</i> and adds the specified <i>stream</i>(s) to it.</dd> 
<dt><b>-stream_group [map=</b><i>input_file_id</i><b>=</b><i>stream_group</i><b>][type=</b><i>type</i><b>:]st=</b><i>stream</i><b>[:st=</b><i>stream</i><b>][:stg=</b><i>stream_group</i><b>][:id=</b><i>stream_group_id</i><b>...] (</b><i>output</i><b>)</b></dt> 
<dd>Creates a stream group of the specified <i>type</i> and <i>stream_group_id</i>, or by <i>map</i>ping an input group, adding the specified <i>stream</i>(s) and/or previously defined <i>stream_group</i>(s) to it. <p><i>type</i> can be one of the following:</p> </dd>
</dl> <dl> 
<dt><b>iamf_audio_element</b></dt> 
<dd>Groups <i>stream</i>s that belong to the same IAMF Audio Element <p>For this group <i>type</i>, the following options are available</p> </dd>
</dl> <dl> 
<dt><b>audio_element_type</b></dt> 
<dd>The Audio Element type. The following values are supported:</dd>
</dl> <dl> 
<dt><b>channel</b></dt> 
<dd>Scalable channel audio representation</dd> 
<dt><b>scene</b></dt> 
<dd>Ambisonics representation</dd>
</dl> 
<dl> 
<dt><b>demixing</b></dt> 
<dd>Demixing information used to reconstruct a scalable channel audio representation. This option must be separated from the rest with a ',', and takes the following key=value options</dd>
</dl> <dl> 
<dt><b>parameter_id</b></dt> 
<dd>An identifier parameters blocks in frames may refer to</dd> 
<dt><b>dmixp_mode</b></dt> 
<dd>A pre-defined combination of demixing parameters</dd>
</dl> 
<dl> 
<dt><b>recon_gain</b></dt> 
<dd>Recon gain information used to reconstruct a scalable channel audio representation. This option must be separated from the rest with a ',', and takes the following key=value options</dd>
</dl> <dl> 
<dt><b>parameter_id</b></dt> 
<dd>An identifier parameters blocks in frames may refer to</dd>
</dl> 
<dl> 
<dt><b>layer</b></dt> 
<dd>A layer defining a Channel Layout in the Audio Element. This option must be separated from the rest with a ','. Several ',' separated entries can be defined, and at least one must be set. <p>It takes the following &quot;:&quot;-separated key=value options</p> </dd>
</dl> <dl> 
<dt><b>ch_layout</b></dt> 
<dd>The layer's channel layout</dd> 
<dt><b>flags</b></dt> 
<dd>The following flags are available:</dd>
</dl> <dl> 
<dt><b>recon_gain</b></dt> 
<dd>Whether to signal if recon_gain is present as metadata in parameter blocks within frames</dd>
</dl> 
<dl> 
<dt><b>output_gain</b></dt> 
 
<dt><b>output_gain_flags</b></dt> 
<dd>Which channels output_gain applies to. The following flags are available:</dd>
</dl> <dl> 
<dt><b>FL</b></dt> 
 
<dt><b>FR</b></dt> 
 
<dt><b>BL</b></dt> 
 
<dt><b>BR</b></dt> 
 
<dt><b>TFL</b></dt> 
 
<dt><b>TFR</b></dt> 

</dl> 
<dl> 
<dt><b>ambisonics_mode</b></dt> 
<dd>The ambisonics mode. This has no effect if audio_element_type is set to channel. <p>The following values are supported:</p> </dd>
</dl> <dl> 
<dt><b>mono</b></dt> 
<dd>Each ambisonics channel is coded as an individual mono stream in the group</dd>
</dl>  
<dl> 
<dt><b>default_w</b></dt> 
<dd>Default weight value</dd>
</dl> 
<dl> 
<dt><b>iamf_mix_presentation</b></dt> 
<dd>Groups <i>stream</i>s that belong to all IAMF Audio Element the same IAMF Mix Presentation references <p>For this group <i>type</i>, the following options are available</p> </dd>
</dl> <dl> 
<dt><b>submix</b></dt> 
<dd>A sub-mix within the Mix Presentation. This option must be separated from the rest with a ','. Several ',' separated entries can be defined, and at least one must be set. <p>It takes the following &quot;:&quot;-separated key=value options</p> </dd>
</dl> <dl> 
<dt><b>parameter_id</b></dt> 
<dd>An identifier parameters blocks in frames may refer to, for post-processing the mixed audio signal to generate the audio signal for playback</dd> 
<dt><b>parameter_rate</b></dt> 
<dd>The sample rate duration fields in parameters blocks in frames that refer to this <i>parameter_id</i> are expressed as</dd> 
<dt><b>default_mix_gain</b></dt> 
<dd>Default mix gain value to apply when there are no parameter blocks sharing the same <i>parameter_id</i> for a given frame</dd> 
<dt><b>element</b></dt> 
<dd>References an Audio Element used in this Mix Presentation to generate the final output audio signal for playback. This option must be separated from the rest with a '|'. Several '|' separated entries can be defined, and at least one must be set. <p>It takes the following &quot;:&quot;-separated key=value options:</p> </dd>
</dl> <dl> 
<dt><b>stg</b></dt> 
<dd>The <i>stream_group_id</i> for an Audio Element which this sub-mix refers to</dd> 
<dt><b>parameter_id</b></dt> 
<dd>An identifier parameters blocks in frames may refer to, for applying any processing to the referenced and rendered Audio Element before being summed with other processed Audio Elements</dd> 
<dt><b>parameter_rate</b></dt> 
<dd>The sample rate duration fields in parameters blocks in frames that refer to this <i>parameter_id</i> are expressed as</dd> 
<dt><b>default_mix_gain</b></dt> 
<dd>Default mix gain value to apply when there are no parameter blocks sharing the same <i>parameter_id</i> for a given frame</dd> 
<dt><b>annotations</b></dt> 
<dd>A key=value string describing the sub-mix element where &quot;key&quot; is a string conforming to BCP-47 that specifies the language for the &quot;value&quot; string. &quot;key&quot; must be the same as the one in the mix's <i>annotations</i></dd> 
<dt><b>headphones_rendering_mode</b></dt> 
<dd>Indicates whether the input channel-based Audio Element is rendered to stereo loudspeakers or spatialized with a binaural renderer when played back on headphones. This has no effect if the referenced Audio Element's <i>audio_element_type</i> is set to channel. <p>The following values are supported:</p> </dd>
</dl> <dl> 
<dt><b>stereo</b></dt> 
 
<dt><b>binaural</b></dt> 

</dl>  
<dl> 
<dt><b>layout</b></dt> 
<dd>Specifies the layouts for this sub-mix on which the loudness information was measured. This option must be separated from the rest with a '|'. Several '|' separated entries can be defined, and at least one must be set. <p>It takes the following &quot;:&quot;-separated key=value options:</p> </dd>
</dl> <dl> 
<dt><b>layout_type</b></dt> 

</dl> <dl> 
<dt><b>loudspeakers</b></dt> 
<dd>The layout follows the loudspeaker sound system convention of ITU-2051-3.</dd> 
<dt><b>binaural</b></dt> 
<dd>The layout is binaural.</dd>
</dl> 
<dl> 
<dt><b>sound_system</b></dt> 
<dd>Channel layout matching one of Sound Systems A to J of ITU-2051-3, plus 7.1.2 and 3.1.2 This has no effect if <i>layout_type</i> is set to binaural.</dd> 
<dt><b>integrated_loudness</b></dt> 
<dd>The program integrated loudness information, as defined in ITU-1770-4.</dd> 
<dt><b>digital_peak</b></dt> 
<dd>The digital (sampled) peak value of the audio signal, as defined in ITU-1770-4.</dd> 
<dt><b>true_peak</b></dt> 
<dd>The true peak of the audio signal, as defined in ITU-1770-4.</dd> 
<dt><b>dialog_anchored_loudness</b></dt> 
<dd>The Dialogue loudness information, as defined in ITU-1770-4.</dd> 
<dt><b>album_anchored_loudness</b></dt> 
<dd>The Album loudness information, as defined in ITU-1770-4.</dd>
</dl>  
<dl> 
<dt><b>annotations</b></dt> 
<dd>A key=value string string describing the mix where &quot;key&quot; is a string conforming to BCP-47 that specifies the language for the &quot;value&quot; string. &quot;key&quot; must be the same as the ones in all sub-mix element's <i>annotations</i>s</dd>
</dl>  <p>E.g. to create an scalable 5.1 IAMF file from several WAV input files</p>

<pre>        ffmpeg -i front.wav -i back.wav -i center.wav -i lfe.wav
        -map 0:0 -map 1:0 -map 2:0 -map 3:0 -c:a opus
        -stream_group type=iamf_audio_element:id=1:st=0:st=1:st=2:st=3,
        demixing=parameter_id=998,
        recon_gain=parameter_id=101,
        layer=ch_layout=stereo,
        layer=ch_layout=5.1(side),
        -stream_group type=iamf_mix_presentation:id=2:stg=0:annotations=en-us=Mix_Presentation,
        submix=parameter_id=100:parameter_rate=48000|element=stg=0:parameter_id=100:annotations=en-us=Scalable_Submix|layout=sound_system=stereo|layout=sound_system=5.1(side)
        -streamid 0:0 -streamid 1:1 -streamid 2:2 -streamid 3:3 output.iamf
</pre>
<p>To copy the two stream groups (Audio Element and Mix Presentation) from an input IAMF file with four streams into an mp4 output</p>

<pre>        ffmpeg -i input.iamf -c:a copy -stream_group map=0=0:st=0:st=1:st=2:st=3 -stream_group map=0=1:stg=0
        -streamid 0:0 -streamid 1:1 -streamid 2:2 -streamid 3:3 output.mp4
</pre> <dl> 
<dt><b>-target</b> <i>type</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Specify target file type (&quot;vcd&quot;, &quot;svcd&quot;, &quot;dvd&quot;, &quot;dv&quot;, &quot;dv50&quot;). <i>type</i> may be prefixed with &quot;pal-&quot;, &quot;ntsc-&quot; or &quot;film-&quot; to use the corresponding standard. All the format options (bitrate, codecs, buffer sizes) are then set automatically. You can just type:  <pre>        ffmpeg -i myfile.avi -target vcd /tmp/vcd.mpg
    </pre> <p>Nevertheless you can specify additional options as long as you know they do not conflict with the standard, as in:</p>  <pre>        ffmpeg -i myfile.avi -target vcd -bf 2 /tmp/vcd.mpg
    </pre> <p>The parameters set for each target are as follows.</p> <p><b>VCD</b></p>  <pre>        &lt;pal&gt;:
        -f vcd -muxrate 1411200 -muxpreload 0.44 -packetsize 2324
        -s 352x288 -r 25
        -codec:v mpeg1video -g 15 -b:v 1150k -maxrate:v 1150k -minrate:v 1150k -bufsize:v 327680
        -ar 44100 -ac 2
        -codec:a mp2 -b:a 224k
        
        &lt;ntsc&gt;:
        -f vcd -muxrate 1411200 -muxpreload 0.44 -packetsize 2324
        -s 352x240 -r 30000/1001
        -codec:v mpeg1video -g 18 -b:v 1150k -maxrate:v 1150k -minrate:v 1150k -bufsize:v 327680
        -ar 44100 -ac 2
        -codec:a mp2 -b:a 224k
        
        &lt;film&gt;:
        -f vcd -muxrate 1411200 -muxpreload 0.44 -packetsize 2324
        -s 352x240 -r 24000/1001
        -codec:v mpeg1video -g 18 -b:v 1150k -maxrate:v 1150k -minrate:v 1150k -bufsize:v 327680
        -ar 44100 -ac 2
        -codec:a mp2 -b:a 224k
    </pre> <p><b>SVCD</b></p>  <pre>        &lt;pal&gt;:
        -f svcd -packetsize 2324
        -s 480x576 -pix_fmt yuv420p -r 25
        -codec:v mpeg2video -g 15 -b:v 2040k -maxrate:v 2516k -minrate:v 0 -bufsize:v 1835008 -scan_offset 1
        -ar 44100
        -codec:a mp2 -b:a 224k
        
        &lt;ntsc&gt;:
        -f svcd -packetsize 2324
        -s 480x480 -pix_fmt yuv420p -r 30000/1001
        -codec:v mpeg2video -g 18 -b:v 2040k -maxrate:v 2516k -minrate:v 0 -bufsize:v 1835008 -scan_offset 1
        -ar 44100
        -codec:a mp2 -b:a 224k
        
        &lt;film&gt;:
        -f svcd -packetsize 2324
        -s 480x480 -pix_fmt yuv420p -r 24000/1001
        -codec:v mpeg2video -g 18 -b:v 2040k -maxrate:v 2516k -minrate:v 0 -bufsize:v 1835008 -scan_offset 1
        -ar 44100
        -codec:a mp2 -b:a 224k
    </pre> <p><b>DVD</b></p>  <pre>        &lt;pal&gt;:
        -f dvd -muxrate 10080k -packetsize 2048
        -s 720x576 -pix_fmt yuv420p -r 25
        -codec:v mpeg2video -g 15 -b:v 6000k -maxrate:v 9000k -minrate:v 0 -bufsize:v 1835008
        -ar 48000
        -codec:a ac3 -b:a 448k
        
        &lt;ntsc&gt;:
        -f dvd -muxrate 10080k -packetsize 2048
        -s 720x480 -pix_fmt yuv420p -r 30000/1001
        -codec:v mpeg2video -g 18 -b:v 6000k -maxrate:v 9000k -minrate:v 0 -bufsize:v 1835008
        -ar 48000
        -codec:a ac3 -b:a 448k
        
        &lt;film&gt;:
        -f dvd -muxrate 10080k -packetsize 2048
        -s 720x480 -pix_fmt yuv420p -r 24000/1001
        -codec:v mpeg2video -g 18 -b:v 6000k -maxrate:v 9000k -minrate:v 0 -bufsize:v 1835008
        -ar 48000
        -codec:a ac3 -b:a 448k
    </pre> <p><b>DV</b></p>  <pre>        &lt;pal&gt;:
        -f dv
        -s 720x576 -pix_fmt yuv420p -r 25
        -ar 48000 -ac 2
        
        &lt;ntsc&gt;:
        -f dv
        -s 720x480 -pix_fmt yuv411p -r 30000/1001
        -ar 48000 -ac 2
        
        &lt;film&gt;:
        -f dv
        -s 720x480 -pix_fmt yuv411p -r 24000/1001
        -ar 48000 -ac 2
    </pre> <p>The &quot;dv50&quot; target is identical to the &quot;dv&quot; target except that the pixel format set is &quot;yuv422p&quot; for all three standards.</p> <p>Any user-set value for a parameter above will override the target preset value. In that case, the output may not comply with the target standard.</p> </dd> 
<dt><b>-dn (</b><i>input/output</i><b>)</b></dt> 
<dd>As an input option, blocks all data streams of a file from being filtered or being automatically selected or mapped for any output. See &quot;-discard&quot; option to disable streams individually. <p>As an output option, disables data recording i.e. automatic selection or mapping of any data stream. For full manual control see the &quot;-map&quot; option.</p> </dd> 
<dt><b>-dframes</b> <i>number</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Set the number of data frames to output. This is an obsolete alias for &quot;-frames:d&quot;, which you should use instead.</dd> 
<dt><b>-frames[:</b><i>stream_specifier</i><b>]</b> <i>framecount</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Stop writing to the stream after <i>framecount</i> frames.</dd> 
<dt><b>-q[:</b><i>stream_specifier</i><b>]</b> <i>q</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
 
<dt><b>-qscale[:</b><i>stream_specifier</i><b>]</b> <i>q</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Use fixed quality scale (VBR). The meaning of <i>q</i>/<i>qscale</i> is codec-dependent. If <i>qscale</i> is used without a <i>stream_specifier</i> then it applies only to the video stream, this is to maintain compatibility with previous behavior and as specifying the same codec specific value to 2 different codecs that is audio and video generally is not what is intended when no stream_specifier is used.</dd> 
<dt><b>-filter[:</b><i>stream_specifier</i><b>]</b> <i>filtergraph</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Create the filtergraph specified by <i>filtergraph</i> and use it to filter the stream. <p><i>filtergraph</i> is a description of the filtergraph to apply to the stream, and must have a single input and a single output of the same type of the stream. In the filtergraph, the input is associated to the label &quot;in&quot;, and the output to the label &quot;out&quot;. See the ffmpeg-filters manual for more information about the filtergraph syntax.</p> <p>See the <b>-filter_complex option</b> if you want to create filtergraphs with multiple inputs and/or outputs.</p> </dd> 
<dt><b>-reinit_filter[:</b><i>stream_specifier</i><b>]</b> <i>integer</i> <b>(</b><i>input,per-stream</i><b>)</b></dt> 
<dd>This boolean option determines if the filtergraph(s) to which this stream is fed gets reinitialized when input frame parameters change mid-stream. This option is enabled by default as most video and all audio filters cannot handle deviation in input frame properties. Upon reinitialization, existing filter state is lost, like e.g. the frame count &quot;n&quot; reference available in some filters. Any frames buffered at time of reinitialization are lost. The properties where a change triggers reinitialization are, for video, frame resolution or pixel format; for audio, sample format, sample rate, channel count or channel layout.</dd> 
<dt><b>-drop_changed[:</b><i>stream_specifier</i><b>]</b> <i>integer</i> <b>(</b><i>input,per-stream</i><b>)</b></dt> 
<dd>This boolean option determines whether a frame with differing frame parameters mid-stream gets dropped instead of leading to filtergraph reinitialization, as that would lead to loss of filter state. Generally useful to avoid corrupted yet decodable packets in live streaming inputs. Default is false.</dd> 
<dt><b>-filter_threads</b> <i>nb_threads</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Defines how many threads are used to process a filter pipeline. Each pipeline will produce a thread pool with this many threads available for parallel processing. The default is the number of available CPUs.</dd> 
<dt><b>-filter_buffered_frames</b> <i>nb_frames</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Defines the maximum number of buffered frames allowed in a filtergraph. Under normal circumstances, a filtergraph should not buffer more than a few frames, especially if frames are being fed to it and read from it in a balanced way (which is the intended behavior in ffmpeg). That said, this option allows you to limit the total number of frames buffered across all links in a filtergraph. If more frames are generated, filtering is aborted and an error is returned. The default value is 0, which means no limit.</dd> 
<dt><b>-pre[:</b><i>stream_specifier</i><b>]</b> <i>preset_name</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Specify the preset for matching stream(s).</dd> 
<dt><b>-stats (</b><i>global</i><b>)</b></dt> 
<dd>Log encoding progress/statistics as &quot;info&quot;-level log (see &quot;-loglevel&quot;). It is on by default, to explicitly disable it you need to specify &quot;-nostats&quot;.</dd> 
<dt><b>-stats_period</b> <i>time</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Set period at which encoding progress/statistics are updated. Default is 0.5 seconds.</dd> 
<dt><b>-print_graphs (</b><i>global</i><b>)</b></dt> 
<dd>Prints execution graph details to stderr in the format set via -print_graphs_format.</dd> 
<dt><b>-print_graphs_file</b> <i>filename</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Writes execution graph details to the specified file in the format set via -print_graphs_format.</dd> 
<dt><b>-print_graphs_format</b> <i>format</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Sets the output format (available formats are: default, compact, csv, flat, ini, json, xml, mermaid, mermaidhtml) The default format is json.</dd> 
<dt><b>-progress</b> <i>url</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Send program-friendly progress information to <i>url</i>. <p>Progress information is written periodically and at the end of the encoding process. It is made of &quot;<i>key</i>=<i>value</i>&quot; lines. <i>key</i> consists of only alphanumeric characters. The last key of a sequence of progress information is always &quot;progress&quot; with the value &quot;continue&quot; or &quot;end&quot;.</p> <p>The update period is set using &quot;-stats_period&quot;.</p> <p>For example, log progress information to stdout:</p>  <pre>        ffmpeg -progress pipe:1 -i in.mkv out.mkv
    </pre> </dd> 
<dt><b>-stdin</b></dt> 
<dd>Enable interaction on standard input. On by default unless standard input is used as an input. To explicitly disable interaction you need to specify &quot;-nostdin&quot;. <p>Disabling interaction on standard input is useful, for example, if ffmpeg is in the background process group. Roughly the same result can be achieved with &quot;ffmpeg ... &lt; /dev/null&quot; but it requires a shell.</p> </dd> 
<dt><b>-debug_ts (</b><i>global</i><b>)</b></dt> 
<dd>Print timestamp/latency information. It is off by default. This option is mostly useful for testing and debugging purposes, and the output format may change from one version to another, so it should not be employed by portable scripts. <p>See also the option &quot;-fdebug ts&quot;.</p> </dd> 
<dt><b>-attach</b> <i>filename</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Add an attachment to the output file. This is supported by a few formats like Matroska for e.g. fonts used in rendering subtitles. Attachments are implemented as a specific type of stream, so this option will add a new stream to the file. It is then possible to use per-stream options on this stream in the usual way. Attachment streams created with this option will be created after all the other streams (i.e. those created with &quot;-map&quot; or automatic mappings). <p>Note that for Matroska you also have to set the mimetype metadata tag:</p>  <pre>        ffmpeg -i INPUT -attach DejaVuSans.ttf -metadata:s:2 mimetype=application/x-truetype-font out.mkv
    </pre> <p>(assuming that the attachment stream will be third in the output file).</p> </dd> 
<dt><b>-dump_attachment[:</b><i>stream_specifier</i><b>]</b> <i>filename</i> <b>(</b><i>input,per-stream</i><b>)</b></dt> 
<dd>Extract the matching attachment stream into a file named <i>filename</i>. If <i>filename</i> is empty, then the value of the &quot;filename&quot; metadata tag will be used. <p>E.g. to extract the first attachment to a file named 'out.ttf':</p>  <pre>        ffmpeg -dump_attachment:t:0 out.ttf -i INPUT
    </pre> <p>To extract all attachments to files determined by the &quot;filename&quot; tag:</p>  <pre>        ffmpeg -dump_attachment:t &quot;&quot; -i INPUT
    </pre> <p>Technical note -- attachments are implemented as codec extradata, so this option can actually be used to extract extradata from any stream, not just attachments.</p> </dd>
</dl> <h3>Video Options</h3>
<dl> 
<dt><b>-vframes</b> <i>number</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Set the number of video frames to output. This is an obsolete alias for &quot;-frames:v&quot;, which you should use instead.</dd> 
<dt><b>-r[:</b><i>stream_specifier</i><b>]</b> <i>fps</i> <b>(</b><i>input/output,per-stream</i><b>)</b></dt> 
<dd>Set frame rate (Hz value, fraction or abbreviation). <p>As an input option, ignore any timestamps stored in the file and instead generate timestamps assuming constant frame rate <i>fps</i>. This is not the same as the <b>-framerate</b> option used for some input formats like image2 or v4l2 (it used to be the same in older versions of FFmpeg). If in doubt use <b>-framerate</b> instead of the input option <b>-r</b>.</p> <p>As an output option:</p> </dd>
</dl> <dl> 
<dt><b>video encoding</b></dt> 
<dd>Duplicate or drop frames right before encoding them to achieve constant output frame rate <i>fps</i>.</dd> 
<dt><b>video streamcopy</b></dt> 
<dd>Indicate to the muxer that <i>fps</i> is the stream frame rate. No data is dropped or duplicated in this case. This may produce invalid files if <i>fps</i> does not match the actual stream frame rate as determined by packet timestamps. See also the &quot;setts&quot; bitstream filter.</dd>
</dl> 
<dl> 
<dt><b>-fpsmax[:</b><i>stream_specifier</i><b>]</b> <i>fps</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Set maximum frame rate (Hz value, fraction or abbreviation). <p>Clamps output frame rate when output framerate is auto-set and is higher than this value. Useful in batch processing or when input framerate is wrongly detected as very high. It cannot be set together with &quot;-r&quot;. It is ignored during streamcopy.</p> </dd> 
<dt><b>-s[:</b><i>stream_specifier</i><b>]</b> <i>size</i> <b>(</b><i>input/output,per-stream</i><b>)</b></dt> 
<dd>Set frame size. <p>As an input option, this is a shortcut for the <b>video_size</b> private option, recognized by some demuxers for which the frame size is either not stored in the file or is configurable -- e.g. raw video or video grabbers.</p> <p>As an output option, this inserts the &quot;scale&quot; video filter to the <i>end</i> of the corresponding filtergraph. Please use the &quot;scale&quot; filter directly to insert it at the beginning or some other place.</p> <p>The format is <b>wxh</b> (default - same as source).</p> </dd> 
<dt><b>-aspect[:</b><i>stream_specifier</i><b>]</b> <i>aspect</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Set the video display aspect ratio specified by <i>aspect</i>. <p><i>aspect</i> can be a floating point number string, or a string of the form <i>num</i>:<i>den</i>, where <i>num</i> and <i>den</i> are the numerator and denominator of the aspect ratio. For example &quot;4:3&quot;, &quot;16:9&quot;, &quot;1.3333&quot;, and &quot;1.7777&quot; are valid argument values.</p> <p>If used together with <b>-vcodec copy</b>, it will affect the aspect ratio stored at container level, but not the aspect ratio stored in encoded frames, if it exists.</p> </dd> 
<dt><b>-display_rotation[:</b><i>stream_specifier</i><b>]</b> <i>rotation</i> <b>(</b><i>input,per-stream</i><b>)</b></dt> 
<dd>Set video rotation metadata. <p><i>rotation</i> is a decimal number specifying the amount in degree by which the video should be rotated counter-clockwise before being displayed.</p> <p>This option overrides the rotation/display transform metadata stored in the file, if any. When the video is being transcoded (rather than copied) and &quot;-autorotate&quot; is enabled, the video will be rotated at the filtering stage. Otherwise, the metadata will be written into the output file if the muxer supports it.</p> <p>If the &quot;-display_hflip&quot; and/or &quot;-display_vflip&quot; options are given, they are applied after the rotation specified by this option.</p> </dd> 
<dt><b>-display_hflip[:</b><i>stream_specifier</i><b>] (</b><i>input,per-stream</i><b>)</b></dt> 
<dd>Set whether on display the image should be horizontally flipped. <p>See the &quot;-display_rotation&quot; option for more details.</p> </dd> 
<dt><b>-display_vflip[:</b><i>stream_specifier</i><b>] (</b><i>input,per-stream</i><b>)</b></dt> 
<dd>Set whether on display the image should be vertically flipped. <p>See the &quot;-display_rotation&quot; option for more details.</p> </dd> 
<dt><b>-vn (</b><i>input/output</i><b>)</b></dt> 
<dd>As an input option, blocks all video streams of a file from being filtered or being automatically selected or mapped for any output. See &quot;-discard&quot; option to disable streams individually. <p>As an output option, disables video recording i.e. automatic selection or mapping of any video stream. For full manual control see the &quot;-map&quot; option.</p> </dd> 
<dt><b>-vcodec</b> <i>codec</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Set the video codec. This is an alias for &quot;-codec:v&quot;.</dd> 
<dt><b>-pass[:</b><i>stream_specifier</i><b>]</b> <i>n</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Select the pass number (1 or 2). It is used to do two-pass video encoding. The statistics of the video are recorded in the first pass into a log file (see also the option -passlogfile), and in the second pass that log file is used to generate the video at the exact requested bitrate. On pass 1, you may just deactivate audio and set output to null, examples for Windows and Unix:  <pre>        ffmpeg -i foo.mov -c:v libxvid -pass 1 -an -f rawvideo -y NUL
        ffmpeg -i foo.mov -c:v libxvid -pass 1 -an -f rawvideo -y /dev/null
    </pre> </dd> 
<dt><b>-passlogfile[:</b><i>stream_specifier</i><b>]</b> <i>prefix</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Set two-pass log file name prefix to <i>prefix</i>, the default file name prefix is ``ffmpeg2pass''. The complete file name will be <i>PREFIX-N.log</i>, where N is a number specific to the output stream</dd> 
<dt><b>-vf</b> <i>filtergraph</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Create the filtergraph specified by <i>filtergraph</i> and use it to filter the stream. <p>This is an alias for &quot;-filter:v&quot;, see the <b>-filter option</b>.</p> </dd> 
<dt><b>-autorotate</b></dt> 
<dd>Automatically rotate the video according to file metadata. Enabled by default, use <b>-noautorotate</b> to disable it.</dd> 
<dt><b>-autoscale</b></dt> 
<dd>Automatically scale the video according to the resolution of first frame. Enabled by default, use <b>-noautoscale</b> to disable it. When autoscale is disabled, all output frames of filter graph might not be in the same resolution and may be inadequate for some encoder/muxer. Therefore, it is not recommended to disable it unless you really know what you are doing. Disable autoscale at your own risk.</dd>
</dl> <h3>Advanced Video options</h3>
<dl> 
<dt><b>-pix_fmt[:</b><i>stream_specifier</i><b>]</b> <i>format</i> <b>(</b><i>input/output,per-stream</i><b>)</b></dt> 
<dd>Set pixel format. Use &quot;-pix_fmts&quot; to show all the supported pixel formats. If the selected pixel format can not be selected, ffmpeg will print a warning and select the best pixel format supported by the encoder. If <i>pix_fmt</i> is prefixed by a &quot;+&quot;, ffmpeg will exit with an error if the requested pixel format can not be selected, and automatic conversions inside filtergraphs are disabled. If <i>pix_fmt</i> is a single &quot;+&quot;, ffmpeg selects the same pixel format as the input (or graph output) and automatic conversions are disabled.</dd> 
<dt><b>-sws_flags</b> <i>flags</i> <b>(</b><i>input/output</i><b>)</b></dt> 
<dd>Set default flags for the libswscale library. These flags are used by automatically inserted &quot;scale&quot; filters and those within simple filtergraphs, if not overridden within the filtergraph definition. <p>See the <b>ffmpeg-scaler manual</b> for a list of scaler options.</p> </dd> 
<dt><b>-rc_override[:</b><i>stream_specifier</i><b>]</b> <i>override</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Rate control override for specific intervals, formatted as &quot;int,int,int&quot; list separated with slashes. Two first values are the beginning and end frame numbers, last one is quantizer to use if positive, or quality factor if negative.</dd> 
<dt><b>-vstats</b></dt> 
<dd>Dump video coding statistics to <i>vstats_HHMMSS.log</i>. See the <b>vstats file format</b> section for the format description.</dd> 
<dt><b>-vstats_file</b> <i>file</i></dt> 
<dd>Dump video coding statistics to <i>file</i>. See the <b>vstats file format</b> section for the format description.</dd> 
<dt><b>-vstats_version</b> <i>file</i></dt> 
<dd>Specify which version of the vstats format to use. Default is 2. See the <b>vstats file format</b> section for the format description.</dd> 
<dt><b>-vtag</b> <i>fourcc/tag</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Force video tag/fourcc. This is an alias for &quot;-tag:v&quot;.</dd> 
<dt><b>-force_key_frames[:</b><i>stream_specifier</i><b>]</b> <i>time</i><b>[,</b><i>time</i><b>...] (</b><i>output,per-stream</i><b>)</b></dt> 
 
<dt><b>-force_key_frames[:</b><i>stream_specifier</i><b>] expr:</b><i>expr</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
 
<dt><b>-force_key_frames[:</b><i>stream_specifier</i><b>] source (</b><i>output,per-stream</i><b>)</b></dt> 
 
<dt><b>-force_key_frames[:</b><i>stream_specifier</i><b>] scd_metadata (</b><i>output,per-stream</i><b>)</b></dt> 
<dd><i>force_key_frames</i> can take arguments of the following form:</dd>
</dl> <dl> 
<dt><i>time</i><b>[,</b><i>time</i><b>...]</b></dt> 
<dd>If the argument consists of timestamps, ffmpeg will round the specified times to the nearest output timestamp as per the encoder time base and force a keyframe at the first frame having timestamp equal or greater than the computed timestamp. Note that if the encoder time base is too coarse, then the keyframes may be forced on frames with timestamps lower than the specified time. The default encoder time base is the inverse of the output framerate but may be set otherwise via &quot;-enc_time_base&quot;. <p>If one of the times is &quot;&quot;chapters&quot;[<i>delta</i>]&quot;, it is expanded into the time of the beginning of all chapters in the file, shifted by <i>delta</i>, expressed as a time in seconds. This option can be useful to ensure that a seek point is present at a chapter mark or any other designated place in the output file.</p> <p>For example, to insert a key frame at 5 minutes, plus key frames 0.1 second before the beginning of every chapter:</p>  <pre>        -force_key_frames 0:05:00,chapters-0.1
    </pre> </dd> 
<dt><b>expr:</b><i>expr</i></dt> 
<dd>If the argument is prefixed with &quot;expr:&quot;, the string <i>expr</i> is interpreted like an expression and is evaluated for each frame. A key frame is forced in case the evaluation is non-zero. <p>The expression in <i>expr</i> can contain the following constants:</p> </dd>
</dl> <dl> 
<dt><b>n</b></dt> 
<dd>the number of current processed frame, starting from 0</dd> 
<dt><b>n_forced</b></dt> 
<dd>the number of forced frames</dd> 
<dt><b>prev_forced_n</b></dt> 
<dd>the number of the previous forced frame, it is &quot;NAN&quot; when no keyframe was forced yet</dd> 
<dt><b>prev_forced_t</b></dt> 
<dd>the time of the previous forced frame, it is &quot;NAN&quot; when no keyframe was forced yet</dd> 
<dt><b>t</b></dt> 
<dd>the time of the current processed frame</dd>
</dl> <p>For example to force a key frame every 5 seconds, you can specify:</p>

<pre>        -force_key_frames expr:gte(t,n_forced*5)
</pre>
<p>To force a key frame 5 seconds after the time of the last forced one, starting from second 13:</p>

<pre>        -force_key_frames expr:if(isnan(prev_forced_t),gte(t,13),gte(t,prev_forced_t+5))
</pre> <dl> 
<dt><b>source</b></dt> 
<dd>If the argument is &quot;source&quot;, ffmpeg will force a key frame if the current frame being encoded is marked as a key frame in its source. In cases where this particular source frame has to be dropped, enforce the next available frame to become a key frame instead.</dd> 
<dt><b>scd_metadata</b></dt> 
<dd>If the argument is &quot;scd_metadata&quot;, ffmpeg will force a key frame if the current frame contains a metadata entry with the key &quot;lavfi.scd.time&quot;. The metadata can be added by filters like &quot;scdet&quot; and &quot;scdet_vulkan&quot;. Avoid inserting filters that duplicate frames after &quot;scdet&quot;, as this can cause duplicate metadata for multiple frames and repeated insertion of key frames.</dd>
</dl> <p>Note that forcing too many keyframes is very harmful for the lookahead algorithms of certain encoders: using fixed-GOP options or similar would be more efficient.</p> <dl> 
<dt><b>-apply_cropping[:</b><i>stream_specifier</i><b>]</b> <i>source</i> <b>(</b><i>input,per-stream</i><b>)</b></dt> 
<dd>Automatically crop the video after decoding according to file metadata. Default is <i>all</i>.</dd>
</dl> <dl> 
<dt><b>none (0)</b></dt> 
<dd>Don't apply any cropping metadata.</dd> 
<dt><b>all (1)</b></dt> 
<dd>Apply both codec and container level croppping. This is the default mode.</dd> 
<dt><b>codec (2)</b></dt> 
<dd>Apply codec level croppping.</dd> 
<dt><b>container (3)</b></dt> 
<dd>Apply container level croppping.</dd>
</dl> 
<dl> 
<dt><b>-copyinkf[:</b><i>stream_specifier</i><b>] (</b><i>output,per-stream</i><b>)</b></dt> 
<dd>When doing stream copy, copy also non-key frames found at the beginning.</dd> 
<dt><b>-init_hw_device</b> <i>type</i><b>[=</b><i>name</i><b>][:</b><i>device</i><b>[,</b><i>key=value</i><b>...]]</b></dt> 
<dd>Initialise a new hardware device of type <i>type</i> called <i>name</i>, using the given device parameters. If no name is specified it will receive a default name of the form &quot;<i>type</i>%d&quot;. <p>The meaning of <i>device</i> and the following arguments depends on the device type:</p> </dd>
</dl> <dl> 
<dt><b>cuda</b></dt> 
<dd><i>device</i> is the number of the CUDA device. <p>The following options are recognized:</p> </dd>
</dl> <dl> 
<dt><b>primary_ctx</b></dt> 
<dd>If set to 1, uses the primary device context instead of creating a new one.</dd>
</dl> <p>Examples:</p>
<dl> 
<dt><i>-init_hw_device cuda:1</i></dt> 
<dd>Choose the second device on the system.</dd> 
<dt><i>-init_hw_device cuda:0,primary_ctx=1</i></dt> 
<dd>Choose the first device and use the primary device context.</dd>
</dl> 
<dl> 
<dt><b>dxva2</b></dt> 
<dd><i>device</i> is the number of the Direct3D 9 display adapter.</dd> 
<dt><b>d3d11va</b></dt> 
<dd><i>device</i> is the number of the Direct3D 11 display adapter. If not specified, it will attempt to use the default Direct3D 11 display adapter or the first Direct3D 11 display adapter whose hardware VendorId is specified by <b>vendor_id</b>. <p>Examples:</p> </dd>
</dl> <dl> 
<dt><i>-init_hw_device d3d11va</i></dt> 
<dd>Create a d3d11va device on the default Direct3D 11 display adapter.</dd> 
<dt><i>-init_hw_device d3d11va:1</i></dt> 
<dd>Create a d3d11va device on the Direct3D 11 display adapter specified by index 1.</dd> 
<dt><i>-init_hw_device d3d11va:,vendor_id=0x8086</i></dt> 
<dd>Create a d3d11va device on the first Direct3D 11 display adapter whose hardware VendorId is 0x8086.</dd>
</dl> 
<dl> 
<dt><b>vaapi</b></dt> 
<dd><i>device</i> is either an X11 display name, a DRM render node or a DirectX adapter index. If not specified, it will attempt to open the default X11 display (<i>$DISPLAY</i><i></i>) and then the first DRM render node (<i>/dev/dri/renderD128</i>), or the default DirectX adapter on Windows. <p>The following options are recognized:</p> </dd>
</dl> <dl> 
<dt><b>kernel_driver</b></dt> 
<dd>When <i>device</i> is not specified, use this option to specify the name of the kernel driver associated with the desired device. This option is available only when the hardware acceleration method <i>drm</i> and <i>vaapi</i> are enabled.</dd> 
<dt><b>vendor_id</b></dt> 
<dd>When <i>device</i> and <i>kernel_driver</i> are not specified, use this option to specify the vendor id associated with the desired device. This option is available only when the hardware acceleration method <i>drm</i> and <i>vaapi</i> are enabled and <i>kernel_driver</i> is not specified.</dd>
</dl> <p>Examples:</p>
<dl> 
<dt><i>-init_hw_device vaapi</i></dt> 
<dd>Create a vaapi device on the default device.</dd> 
<dt><i>-init_hw_device vaapi:/dev/dri/renderD129</i></dt> 
<dd>Create a vaapi device on DRM render node <i>/dev/dri/renderD129</i>.</dd> 
<dt><i>-init_hw_device vaapi:1</i></dt> 
<dd>Create a vaapi device on DirectX adapter 1.</dd> 
<dt><i>-init_hw_device vaapi:,kernel_driver=i915</i></dt> 
<dd>Create a vaapi device on a device associated with kernel driver <b>i915</b>.</dd> 
<dt><i>-init_hw_device vaapi:,vendor_id=0x8086</i></dt> 
<dd>Create a vaapi device on a device associated with vendor id <b>0x8086</b>.</dd>
</dl> 
<dl> 
<dt><b>vdpau</b></dt> 
<dd><i>device</i> is an X11 display name. If not specified, it will attempt to open the default X11 display (<i>$DISPLAY</i><i></i>).</dd> 
<dt><b>qsv</b></dt> 
<dd><i>device</i> selects a value in <b>MFX_IMPL_*</b>. Allowed values are:</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
 
<dt><b>sw</b></dt> 
 
<dt><b>hw</b></dt> 
 
<dt><b>auto_any</b></dt> 
 
<dt><b>hw_any</b></dt> 
 
<dt><b>hw2</b></dt> 
 
<dt><b>hw3</b></dt> 
 
<dt><b>hw4</b></dt> 

</dl> <p>If not specified, <b>auto_any</b> is used. (Note that it may be easier to achieve the desired result for QSV by creating the platform-appropriate subdevice (<b>dxva2</b> or <b>d3d11va</b> or <b>vaapi</b>) and then deriving a QSV device from that.)</p>
<p>The following options are recognized:</p>
<dl> 
<dt><b>child_device</b></dt> 
<dd>Specify a DRM render node on Linux or DirectX adapter on Windows.</dd> 
<dt><b>child_device_type</b></dt> 
<dd>Choose platform-appropriate subdevice type. On Windows <b>d3d11va</b> is used as default subdevice type when &quot;--enable-libvpl&quot; is specified at configuration time, <b>dxva2</b> is used as default subdevice type when &quot;--enable-libmfx&quot; is specified at configuration time. On Linux user can use <b>vaapi</b> only as subdevice type.</dd>
</dl> <p>Examples:</p>
<dl> 
<dt><i>-init_hw_device qsv:hw,child_device=/dev/dri/renderD129</i></dt> 
<dd>Create a QSV device with <b>MFX_IMPL_HARDWARE</b> on DRM render node <i>/dev/dri/renderD129</i>.</dd> 
<dt><i>-init_hw_device qsv:hw,child_device=1</i></dt> 
<dd>Create a QSV device with <b>MFX_IMPL_HARDWARE</b> on DirectX adapter 1.</dd> 
<dt><i>-init_hw_device qsv:hw,child_device_type=d3d11va</i></dt> 
<dd>Choose the GPU subdevice with type <b>d3d11va</b> and create QSV device with <b>MFX_IMPL_HARDWARE</b>.</dd> 
<dt><i>-init_hw_device qsv:hw,child_device_type=dxva2</i></dt> 
<dd>Choose the GPU subdevice with type <b>dxva2</b> and create QSV device with <b>MFX_IMPL_HARDWARE</b>.</dd> 
<dt><i>-init_hw_device qsv:hw,child_device=1,child_device_type=d3d11va</i></dt> 
<dd>Create a QSV device with <b>MFX_IMPL_HARDWARE</b> on DirectX adapter 1 with subdevice type <b>d3d11va</b>.</dd> 
<dt><i>-init_hw_device vaapi=va:/dev/dri/renderD129 -init_hw_device qsv=hw1@va</i></dt> 
<dd>Create a VAAPI device called <b>va</b> on <i>/dev/dri/renderD129</i>, then derive a QSV device called <b>hw1</b> from device <b>va</b>.</dd>
</dl> 
<dl> 
<dt><b>opencl</b></dt> 
<dd><i>device</i> selects the platform and device as <i>platform_index.device_index</i>. <p>The set of devices can also be filtered using the key-value pairs to find only devices matching particular platform or device strings.</p> <p>The strings usable as filters are:</p> </dd>
</dl> <dl> 
<dt><b>platform_profile</b></dt> 
 
<dt><b>platform_version</b></dt> 
 
<dt><b>platform_name</b></dt> 
 
<dt><b>platform_vendor</b></dt> 
 
<dt><b>platform_extensions</b></dt> 
 
<dt><b>device_name</b></dt> 
 
<dt><b>device_vendor</b></dt> 
 
<dt><b>driver_version</b></dt> 
 
<dt><b>device_version</b></dt> 
 
<dt><b>device_profile</b></dt> 
 
<dt><b>device_extensions</b></dt> 
 
<dt><b>device_type</b></dt> 

</dl> <p>The indices and filters must together uniquely select a device.</p>
<p>Examples:</p>
<dl> 
<dt><i>-init_hw_device opencl:0.1</i></dt> 
<dd>Choose the second device on the first platform.</dd> 
<dt><i>-init_hw_device opencl:,device_name=Foo9000</i></dt> 
<dd>Choose the device with a name containing the string <i>Foo9000</i>.</dd> 
<dt><i>-init_hw_device opencl:1,device_type=gpu,device_extensions=cl_khr_fp16</i></dt> 
<dd>Choose the GPU device on the second platform supporting the <i>cl_khr_fp16</i> extension.</dd>
</dl> 
<dl> 
<dt><b>vulkan</b></dt> 
<dd>If <i>device</i> is an integer, it selects the device by its index in a system-dependent list of devices. If <i>device</i> is any other string, it selects the first device with a name containing that string as a substring. <p>The following options are recognized:</p> </dd>
</dl> <dl> 
<dt><b>debug</b></dt> 
<dd>If set to 1, enables the validation layer, if installed.</dd> 
<dt><b>linear_images</b></dt> 
<dd>If set to 1, images allocated by the hwcontext will be linear and locally mappable.</dd> 
<dt><b>instance_extensions</b></dt> 
<dd>A plus separated list of additional instance extensions to enable.</dd> 
<dt><b>device_extensions</b></dt> 
<dd>A plus separated list of additional device extensions to enable.</dd>
</dl> <p>Examples:</p>
<dl> 
<dt><i>-init_hw_device vulkan:1</i></dt> 
<dd>Choose the second device on the system.</dd> 
<dt><i>-init_hw_device vulkan:RADV</i></dt> 
<dd>Choose the first device with a name containing the string <i>RADV</i>.</dd> 
<dt><i>-init_hw_device vulkan:0,instance_extensions=VK_KHR_wayland_surface+VK_KHR_xcb_surface</i></dt> 
<dd>Choose the first device and enable the Wayland and XCB instance extensions.</dd>
</dl>  
<dl> 
<dt><b>-init_hw_device</b> <i>type</i><b>[=</b><i>name</i><b>]@</b><i>source</i></dt> 
<dd>Initialise a new hardware device of type <i>type</i> called <i>name</i>, deriving it from the existing device with the name <i>source</i>.</dd> 
<dt><b>-init_hw_device list</b></dt> 
<dd>List all hardware device types supported in this build of ffmpeg.</dd> 
<dt><b>-filter_hw_device</b> <i>name</i></dt> 
<dd>Pass the hardware device called <i>name</i> to all filters in any filter graph. This can be used to set the device to upload to with the &quot;hwupload&quot; filter, or the device to map to with the &quot;hwmap&quot; filter. Other filters may also make use of this parameter when they require a hardware device. Note that this is typically only required when the input is not already in hardware frames - when it is, filters will derive the device they require from the context of the frames they receive as input. <p>This is a global setting, so all filters will receive the same device.</p> </dd> 
<dt><b>-hwaccel[:</b><i>stream_specifier</i><b>]</b> <i>hwaccel</i> <b>(</b><i>input,per-stream</i><b>)</b></dt> 
<dd>Use hardware acceleration to decode the matching stream(s). The allowed values of <i>hwaccel</i> are:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>Do not use any hardware acceleration (the default).</dd> 
<dt><b>auto</b></dt> 
<dd>Automatically select the hardware acceleration method.</dd> 
<dt><b>vdpau</b></dt> 
<dd>Use VDPAU (Video Decode and Presentation API for Unix) hardware acceleration.</dd> 
<dt><b>dxva2</b></dt> 
<dd>Use DXVA2 (DirectX Video Acceleration) hardware acceleration.</dd> 
<dt><b>d3d11va</b></dt> 
<dd>Use D3D11VA (DirectX Video Acceleration) hardware acceleration.</dd> 
<dt><b>vaapi</b></dt> 
<dd>Use VAAPI (Video Acceleration API) hardware acceleration.</dd> 
<dt><b>qsv</b></dt> 
<dd>Use the Intel QuickSync Video acceleration for video transcoding. <p>Unlike most other values, this option does not enable accelerated decoding (that is used automatically whenever a qsv decoder is selected), but accelerated transcoding, without copying the frames into the system memory.</p> <p>For it to work, both the decoder and the encoder must support QSV acceleration and no filters must be used.</p> </dd> 
<dt><b>videotoolbox</b></dt> 
<dd>Use Video Toolbox hardware acceleration.</dd>
</dl> <p>This option has no effect if the selected hwaccel is not available or not supported by the chosen decoder.</p>
<p>Note that most acceleration methods are intended for playback and will not be faster than software decoding on modern CPUs. Additionally, <b>ffmpeg</b> will usually need to copy the decoded frames from the GPU memory into the system memory, resulting in further performance loss. This option is thus mainly useful for testing.</p> <dl> 
<dt><b>-hwaccel_device[:</b><i>stream_specifier</i><b>]</b> <i>hwaccel_device</i> <b>(</b><i>input,per-stream</i><b>)</b></dt> 
<dd>Select a device to use for hardware acceleration. <p>This option only makes sense when the <b>-hwaccel</b> option is also specified. It can either refer to an existing device created with <b>-init_hw_device</b> by name, or it can create a new device as if <b>-init_hw_device</b> <i>type</i>:<i>hwaccel_device</i> were called immediately before.</p> </dd> 
<dt><b>-hwaccels</b></dt> 
<dd>List all hardware acceleration components enabled in this build of ffmpeg. Actual runtime availability depends on the hardware and its suitable driver being installed.</dd> 
<dt><b>-fix_sub_duration_heartbeat[:</b><i>stream_specifier</i><b>]</b></dt> 
<dd>Set a specific output video stream as the heartbeat stream according to which to split and push through currently in-progress subtitle upon receipt of a random access packet. <p>This lowers the latency of subtitles for which the end packet or the following subtitle has not yet been received. As a drawback, this will most likely lead to duplication of subtitle events in order to cover the full duration, so when dealing with use cases where latency of when the subtitle event is passed on to output is not relevant this option should not be utilized.</p> <p>Requires <b>-fix_sub_duration</b> to be set for the relevant input subtitle stream for this to have any effect, as well as for the input subtitle stream having to be directly mapped to the same output in which the heartbeat stream resides.</p> </dd>
</dl> <h3>Audio Options</h3>
<dl> 
<dt><b>-aframes</b> <i>number</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Set the number of audio frames to output. This is an obsolete alias for &quot;-frames:a&quot;, which you should use instead.</dd> 
<dt><b>-ar[:</b><i>stream_specifier</i><b>]</b> <i>freq</i> <b>(</b><i>input/output,per-stream</i><b>)</b></dt> 
<dd>Set the audio sampling frequency. For output streams it is set by default to the frequency of the corresponding input stream. For input streams this option only makes sense for audio grabbing devices and raw demuxers and is mapped to the corresponding demuxer options.</dd> 
<dt><b>-aq</b> <i>q</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Set the audio quality (codec-specific, VBR). This is an alias for -q:a.</dd> 
<dt><b>-ac[:</b><i>stream_specifier</i><b>]</b> <i>channels</i> <b>(</b><i>input/output,per-stream</i><b>)</b></dt> 
<dd>Set the number of audio channels. For output streams it is set by default to the number of input audio channels. For input streams this option only makes sense for audio grabbing devices and raw demuxers and is mapped to the corresponding demuxer options.</dd> 
<dt><b>-an (</b><i>input/output</i><b>)</b></dt> 
<dd>As an input option, blocks all audio streams of a file from being filtered or being automatically selected or mapped for any output. See &quot;-discard&quot; option to disable streams individually. <p>As an output option, disables audio recording i.e. automatic selection or mapping of any audio stream. For full manual control see the &quot;-map&quot; option.</p> </dd> 
<dt><b>-acodec</b> <i>codec</i> <b>(</b><i>input/output</i><b>)</b></dt> 
<dd>Set the audio codec. This is an alias for &quot;-codec:a&quot;.</dd> 
<dt><b>-sample_fmt[:</b><i>stream_specifier</i><b>]</b> <i>sample_fmt</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Set the audio sample format. Use &quot;-sample_fmts&quot; to get a list of supported sample formats.</dd> 
<dt><b>-af</b> <i>filtergraph</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Create the filtergraph specified by <i>filtergraph</i> and use it to filter the stream. <p>This is an alias for &quot;-filter:a&quot;, see the <b>-filter option</b>.</p> </dd>
</dl> <h3>Advanced Audio options</h3>
<dl> 
<dt><b>-atag</b> <i>fourcc/tag</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Force audio tag/fourcc. This is an alias for &quot;-tag:a&quot;.</dd> 
<dt><b>-ch_layout[:</b><i>stream_specifier</i><b>]</b> <i>layout</i> <b>(</b><i>input/output,per-stream</i><b>)</b></dt> 
<dd>Alias for &quot;-channel_layout&quot;.</dd> 
<dt><b>-channel_layout[:</b><i>stream_specifier</i><b>]</b> <i>layout</i> <b>(</b><i>input/output,per-stream</i><b>)</b></dt> 
<dd>Set the audio channel layout. For output streams it is set by default to the input channel layout. For input streams it overrides the channel layout of the input. Not all decoders respect the overridden channel layout. This option also sets the channel layout for audio grabbing devices and raw demuxers and is mapped to the corresponding demuxer option.</dd> 
<dt><b>-guess_layout_max</b> <i>channels</i> <b>(</b><i>input,per-stream</i><b>)</b></dt> 
<dd>If some input channel layout is not known, try to guess only if it corresponds to at most the specified number of channels. For example, 2 tells to <b>ffmpeg</b> to recognize 1 channel as mono and 2 channels as stereo but not 6 channels as 5.1. The default is to always try to guess. Use 0 to disable all guessing. Using the &quot;-channel_layout&quot; option to explicitly specify an input layout also disables guessing.</dd>
</dl> <h3>Subtitle options</h3>
<dl> 
<dt><b>-scodec</b> <i>codec</i> <b>(</b><i>input/output</i><b>)</b></dt> 
<dd>Set the subtitle codec. This is an alias for &quot;-codec:s&quot;.</dd> 
<dt><b>-sn (</b><i>input/output</i><b>)</b></dt> 
<dd>As an input option, blocks all subtitle streams of a file from being filtered or being automatically selected or mapped for any output. See &quot;-discard&quot; option to disable streams individually. <p>As an output option, disables subtitle recording i.e. automatic selection or mapping of any subtitle stream. For full manual control see the &quot;-map&quot; option.</p> </dd>
</dl> <h3>Advanced Subtitle options</h3>
<dl> 
<dt><b>-fix_sub_duration</b></dt> 
<dd>Fix subtitles durations. For each subtitle, wait for the next packet in the same stream and adjust the duration of the first to avoid overlap. This is necessary with some subtitles codecs, especially DVB subtitles, because the duration in the original packet is only a rough estimate and the end is actually marked by an empty subtitle frame. Failing to use this option when necessary can result in exaggerated durations or muxing failures due to non-monotonic timestamps. <p>Note that this option will delay the output of all data until the next subtitle packet is decoded: it may increase memory consumption and latency a lot.</p> </dd> 
<dt><b>-canvas_size</b> <i>size</i></dt> 
<dd>Set the size of the canvas used to render subtitles.</dd>
</dl> <h3>Advanced options</h3>
<dl> 
<dt><b>-map [-]</b><i>input_file_id</i><b>[:</b><i>stream_specifier</i><b>][:</b><i>view_specifier</i><b>][:?] |</b> <i>[linklabel]</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Create one or more streams in the output file. This option has two forms for specifying the data source(s): the first selects one or more streams from some input file (specified with &quot;-i&quot;), the second takes an output from some complex filtergraph (specified with &quot;-filter_complex&quot;). <p>In the first form, an output stream is created for every stream from the input file with the index <i>input_file_id</i>. If <i>stream_specifier</i> is given, only those streams that match the specifier are used (see the <b>Stream specifiers</b> section for the <i>stream_specifier</i> syntax).</p> <p>A &quot;-&quot; character before the stream identifier creates a &quot;negative&quot; mapping. It disables matching streams from already created mappings.</p> <p>An optional <i>view_specifier</i> may be given after the stream specifier, which for multiview video specifies the view to be used. The view specifier may have one of the following formats:</p> </dd>
</dl> <dl> 
<dt><b>view:</b><i>view_id</i></dt> 
<dd>select a view by its ID; <i>view_id</i> may be set to 'all' to use all the views interleaved into one stream;</dd> 
<dt><b>vidx:</b><i>view_idx</i></dt> 
<dd>select a view by its index; i.e. 0 is the base view, 1 is the first non-base view, etc.</dd> 
<dt><b>vpos:</b><i>position</i></dt> 
<dd>select a view by its display position; <i>position</i> may be &quot;left&quot; or &quot;right&quot;</dd>
</dl> <p>The default for transcoding is to only use the base view, i.e. the equivalent of &quot;vidx:0&quot;. For streamcopy, view specifiers are not supported and all views are always copied.</p>
<p>A trailing &quot;?&quot; after the stream index will allow the map to be optional: if the map matches no streams the map will be ignored instead of failing. Note the map will still fail if an invalid input file index is used; such as if the map refers to a non-existent input.</p>
<p>An alternative <i>[linklabel]</i> form will map outputs from complex filter graphs (see the <b>-filter_complex</b> option) to the output file. <i>linklabel</i> must correspond to a defined output link label in the graph.</p>
<p>This option may be specified multiple times, each adding more streams to the output file. Any given input stream may also be mapped any number of times as a source for different output streams, e.g. in order to use different encoding options and/or filters. The streams are created in the output in the same order in which the &quot;-map&quot; options are given on the commandline.</p>
<p>Using this option disables the default mappings for this output file.</p>
<p>Examples:</p>
<dl> 
<dt><i>map everything</i></dt> 
<dd>To map ALL streams from the first input file to output  <pre>        ffmpeg -i INPUT -map 0 output
    </pre> </dd> 
<dt><i>select specific stream</i></dt> 
<dd>If you have two audio streams in the first input file, these streams are identified by <i>0:0</i> and <i>0:1</i>. You can use &quot;-map&quot; to select which streams to place in an output file. For example:  <pre>        ffmpeg -i INPUT -map 0:1 out.wav
    </pre> <p>will map the second input stream in <i>INPUT</i> to the (single) output stream in <i>out.wav</i>.</p> </dd> 
<dt><i>create multiple streams</i></dt> 
<dd>To select the stream with index 2 from input file <i>a.mov</i> (specified by the identifier <i>0:2</i>), and stream with index 6 from input <i>b.mov</i> (specified by the identifier <i>1:6</i>), and copy them to the output file <i>out.mov</i>:  <pre>        ffmpeg -i a.mov -i b.mov -c copy -map 0:2 -map 1:6 out.mov
    </pre> </dd> 
<dt><i>create multiple streams 2</i></dt> 
<dd>To select all video and the third audio stream from an input file:  <pre>        ffmpeg -i INPUT -map 0:v -map 0:a:2 OUTPUT
    </pre> </dd> 
<dt><i>negative map</i></dt> 
<dd>To map all the streams except the second audio, use negative mappings  <pre>        ffmpeg -i INPUT -map 0 -map -0:a:1 OUTPUT
    </pre> </dd> 
<dt><i>optional map</i></dt> 
<dd>To map the video and audio streams from the first input, and using the trailing &quot;?&quot;, ignore the audio mapping if no audio streams exist in the first input:  <pre>        ffmpeg -i INPUT -map 0:v -map 0:a? OUTPUT
    </pre> </dd> 
<dt><i>map by language</i></dt> 
<dd>To pick the English audio stream:  <pre>        ffmpeg -i INPUT -map 0:m:language:eng OUTPUT
    </pre> </dd>
</dl> 
<dl> 
<dt><b>-ignore_unknown</b></dt> 
<dd>Ignore input streams with unknown type instead of failing if copying such streams is attempted.</dd> 
<dt><b>-copy_unknown</b></dt> 
<dd>Allow input streams with unknown type to be copied instead of failing if copying such streams is attempted.</dd> 
<dt><b>-map_metadata[:</b><i>metadata_spec_out</i><b>]</b> <i>infile</i><b>[:</b><i>metadata_spec_in</i><b>] (</b><i>output,per-metadata</i><b>)</b></dt> 
<dd>Set metadata information of the next output file from <i>infile</i>. Note that those are file indices (zero-based), not filenames. Optional <i>metadata_spec_in/out</i> parameters specify, which metadata to copy. A metadata specifier can have the following forms:</dd>
</dl> <dl> 
<dt><i>g</i></dt> 
<dd>global metadata, i.e. metadata that applies to the whole file</dd> 
<dt><i>s</i><b>[:</b><i>stream_spec</i><b>]</b></dt> 
<dd>per-stream metadata. <i>stream_spec</i> is a stream specifier as described in the <b>Stream specifiers</b> chapter. In an input metadata specifier, the first matching stream is copied from. In an output metadata specifier, all matching streams are copied to.</dd> 
<dt><i>c</i><b>:</b><i>chapter_index</i></dt> 
<dd>per-chapter metadata. <i>chapter_index</i> is the zero-based chapter index.</dd> 
<dt><i>p</i><b>:</b><i>program_index</i></dt> 
<dd>per-program metadata. <i>program_index</i> is the zero-based program index.</dd>
</dl> <p>If metadata specifier is omitted, it defaults to global.</p>
<p>By default, global metadata is copied from the first input file, per-stream and per-chapter metadata is copied along with streams/chapters. These default mappings are disabled by creating any mapping of the relevant type. A negative file index can be used to create a dummy mapping that just disables automatic copying.</p>
<p>For example to copy metadata from the first stream of the input file to global metadata of the output file:</p>

<pre>        ffmpeg -i in.ogg -map_metadata 0:s:0 out.mp3
</pre>
<p>To do the reverse, i.e. copy global metadata to all audio streams:</p>

<pre>        ffmpeg -i in.mkv -map_metadata:s:a 0:g out.mkv
</pre>
<p>Note that simple 0 would work as well in this example, since global metadata is assumed by default.</p> <dl> 
<dt><b>-map_chapters</b> <i>input_file_index</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Copy chapters from input file with index <i>input_file_index</i> to the next output file. If no chapter mapping is specified, then chapters are copied from the first input file with at least one chapter. Use a negative file index to disable any chapter copying.</dd> 
<dt><b>-benchmark (</b><i>global</i><b>)</b></dt> 
<dd>Show benchmarking information at the end of an encode. Shows real, system and user time used and maximum memory consumption. Maximum memory consumption is not supported on all systems, it will usually display as 0 if not supported.</dd> 
<dt><b>-benchmark_all (</b><i>global</i><b>)</b></dt> 
<dd>Show benchmarking information during the encode. Shows real, system and user time used in various steps (audio/video encode/decode).</dd> 
<dt><b>-timelimit</b> <i>duration</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Exit after ffmpeg has been running for <i>duration</i> seconds in CPU user time.</dd> 
<dt><b>-dump (</b><i>global</i><b>)</b></dt> 
<dd>Dump each input packet to stderr.</dd> 
<dt><b>-hex (</b><i>global</i><b>)</b></dt> 
<dd>When dumping packets, also dump the payload.</dd> 
<dt><b>-readrate</b> <i>speed</i> <b>(</b><i>input</i><b>)</b></dt> 
<dd>Limit input read speed. <p>Its value is a floating-point positive number which represents the maximum duration of media, in seconds, that should be ingested in one second of wallclock time. Default value is zero and represents no imposed limitation on speed of ingestion. Value 1 represents real-time speed and is equivalent to &quot;-re&quot;.</p> <p>Mainly used to simulate a capture device or live input stream (e.g. when reading from a file). Should not be used with a low value when input is an actual capture device or live stream as it may cause packet loss.</p> <p>It is useful for when flow speed of output packets is important, such as live streaming.</p> </dd> 
<dt><b>-re (</b><i>input</i><b>)</b></dt> 
<dd>Read input at native frame rate. This is equivalent to setting &quot;-readrate 1&quot;.</dd> 
<dt><b>-readrate_initial_burst</b> <i>seconds</i></dt> 
<dd>Set an initial read burst time, in seconds, after which <b>-re/-readrate</b> will be enforced.</dd> 
<dt><b>-readrate_catchup</b> <i>speed</i> <b>(</b><i>input</i><b>)</b></dt> 
<dd>If either the input or output is blocked leading to actual read speed falling behind the specified readrate, then this rate takes effect till the input catches up with the specified readrate. Must not be lower than the primary readrate.</dd> 
<dt><b>-vsync</b> <i>parameter</i> <b>(</b><i>global</i><b>)</b></dt> 
 
<dt><b>-fps_mode[:</b><i>stream_specifier</i><b>]</b> <i>parameter</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Set video sync method / framerate mode. vsync is applied to all output video streams but can be overridden for a stream by setting fps_mode. vsync is deprecated and will be removed in the future. <p>For compatibility reasons some of the values for vsync can be specified as numbers (shown in parentheses in the following table).</p> </dd>
</dl> <dl> 
<dt><b>passthrough (0)</b></dt> 
<dd>Each frame is passed with its timestamp from the demuxer to the muxer.</dd> 
<dt><b>cfr (1)</b></dt> 
<dd>Frames will be duplicated and dropped to achieve exactly the requested constant frame rate.</dd> 
<dt><b>vfr (2)</b></dt> 
<dd>Frames are passed through with their timestamp or dropped so as to prevent 2 frames from having the same timestamp.</dd> 
<dt><b>auto (-1)</b></dt> 
<dd>Chooses between cfr and vfr depending on muxer capabilities. This is the default method.</dd>
</dl> <p>Note that the timestamps may be further modified by the muxer, after this. For example, in the case that the format option <b>avoid_negative_ts</b> is enabled.</p>
<p>With -map you can select from which stream the timestamps should be taken. You can leave either video or audio unchanged and sync the remaining stream(s) to the unchanged one.</p> <dl> 
<dt><b>-frame_drop_threshold</b> <i>parameter</i></dt> 
<dd>Frame drop threshold, which specifies how much behind video frames can be before they are dropped. In frame rate units, so 1.0 is one frame. The default is -1.1. One possible usecase is to avoid framedrops in case of noisy timestamps or to increase frame drop precision in case of exact timestamps.</dd> 
<dt><b>-apad</b> <i>parameters</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Pad the output audio stream(s). This is the same as applying &quot;-af apad&quot;. Argument is a string of filter parameters composed the same as with the &quot;apad&quot; filter. &quot;-shortest&quot; must be set for this output for the option to take effect.</dd> 
<dt><b>-copyts</b></dt> 
<dd>Do not process input timestamps, but keep their values without trying to sanitize them. In particular, do not remove the initial start time offset value. <p>Note that, depending on the <b>vsync</b> option or on specific muxer processing (e.g. in case the format option <b>avoid_negative_ts</b> is enabled) the output timestamps may mismatch with the input timestamps even when this option is selected.</p> </dd> 
<dt><b>-start_at_zero</b></dt> 
<dd>When used with <b>copyts</b>, shift input timestamps so they start at zero. <p>This means that using e.g. &quot;-ss 50&quot; will make output timestamps start at 50 seconds, regardless of what timestamp the input file started at.</p> </dd> 
<dt><b>-copytb</b> <i>mode</i></dt> 
<dd>Specify how to set the encoder timebase when stream copying. <i>mode</i> is an integer numeric value, and can assume one of the following values:</dd>
</dl> <dl> 
<dt><b>1</b></dt> 
<dd>Use the demuxer timebase. <p>The time base is copied to the output encoder from the corresponding input demuxer. This is sometimes required to avoid non monotonically increasing timestamps when copying video streams with variable frame rate.</p> </dd> 
<dt><b>0</b></dt> 
<dd>Use the decoder timebase. <p>The time base is copied to the output encoder from the corresponding input decoder.</p> </dd> 
<dt><b>-1</b></dt> 
<dd>Try to make the choice automatically, in order to generate a sane output.</dd>
</dl> <p>Default value is -1.</p> <dl> 
<dt><b>-enc_time_base[:</b><i>stream_specifier</i><b>]</b> <i>timebase</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Set the encoder timebase. <i>timebase</i> can assume one of the following values:</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>Assign a default value according to the media type. <p>For video - use 1/framerate, for audio - use 1/samplerate.</p> </dd> 
<dt><b>demux</b></dt> 
<dd>Use the timebase from the demuxer.</dd> 
<dt><b>filter</b></dt> 
<dd>Use the timebase from the filtergraph.</dd> 
<dt><b>a positive number</b></dt> 
<dd>Use the provided number as the timebase. <p>This field can be provided as a ratio of two integers (e.g. 1:24, 1:48000) or as a decimal number (e.g. 0.04166, 2.0833e-5)</p> </dd>
</dl> <p>Default value is 0.</p> <dl> 
<dt><b>-bitexact (</b><i>input/output</i><b>)</b></dt> 
<dd>Enable bitexact mode for (de)muxer and (de/en)coder</dd> 
<dt><b>-shortest (</b><i>output</i><b>)</b></dt> 
<dd>Finish encoding when the shortest output stream ends. <p>Note that this option may require buffering frames, which introduces extra latency. The maximum amount of this latency may be controlled with the &quot;-shortest_buf_duration&quot; option.</p> </dd> 
<dt><b>-shortest_buf_duration</b> <i>duration</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>The &quot;-shortest&quot; option may require buffering potentially large amounts of data when at least one of the streams is &quot;sparse&quot; (i.e. has large gaps between frames – this is typically the case for subtitles). <p>This option controls the maximum duration of buffered frames in seconds. Larger values may allow the &quot;-shortest&quot; option to produce more accurate results, but increase memory use and latency.</p> <p>The default value is 10 seconds.</p> </dd> 
<dt><b>-dts_delta_threshold</b> <i>threshold</i></dt> 
<dd>Timestamp discontinuity delta threshold, expressed as a decimal number of seconds. <p>The timestamp discontinuity correction enabled by this option is only applied to input formats accepting timestamp discontinuity (for which the &quot;AVFMT_TS_DISCONT&quot; flag is enabled), e.g. MPEG-TS and HLS, and is automatically disabled when employing the &quot;-copyts&quot; option (unless wrapping is detected).</p> <p>If a timestamp discontinuity is detected whose absolute value is greater than <i>threshold</i>, ffmpeg will remove the discontinuity by decreasing/increasing the current DTS and PTS by the corresponding delta value.</p> <p>The default value is 10.</p> </dd> 
<dt><b>-dts_error_threshold</b> <i>threshold</i></dt> 
<dd>Timestamp error delta threshold, expressed as a decimal number of seconds. <p>The timestamp correction enabled by this option is only applied to input formats not accepting timestamp discontinuity (for which the &quot;AVFMT_TS_DISCONT&quot; flag is not enabled).</p> <p>If a timestamp discontinuity is detected whose absolute value is greater than <i>threshold</i>, ffmpeg will drop the PTS/DTS timestamp value.</p> <p>The default value is &quot;3600*30&quot; (30 hours), which is arbitrarily picked and quite conservative.</p> </dd> 
<dt><b>-muxdelay</b> <i>seconds</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Set the maximum demux-decode delay.</dd> 
<dt><b>-muxpreload</b> <i>seconds</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Set the initial demux-decode delay.</dd> 
<dt><b>-streamid</b> <i>output-stream-index</i><b>:</b><i>new-value</i> <b>(</b><i>output</i><b>)</b></dt> 
<dd>Assign a new stream-id value to an output stream. This option should be specified prior to the output filename to which it applies. For the situation where multiple output files exist, a streamid may be reassigned to a different value. <p>For example, to set the stream 0 PID to 33 and the stream 1 PID to 36 for an output mpegts file:</p>  <pre>        ffmpeg -i inurl -streamid 0:33 -streamid 1:36 out.ts
    </pre> </dd> 
<dt><b>-bsf[:</b><i>stream_specifier</i><b>]</b> <i>bitstream_filters</i> <b>(</b><i>input/output,per-stream</i><b>)</b></dt> 
<dd>Apply bitstream filters to matching streams. The filters are applied to each packet as it is received from the demuxer (when used as an input option) or before it is sent to the muxer (when used as an output option). <p><i>bitstream_filters</i> is a comma-separated list of bitstream filter specifications, each of the form</p>  <pre>        &lt;filter&gt;[=&lt;optname0&gt;=&lt;optval0&gt;:&lt;optname1&gt;=&lt;optval1&gt;:...]
    </pre> <p>Any of the ',=:' characters that are to be a part of an option value need to be escaped with a backslash.</p> <p>Use the &quot;-bsfs&quot; option to get the list of bitstream filters.</p> <p>E.g.</p>  <pre>        ffmpeg -bsf:v h264_mp4toannexb -i h264.mp4 -c:v copy -an out.h264
    </pre> <p>applies the &quot;h264_mp4toannexb&quot; bitstream filter (which converts MP4-encapsulated H.264 stream to Annex B) to the <i>input</i> video stream.</p> <p>On the other hand,</p>  <pre>        ffmpeg -i file.mov -an -vn -bsf:s mov2textsub -c:s copy -f rawvideo sub.txt
    </pre> <p>applies the &quot;mov2textsub&quot; bitstream filter (which extracts text from MOV subtitles) to the <i>output</i> subtitle stream. Note, however, that since both examples use &quot;-c copy&quot;, it matters little whether the filters are applied on input or output - that would change if transcoding was happening.</p> </dd> 
<dt><b>-tag[:</b><i>stream_specifier</i><b>]</b> <i>codec_tag</i> <b>(</b><i>input/output,per-stream</i><b>)</b></dt> 
<dd>Force a tag/fourcc for matching streams.</dd> 
<dt><b>-timecode</b> <i>hh</i><b>:</b><i>mm</i><b>:</b><i>ss</i><b>SEP</b><i>ff</i></dt> 
<dd>Specify Timecode for writing. <i>SEP</i> is ':' for non drop timecode and ';' (or '.') for drop.  <pre>        ffmpeg -i input.mpg -timecode 01:02:03.04 -r 30000/1001 -s ntsc output.mpg
    </pre> </dd> 
<dt><b>-filter_complex</b> <i>filtergraph</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Define a complex filtergraph, i.e. one with arbitrary number of inputs and/or outputs. For simple graphs -- those with one input and one output of the same type -- see the <b>-filter</b> options. <i>filtergraph</i> is a description of the filtergraph, as described in the ``Filtergraph syntax'' section of the ffmpeg-filters manual. This option may be specified multiple times - each use creates a new complex filtergraph. <p>Inputs to a complex filtergraph may come from different source types, distinguished by the format of the corresponding link label:</p> </dd>
</dl> <ul> <li>To connect an input stream, use &quot;[file_index:stream_specifier]&quot; (i.e. the same syntax as <b>-map</b>). If <i>stream_specifier</i> matches multiple streams, the first one will be used. For multiview video, the stream specifier may be followed by the view specifier, see documentation for the <b>-map</b> option for its syntax.</li> <li>To connect a loopback decoder use [dec:<i>dec_idx</i>], where <i>dec_idx</i> is the index of the loopback decoder to be connected to given input. For multiview video, the decoder index may be followed by the view specifier, see documentation for the <b>-map</b> option for its syntax.</li> <li>To connect an output from another complex filtergraph, use its link label. E.g the following example:  <pre>        ffmpeg -i input.mkv \
          -filter_complex '[0:v]scale=size=hd1080,split=outputs=2[for_enc][orig_scaled]' \
          -c:v libx264 -map '[for_enc]' output.mkv \
          -dec 0:0 \
          -filter_complex '[dec:0][orig_scaled]hstack[stacked]' \
          -map '[stacked]' -c:v ffv1 comparison.mkv
    </pre> <p>reads an input video and</p> </li>
</ul> <ul> <li>(line 2) uses a complex filtergraph with one input and two outputs to scale the video to 1920x1080 and duplicate the result to both outputs;</li> <li>(line 3) encodes one scaled output with &quot;libx264&quot; and writes the result to <i>output.mkv</i>;</li> <li>(line 4) decodes this encoded stream with a loopback decoder;</li> <li>(line 5) places the output of the loopback decoder (i.e. the &quot;libx264&quot;-encoded video) side by side with the scaled original input;</li> <li>(line 6) combined video is then losslessly encoded and written into <i>comparison.mkv</i>.</li>
</ul> <p>Note that the two filtergraphs cannot be combined into one, because then there would be a cycle in the transcoding pipeline (filtergraph output goes to encoding, from there to decoding, then back to the same graph), and such cycles are not allowed.</p> <p>An unlabeled input will be connected to the first unused input stream of the matching type.</p>
<p>Output link labels are referred to with <b>-map</b>. Unlabeled outputs are added to the first output file.</p>
<p>Note that with this option it is possible to use only lavfi sources without normal input files.</p>
<p>For example, to overlay an image over video</p>

<pre>        ffmpeg -i video.mkv -i image.png -filter_complex '[0:v][1:v]overlay[out]' -map
        '[out]' out.mkv
</pre>
<p>Here &quot;[0:v]&quot; refers to the first video stream in the first input file, which is linked to the first (main) input of the overlay filter. Similarly the first video stream in the second input is linked to the second (overlay) input of overlay.</p>
<p>Assuming there is only one video stream in each input file, we can omit input labels, so the above is equivalent to</p>

<pre>        ffmpeg -i video.mkv -i image.png -filter_complex 'overlay[out]' -map
        '[out]' out.mkv
</pre>
<p>Furthermore we can omit the output label and the single output from the filter graph will be added to the output file automatically, so we can simply write</p>

<pre>        ffmpeg -i video.mkv -i image.png -filter_complex 'overlay' out.mkv
</pre>
<p>As a special exception, you can use a bitmap subtitle stream as input: it will be converted into a video with the same size as the largest video in the file, or 720x576 if no video is present. Note that this is an experimental and temporary solution. It will be removed once libavfilter has proper support for subtitles.</p>
<p>For example, to hardcode subtitles on top of a DVB-T recording stored in MPEG-TS format, delaying the subtitles by 1 second:</p>

<pre>        ffmpeg -i input.ts -filter_complex \
          '[#0x2ef] setpts=PTS+1/TB [sub] ; [#0x2d0] [sub] overlay' \
          -sn -map '#0x2dc' output.mkv
</pre>
<p>(0x2d0, 0x2dc and 0x2ef are the MPEG-TS PIDs of respectively the video, audio and subtitles streams; 0:0, 0:3 and 0:7 would have worked too)</p>
<p>To generate 5 seconds of pure red video using lavfi &quot;color&quot; source:</p>

<pre>        ffmpeg -filter_complex 'color=c=red' -t 5 out.mkv
</pre> <dl> 
<dt><b>-filter_complex_threads</b> <i>nb_threads</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Defines how many threads are used to process a filter_complex graph. Similar to filter_threads but used for &quot;-filter_complex&quot; graphs only. The default is the number of available CPUs.</dd> 
<dt><b>-lavfi</b> <i>filtergraph</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Define a complex filtergraph, i.e. one with arbitrary number of inputs and/or outputs. Equivalent to <b>-filter_complex</b>.</dd> 
<dt><b>-accurate_seek (</b><i>input</i><b>)</b></dt> 
<dd>This option enables or disables accurate seeking in input files with the <b>-ss</b> option. It is enabled by default, so seeking is accurate when transcoding. Use <b>-noaccurate_seek</b> to disable it, which may be useful e.g. when copying some streams and transcoding the others.</dd> 
<dt><b>-seek_timestamp (</b><i>input</i><b>)</b></dt> 
<dd>This option enables or disables seeking by timestamp in input files with the <b>-ss</b> option. It is disabled by default. If enabled, the argument to the <b>-ss</b> option is considered an actual timestamp, and is not offset by the start time of the file. This matters only for files which do not start from timestamp 0, such as transport streams.</dd> 
<dt><b>-thread_queue_size</b> <i>size</i> <b>(</b><i>input/output</i><b>)</b></dt> 
<dd>For input, this option sets the maximum number of queued packets when reading from the file or device. With low latency / high rate live streams, packets may be discarded if they are not read in a timely manner; setting this value can force ffmpeg to use a separate input thread and read packets as soon as they arrive. By default ffmpeg only does this if multiple inputs are specified. <p>For output, this option specified the maximum number of packets that may be queued to each muxing thread.</p> </dd> 
<dt><b>-sdp_file</b> <i>file</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Print sdp information for an output stream to <i>file</i>. This allows dumping sdp information when at least one output isn't an rtp stream. (Requires at least one of the output formats to be rtp).</dd> 
<dt><b>-discard (</b><i>input</i><b>)</b></dt> 
<dd>Allows discarding specific streams or frames from streams. Any input stream can be fully discarded, using value &quot;all&quot; whereas selective discarding of frames from a stream occurs at the demuxer and is not supported by all demuxers.</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>Discard no frame.</dd> 
<dt><b>default</b></dt> 
<dd>Default, which discards no frames.</dd> 
<dt><b>noref</b></dt> 
<dd>Discard all non-reference frames.</dd> 
<dt><b>bidir</b></dt> 
<dd>Discard all bidirectional frames.</dd> 
<dt><b>nokey</b></dt> 
<dd>Discard all frames excepts keyframes.</dd> 
<dt><b>all</b></dt> 
<dd>Discard all frames.</dd>
</dl> 
<dl> 
<dt><b>-abort_on</b> <i>flags</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Stop and abort on various conditions. The following flags are available:</dd>
</dl> <dl> 
<dt><b>empty_output</b></dt> 
<dd>No packets were passed to the muxer, the output is empty.</dd> 
<dt><b>empty_output_stream</b></dt> 
<dd>No packets were passed to the muxer in some of the output streams.</dd>
</dl> 
<dl> 
<dt><b>-max_error_rate (</b><i>global</i><b>)</b></dt> 
<dd>Set fraction of decoding frame failures across all inputs which when crossed ffmpeg will return exit code 69. Crossing this threshold does not terminate processing. Range is a floating-point number between 0 to 1. Default is 2/3.</dd> 
<dt><b>-xerror (</b><i>global</i><b>)</b></dt> 
<dd>Stop and exit on error</dd> 
<dt><b>-max_muxing_queue_size</b> <i>packets</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>When transcoding audio and/or video streams, ffmpeg will not begin writing into the output until it has one packet for each such stream. While waiting for that to happen, packets for other streams are buffered. This option sets the size of this buffer, in packets, for the matching output stream. <p>The default value of this option should be high enough for most uses, so only touch this option if you are sure that you need it.</p> </dd> 
<dt><b>-muxing_queue_data_threshold</b> <i>bytes</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>This is a minimum threshold until which the muxing queue size is not taken into account. Defaults to 50 megabytes per stream, and is based on the overall size of packets passed to the muxer.</dd> 
<dt><b>-auto_conversion_filters (</b><i>global</i><b>)</b></dt> 
<dd>Enable automatically inserting format conversion filters in all filter graphs, including those defined by <b>-vf</b>, <b>-af</b>, <b>-filter_complex</b> and <b>-lavfi</b>. If filter format negotiation requires a conversion, the initialization of the filters will fail. Conversions can still be performed by inserting the relevant conversion filter (scale, aresample) in the graph. On by default, to explicitly disable it you need to specify &quot;-noauto_conversion_filters&quot;.</dd> 
<dt><b>-bits_per_raw_sample[:</b><i>stream_specifier</i><b>]</b> <i>value</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Declare the number of bits per raw sample in the given output stream to be <i>value</i>. Note that this option sets the information provided to the encoder/muxer, it does not change the stream to conform to this value. Setting values that do not match the stream properties may result in encoding failures or invalid output files.</dd> 
<dt><b>-stats_enc_pre[:</b><i>stream_specifier</i><b>]</b> <i>path</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
 
<dt><b>-stats_enc_post[:</b><i>stream_specifier</i><b>]</b> <i>path</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
 
<dt><b>-stats_mux_pre[:</b><i>stream_specifier</i><b>]</b> <i>path</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Write per-frame encoding information about the matching streams into the file given by <i>path</i>. <p><b>-stats_enc_pre</b> writes information about raw video or audio frames right before they are sent for encoding, while <b>-stats_enc_post</b> writes information about encoded packets as they are received from the encoder. <b>-stats_mux_pre</b> writes information about packets just as they are about to be sent to the muxer. Every frame or packet produces one line in the specified file. The format of this line is controlled by <b>-stats_enc_pre_fmt</b> / <b>-stats_enc_post_fmt</b> / <b>-stats_mux_pre_fmt</b>.</p> <p>When stats for multiple streams are written into a single file, the lines corresponding to different streams will be interleaved. The precise order of this interleaving is not specified and not guaranteed to remain stable between different invocations of the program, even with the same options.</p> </dd> 
<dt><b>-stats_enc_pre_fmt[:</b><i>stream_specifier</i><b>]</b> <i>format_spec</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
 
<dt><b>-stats_enc_post_fmt[:</b><i>stream_specifier</i><b>]</b> <i>format_spec</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
 
<dt><b>-stats_mux_pre_fmt[:</b><i>stream_specifier</i><b>]</b> <i>format_spec</i> <b>(</b><i>output,per-stream</i><b>)</b></dt> 
<dd>Specify the format for the lines written with <b>-stats_enc_pre</b> / <b>-stats_enc_post</b> / <b>-stats_mux_pre</b>. <p><i>format_spec</i> is a string that may contain directives of the form <i>{fmt}</i>. <i>format_spec</i> is backslash-escaped --- use \{, \}, and \\ to write a literal {, }, or \, respectively, into the output.</p> <p>The directives given with <i>fmt</i> may be one of the following:</p> </dd>
</dl> <dl> 
<dt><b>fidx</b></dt> 
<dd>Index of the output file.</dd> 
<dt><b>sidx</b></dt> 
<dd>Index of the output stream in the file.</dd> 
<dt><b>n</b></dt> 
<dd>Frame number. Pre-encoding: number of frames sent to the encoder so far. Post-encoding: number of packets received from the encoder so far. Muxing: number of packets submitted to the muxer for this stream so far.</dd> 
<dt><b>ni</b></dt> 
<dd>Input frame number. Index of the input frame (i.e. output by a decoder) that corresponds to this output frame or packet. -1 if unavailable.</dd> 
<dt><b>tb</b></dt> 
<dd>Timebase in which this frame/packet's timestamps are expressed, as a rational number <i>num/den</i>. Note that encoder and muxer may use different timebases.</dd> 
<dt><b>tbi</b></dt> 
<dd>Timebase for <i>ptsi</i>, as a rational number <i>num/den</i>. Available when <i>ptsi</i> is available, <i>0/1</i> otherwise.</dd> 
<dt><b>pts</b></dt> 
<dd>Presentation timestamp of the frame or packet, as an integer. Should be multiplied by the timebase to compute presentation time.</dd> 
<dt><b>ptsi</b></dt> 
<dd>Presentation timestamp of the input frame (see <i>ni</i>), as an integer. Should be multiplied by <i>tbi</i> to compute presentation time. Printed as (2^63 - 1 = 9223372036854775807) when not available.</dd> 
<dt><b>t</b></dt> 
<dd>Presentation time of the frame or packet, as a decimal number. Equal to <i>pts</i> multiplied by <i>tb</i>.</dd> 
<dt><b>ti</b></dt> 
<dd>Presentation time of the input frame (see <i>ni</i>), as a decimal number. Equal to <i>ptsi</i> multiplied by <i>tbi</i>. Printed as inf when not available.</dd> 
<dt><b>dts (</b><i>packet</i><b>)</b></dt> 
<dd>Decoding timestamp of the packet, as an integer. Should be multiplied by the timebase to compute presentation time.</dd> 
<dt><b>dt (</b><i>packet</i><b>)</b></dt> 
<dd>Decoding time of the frame or packet, as a decimal number. Equal to <i>dts</i> multiplied by <i>tb</i>.</dd> 
<dt><b>sn (</b><i>frame,audio</i><b>)</b></dt> 
<dd>Number of audio samples sent to the encoder so far.</dd> 
<dt><b>samp (</b><i>frame,audio</i><b>)</b></dt> 
<dd>Number of audio samples in the frame.</dd> 
<dt><b>size (</b><i>packet</i><b>)</b></dt> 
<dd>Size of the encoded packet in bytes.</dd> 
<dt><b>br (</b><i>packet</i><b>)</b></dt> 
<dd>Current bitrate in bits per second.</dd> 
<dt><b>abr (</b><i>packet</i><b>)</b></dt> 
<dd>Average bitrate for the whole stream so far, in bits per second, -1 if it cannot be determined at this point.</dd> 
<dt><b>key (</b><i>packet</i><b>)</b></dt> 
<dd>Character 'K' if the packet contains a keyframe, character 'N' otherwise.</dd>
</dl> <p>Directives tagged with <i>packet</i> may only be used with <b>-stats_enc_post_fmt</b> and <b>-stats_mux_pre_fmt</b>.</p>
<p>Directives tagged with <i>frame</i> may only be used with <b>-stats_enc_pre_fmt</b>.</p>
<p>Directives tagged with <i>audio</i> may only be used with audio streams.</p>
<p>The default format strings are:</p>
<dl> 
<dt><b>pre-encoding</b></dt> 
<dd>{fidx} {sidx} {n} {t}</dd> 
<dt><b>post-encoding</b></dt> 
<dd>{fidx} {sidx} {n} {t}</dd>
</dl> <p>In the future, new items may be added to the end of the default formatting strings. Users who depend on the format staying exactly the same, should prescribe it manually.</p>
<p>Note that stats for different streams written into the same file may have different formats.</p> <h3>Preset files</h3>
<p>A preset file contains a sequence of <i>option</i>=<i>value</i> pairs, one for each line, specifying a sequence of options which would be awkward to specify on the command line. Lines starting with the hash ('#') character are ignored and are used to provide comments. Check the <i>presets</i> directory in the FFmpeg source tree for examples.</p>
<p>There are two types of preset files: ffpreset and avpreset files.</p>
<p><i>ffpreset files</i></p>
<p>ffpreset files are specified with the &quot;vpre&quot;, &quot;apre&quot;, &quot;spre&quot;, and &quot;fpre&quot; options. The &quot;fpre&quot; option takes the filename of the preset instead of a preset name as input and can be used for any kind of codec. For the &quot;vpre&quot;, &quot;apre&quot;, and &quot;spre&quot; options, the options specified in a preset file are applied to the currently selected codec of the same type as the preset option.</p>
<p>The argument passed to the &quot;vpre&quot;, &quot;apre&quot;, and &quot;spre&quot; preset options identifies the preset file to use according to the following rules:</p>
<p>First ffmpeg searches for a file named <i>arg</i>.ffpreset in the directories <i>$FFMPEG_DATADIR</i><i></i> (if set), and <i></i><i>$HOME</i><i>/.ffmpeg</i>, and in the datadir defined at configuration time (usually <i>PREFIX/share/ffmpeg</i>) or in a <i>ffpresets</i> folder along the executable on win32, in that order. For example, if the argument is &quot;libvpx-1080p&quot;, it will search for the file <i>libvpx-1080p.ffpreset</i>.</p>
<p>If no such file is found, then ffmpeg will search for a file named <i>codec_name</i>-<i>arg</i>.ffpreset in the above-mentioned directories, where <i>codec_name</i> is the name of the codec to which the preset file options will be applied. For example, if you select the video codec with &quot;-vcodec libvpx&quot; and use &quot;-vpre 1080p&quot;, then it will search for the file <i>libvpx-1080p.ffpreset</i>.</p>
<p><i>avpreset files</i></p>
<p>avpreset files are specified with the &quot;pre&quot; option. They work similar to ffpreset files, but they only allow encoder- specific options. Therefore, an <i>option</i>=<i>value</i> pair specifying an encoder cannot be used.</p>
<p>When the &quot;pre&quot; option is specified, ffmpeg will look for files with the suffix .avpreset in the directories <i>$AVCONV_DATADIR</i><i></i> (if set), and <i></i><i>$HOME</i><i>/.avconv</i>, and in the datadir defined at configuration time (usually <i>PREFIX/share/ffmpeg</i>), in that order.</p>
<p>First ffmpeg searches for a file named <i>codec_name</i>-<i>arg</i>.avpreset in the above-mentioned directories, where <i>codec_name</i> is the name of the codec to which the preset file options will be applied. For example, if you select the video codec with &quot;-vcodec libvpx&quot; and use &quot;-pre 1080p&quot;, then it will search for the file <i>libvpx-1080p.avpreset</i>.</p>
<p>If no such file is found, then ffmpeg will search for a file named <i>arg</i>.avpreset in the same directories.</p> <h3>vstats file format</h3>
<p>The &quot;-vstats&quot; and &quot;-vstats_file&quot; options enable generation of a file containing statistics about the generated video outputs.</p>
<p>The &quot;-vstats_version&quot; option controls the format version of the generated file.</p>
<p>With version 1 the format is:</p>

<pre>        frame= &lt;FRAME&gt; q= &lt;FRAME_QUALITY&gt; PSNR= &lt;PSNR&gt; f_size= &lt;FRAME_SIZE&gt; s_size= &lt;STREAM_SIZE&gt;kB time= &lt;TIMESTAMP&gt; br= &lt;BITRATE&gt;kbits/s avg_br= &lt;AVERAGE_BITRATE&gt;kbits/s
</pre>
<p>With version 2 the format is:</p>

<pre>        out= &lt;OUT_FILE_INDEX&gt; st= &lt;OUT_FILE_STREAM_INDEX&gt; frame= &lt;FRAME_NUMBER&gt; q= &lt;FRAME_QUALITY&gt;f PSNR= &lt;PSNR&gt; f_size= &lt;FRAME_SIZE&gt; s_size= &lt;STREAM_SIZE&gt;kB time= &lt;TIMESTAMP&gt; br= &lt;BITRATE&gt;kbits/s avg_br= &lt;AVERAGE_BITRATE&gt;kbits/s
</pre>
<p>The value corresponding to each key is described below:</p>
<dl> 
<dt><b>avg_br</b></dt> 
<dd>average bitrate expressed in Kbits/s</dd> 
<dt><b>br</b></dt> 
<dd>bitrate expressed in Kbits/s</dd> 
<dt><b>frame</b></dt> 
<dd>number of encoded frame</dd> 
<dt><b>out</b></dt> 
<dd>out file index</dd> 
<dt><b>PSNR</b></dt> 
<dd>Peak Signal to Noise Ratio</dd> 
<dt><b>q</b></dt> 
<dd>quality of the frame</dd> 
<dt><b>f_size</b></dt> 
<dd>encoded packet size expressed as number of bytes</dd> 
<dt><b>s_size</b></dt> 
<dd>stream size expressed in KiB</dd> 
<dt><b>st</b></dt> 
<dd>out file stream index</dd> 
<dt><b>time</b></dt> 
<dd>time of the packet</dd> 
<dt><b>type</b></dt> 
<dd>picture type</dd>
</dl>
<p>See also the <b>-stats_enc options</b> for an alternative way to show encoding statistics.</p> <h2>EXAMPLES</h2> <h3>Video and Audio grabbing</h3>
<p>If you specify the input format and device then ffmpeg can grab video and audio directly.</p>

<pre>        ffmpeg -f oss -i /dev/dsp -f video4linux2 -i /dev/video0 /tmp/out.mpg
</pre>
<p>Or with an ALSA audio source (mono input, card id 1) instead of OSS:</p>

<pre>        ffmpeg -f alsa -ac 1 -i hw:1 -f video4linux2 -i /dev/video0 /tmp/out.mpg
</pre>
<p>Note that you must activate the right video source and channel before launching ffmpeg with any TV viewer such as &lt;<b>http://linux.bytesex.org/xawtv/</b>&gt; by Gerd Knorr. You also have to set the audio recording levels correctly with a standard mixer.</p> <h3>X11 grabbing</h3>
<p>Grab the X11 display with ffmpeg via</p>

<pre>        ffmpeg -f x11grab -video_size cif -framerate 25 -i :0.0 /tmp/out.mpg
</pre>
<p>0.0 is display.screen number of your X11 server, same as the DISPLAY environment variable.</p>

<pre>        ffmpeg -f x11grab -video_size cif -framerate 25 -i :0.0+10,20 /tmp/out.mpg
</pre>
<p>0.0 is display.screen number of your X11 server, same as the DISPLAY environment variable. 10 is the x-offset and 20 the y-offset for the grabbing.</p> <h3>Video and Audio file format conversion</h3>
<p>Any supported file format and protocol can serve as input to ffmpeg:</p>
<p>Examples:</p>
<ul> <li>You can use YUV files as input:  <pre>        ffmpeg -i /tmp/test%d.Y /tmp/out.mpg
    </pre> <p>It will use the files:</p>  <pre>        /tmp/test0.Y, /tmp/test0.U, /tmp/test0.V,
        /tmp/test1.Y, /tmp/test1.U, /tmp/test1.V, etc...
    </pre> <p>The Y files use twice the resolution of the U and V files. They are raw files, without header. They can be generated by all decent video decoders. You must specify the size of the image with the <b>-s</b> option if ffmpeg cannot guess it.</p> </li> <li>You can input from a raw YUV420P file:  <pre>        ffmpeg -i /tmp/test.yuv /tmp/out.avi
    </pre> <p>test.yuv is a file containing raw YUV planar data. Each frame is composed of the Y plane followed by the U and V planes at half vertical and horizontal resolution.</p> </li> <li>You can output to a raw YUV420P file:  <pre>        ffmpeg -i mydivx.avi hugefile.yuv
    </pre> </li> <li>You can set several input files and output files:  <pre>        ffmpeg -i /tmp/a.wav -s 640x480 -i /tmp/a.yuv /tmp/a.mpg
    </pre> <p>Converts the audio file a.wav and the raw YUV video file a.yuv to MPEG file a.mpg.</p> </li> <li>You can also do audio and video conversions at the same time:  <pre>        ffmpeg -i /tmp/a.wav -ar 22050 /tmp/a.mp2
    </pre> <p>Converts a.wav to MPEG audio at 22050 Hz sample rate.</p> </li> <li>You can encode to several formats at the same time and define a mapping from input stream to output streams:  <pre>        ffmpeg -i /tmp/a.wav -map 0:a -b:a 64k /tmp/a.mp2 -map 0:a -b:a 128k /tmp/b.mp2
    </pre> <p>Converts a.wav to a.mp2 at 64 kbits and to b.mp2 at 128 kbits. '-map file:index' specifies which input stream is used for each output stream, in the order of the definition of output streams.</p> </li> <li>You can transcode decrypted VOBs:  <pre>        ffmpeg -i snatch_1.vob -f avi -c:v mpeg4 -b:v 800k -g 300 -bf 2 -c:a libmp3lame -b:a 128k snatch.avi
    </pre> <p>This is a typical DVD ripping example; the input is a VOB file, the output an AVI file with MPEG-4 video and MP3 audio. Note that in this command we use B-frames so the MPEG-4 stream is DivX5 compatible, and GOP size is 300 which means one intra frame every 10 seconds for 29.97fps input video. Furthermore, the audio stream is MP3-encoded so you need to enable LAME support by passing &quot;--enable-libmp3lame&quot; to configure. The mapping is particularly useful for DVD transcoding to get the desired audio language.</p> <p>NOTE: To see the supported input formats, use &quot;ffmpeg -demuxers&quot;.</p> </li> <li>You can extract images from a video, or create a video from many images: <p>For extracting images from a video:</p>  <pre>        ffmpeg -i foo.avi -r 1 -s WxH -f image2 foo-%03d.jpeg
    </pre> <p>This will extract one video frame per second from the video and will output them in files named <i>foo-001.jpeg</i>, <i>foo-002.jpeg</i>, etc. Images will be rescaled to fit the new WxH values.</p> <p>If you want to extract just a limited number of frames, you can use the above command in combination with the &quot;-frames:v&quot; or &quot;-t&quot; option, or in combination with -ss to start extracting from a certain point in time.</p> <p>For creating a video from many images:</p>  <pre>        ffmpeg -f image2 -framerate 12 -i foo-%03d.jpeg -s WxH foo.avi
    </pre> <p>The syntax &quot;foo-%03d.jpeg&quot; specifies to use a decimal number composed of three digits padded with zeroes to express the sequence number. It is the same syntax supported by the C printf function, but only formats accepting a normal integer are suitable.</p> <p>When importing an image sequence, -i also supports expanding shell-like wildcard patterns (globbing) internally, by selecting the image2-specific &quot;-pattern_type glob&quot; option.</p> <p>For example, for creating a video from filenames matching the glob pattern &quot;foo-*.jpeg&quot;:</p>  <pre>        ffmpeg -f image2 -pattern_type glob -framerate 12 -i 'foo-*.jpeg' -s WxH foo.avi
    </pre> </li> <li>You can put many streams of the same type in the output:  <pre>        ffmpeg -i test1.avi -i test2.avi -map 1:1 -map 1:0 -map 0:1 -map 0:0 -c copy -y test12.nut
    </pre> <p>The resulting output file <i>test12.nut</i> will contain the first four streams from the input files in reverse order.</p> </li> <li>To force CBR video output:  <pre>        ffmpeg -i myfile.avi -b 4000k -minrate 4000k -maxrate 4000k -bufsize 1835k out.m2v
    </pre> </li> <li>The four options lmin, lmax, mblmin and mblmax use 'lambda' units, but you may use the QP2LAMBDA constant to easily convert from 'q' units:  <pre>        ffmpeg -i src.ext -lmax 21*QP2LAMBDA dst.ext
    </pre> </li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffmpeg-all/">ffmpeg-all</a></b>(1), <b><a href="/docs/linux/man/1-ffplay/">ffplay</a></b>(1), <b><a href="/docs/linux/man/1-ffprobe/">ffprobe</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-scaler/">ffmpeg-scaler</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-resampler/">ffmpeg-resampler</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-codecs/">ffmpeg-codecs</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-bitstream-filters/">ffmpeg-bitstream-filters</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-formats/">ffmpeg-formats</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-devices/">ffmpeg-devices</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-protocols/">ffmpeg-protocols</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-filters/">ffmpeg-filters</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>
