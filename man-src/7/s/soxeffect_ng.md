---
title: "soxeffect_ng(7)"
name: "soxeffect_ng"
section: "7"
letter: "s"
url: "/docs/linux/man/7-soxeffect_ng/"
description: "SoX – Sound eXchange_ng, another Swiss Army knife of audio manipulation"
---

<p>SoX – Sound eXchange_ng, another Swiss Army knife of audio manipulation</p> <h2>SYNOPSIS</h2>
<pre><code>sox_ng [global-options] [format-options] infile1
	[[format-options] infile2] ... [format-options] outfile
	[effect [effect-options]] ...
play_ng [global-options] [format-options] infile1
	[[format-options] infile2] ... [format-options]
	[effect [effect-options]] ...
rec_ng [global-options] [format-options] outfile
	[effect [effect-options]] ...</code></pre><h2>DESCRIPTION</h2> <h3>Introduction</h3>
<p>SoX reads and writes audio files in most popular formats and can optionally apply effects to them. It can combine multiple input sources, synthesize audio and, on many systems, act as a general purpose audio player or as a multitrack audio recorder. It can also split the input into multiple output files.</p>
<p>All SoX functionality is available using just the <b>sox_ng</b> command. To simplify playing and recording audio, if SoX is invoked as <b>play_ng</b>, the output file is automatically set to be the default sound device and, if invoked as <b>rec_ng</b>, the default sound device is used as an input source. Additionally, the <b>soxi_ng</b> command provides a convenient way to query audio file header information.</p>
<p>The heart of SoX is a library called <b>libsox_ng</b>. Those interested in extending SoX or using it in other programs should refer to the <b>libsox_ng</b> manual page.</p>
<p>SoX is a command-line audio processing tool particularly suited to making quick, simple edits and to batch processing. If you need an interactive, graphical audio editor, use <b><a href="/docs/linux/man/1-audacity/">audacity</a></b>(1).</p>

<table> <tr> <td style="text-align: center;">*</td> <td style="text-align: center;">*</td> <td style="text-align: center;">*</td> </tr>
</table>
<p>The overall SoX processing chain can be summarized as follows:</p>

<table> <tr> <td>Input(s) → Combiner → Effects → Output(s)</td> </tr>
</table>
<p>On the SoX command line, the positions of the Output(s) and the Effects are swapped w.r.t. the logical flow just shown and, while options pertaining to files are placed before their respective file names, the opposite is true for effects. To show how this works in practice, here is a selection of examples of how SoX might be used. The simple</p>

<pre>   sox_ng recital.au recital.wav

</pre><p>translates an audio file in Sun AU format to a Microsoft WAV file, while</p>
<pre>   sox_ng recital.au -b 16 recital.wav channels 1 rate 16k fade 3 norm

</pre><p>performs the same format translation but also applies four effects (down-mix to one channel, sample rate change, fade in and normalize) and stores the result at a bit-depth of 16.</p>
<pre>   sox_ng -r 16k -e signed -b 8 -c 1 voice-memo.raw voice-memo.wav

</pre><p>converts `raw' (a.k.a. `headerless') audio to a self-describing file format,</p>
<pre>   sox_ng slow.aiff fixed.aiff speed 1.027

</pre><p>adjusts audio speed,</p>
<pre>   sox_ng short.wav long.wav longer.wav

</pre><p>concatenates two audio files and</p>
<pre>   sox_ng -m music.mp3 voice.wav mixed.flac

</pre><p>mixes together two audio files.</p>
<pre>   play_ng &quot;The Moonbeams/Greatest/*.ogg&quot; bass +3

</pre><p>plays a collection of audio files applying a bass boosting effect,</p>
<pre>   play_ng -n -c1 synth sin %-12 sin %-9 sin %-5 sin %-2 fade h 0.1 1 0.1

</pre><p>plays a synthesized `A minor seventh' chord with a pipe organ sound,</p>
<pre>   rec_ng -c 2 radio.aiff trim 0 30:00

</pre><p>records half an hour of stereo audio and</p>
<pre>   play_ng -q take1.aiff &amp; rec -M take1.aiff take1-dub.aiff

</pre><p>(with a POSIX shell and where supported by hardware) records a new track in a multitrack recording. Finally,</p>
<pre>   rec_ng -r 44100 -b 16 -e signed-integer -p \
	silence 1 0.50 0.1% 1 10:00 0.1% | \
	sox_ng -p song.ogg silence 1 0.50 0.1% 1 2.0 0.1% : \
	newfile : restart

</pre><p>records a stream of audio such as an LP or cassette and splits it into multiple audio files at points where there are two seconds of silence. Also, it does not start recording until it detects some sound and stops after it sees ten minutes of silence.</p><p>The above is just an overview of SoX's capabilities. Detailed explanations of how to use all SoX parameters, file formats and effects can be found below in this manual, in <b>soxformat_ng</b>(7) and in <b>soxi_ng</b>(1).</p> <h3>File Format Types</h3>
<p>SoX can work with `self-describing' and `raw' audio files. `Self-describing' formats (e.g. WAV, FLAC, MP3) have a header that completely describes the signal and encoding attributes of the audio data that follows. `raw' or `headerless' formats do not contain this information, so the audio characteristics of these must be described on the SoX command line, except for a few which can be inferred from the filename extension such as <b>.gsm</b>, always <b>-c1 -r8000 -e gsm</b>, and named raw formats like <b>.f32</b>, .s16 and .ul which give the encoding but not the sample rate or number of channels.</p>
<p>The following four characteristics are used to describe the format of audio data:</p>
<dl> 
<dt>sample rate</dt> 
<dd>The sample rate in samples per second (`Hertz' or `Hz'). Digital telephony traditionally uses a sample rate of 8000Hz (8kHz) though 16 and even 32kHz are becoming more common. Audio Compact Discs use 44100Hz (44.1kHz), Digital Audio Tape and many computer systems use 48kHz and professional audio systems often use 96kHz.</dd> 
<dt>sample size</dt> 
<dd>The number of bits used to store each sample. Today, 16-bit is commonly used, 8-bit was popular in the early days of computer audio and 24-bit is used in the professional audio arena.</dd> 
<dt>data encoding</dt> 
<dd>The way in which each audio sample is represented (or `encoded'). Some encodings have variants with different byte-orderings or bit-orderings, some compress the audio data so that it takes up less disk space or transmission bandwidth than uncompressed formats. Commonly-used encoding types include floating point, μ-law, ADPCM, signed-integer PCM, MP3 and FLAC.</dd> 
<dt>channels</dt> 
<dd>The number of audio channels contained in the file. One (`mono') and two (`stereo') are widely used and `surround sound' audio typically contains six or more channels.</dd>
</dl>
<p>The term `bit rate' is a measure of the amount of storage occupied by an encoded audio signal per unit of time. It can depend on all of the above and is typically denoted as a number of kilobits per second (kbps). An A-law telephony signal has a bit rate of 64 kbps, MP3-encoded stereo music typically has a bit rate of 128-196 kbps and FLAC-encoded stereo music typically has a bit rate of 550-760 kbps.</p>
<p>Most self-describing formats also allow textual `comments' to be embedded in the file that can be used to describe the audio in some way, e.g. for music, the title, the author, etc.</p>
<p>One important use of audio file comments is to convey `Replay Gain' information. SoX can apply Replay Gain automatically for formats that contain comments but does not generate it. By default, SoX copies comments from the first input file to output files that support comments, so output files may contain Replay Gain information which is incorrect. This can be fixed, when converting input files with <b>--replay-gain</b> enabled, by removing all comments using <b>--comment &quot;&quot;</b> or removing just the REPLAYGAIN comment with</p>

<pre>soxi_ng -a in.au | grep -v REPLAYGAIN &gt; comments
sox_ng --replay-gain=track in.au --comment-file comments out.au

</pre> <h3>Determining and setting the File Format</h3>
<p>SoX uses several mechanisms to determine or set the format of an audio file. Depending on the circumstances, individual characteristics may be determined or set using different mechanisms.</p>
<p>To determine the format of an input file, SoX uses, in order of precedence and as given or available:</p>
<dl> 
<dt>1.</dt> 
<dd>Command-line format options,</dd> 
<dt>2.</dt> 
<dd>The contents of the file header,</dd> 
<dt>3.</dt> 
<dd>The filename extension.</dd>
</dl>
<p>To set the output file format, SoX uses, in order of precedence and as given or available:</p>
<dl> 
<dt>1.</dt> 
<dd>Command-line format options,</dd> 
<dt>2.</dt> 
<dd>The filename extension,</dd> 
<dt>3.</dt> 
<dd>The input file format characteristics or the closest that is supported by the output file type.</dd>
</dl>
<p>For all files, SoX exits with an error if the file type cannot be determined. Command-line format options may need to be added or changed to resolve the problem.</p> <h3>Playing &amp; Recording Audio</h3>
<p>The <b>play_ng</b> and <b>rec_ng</b> commands are provided so that basic playing and recording is as simple as</p>

<pre>   play_ng existing-file.wav

</pre><p>and</p>
<pre>   rec_ng new-file.wav

</pre><p>These two commands are functionally equivalent to</p>
<pre>   sox_ng existing-file.wav -d

</pre><p>and</p>
<pre>   sox_ng -d new-file.wav

</pre><p>Further options and effects (as described below) can be added to the commands in either form.</p>
<table> <tr> <td style="text-align: center;">*</td> <td style="text-align: center;">*</td> <td style="text-align: center;">*</td> </tr>
</table>
<p>When playing a file with a sample rate that is not supported by the audio output device, SoX automatically invokes the <b>rate</b> effect to perform the necessary sample rate conversion. For compatibility with old hardware, the default <b>rate</b> quality level is set to `low'. This can be changed by explicitly specifying the <b>rate</b> effect with a different quality level, e.g.</p>

<pre>   play_ng ... rate -m

</pre><p>or by using the <b>--play-rate-arg</b> option (see below).</p>
<table> <tr> <td style="text-align: center;">*</td> <td style="text-align: center;">*</td> <td style="text-align: center;">*</td> </tr>
</table>
<p>On some systems, SoX allows the audio playback volume to be adjusted while using <b>play_ng</b>. Where supported, this is achieved by tapping the `<b>v</b>' &amp; `<b>V</b>' keys during playback. If there is a <b>softvol</b> effect in the chain, these keys will adjust that instead of the hardware mixer.</p>
<p>To help with setting a suitable recording level, SoX includes a peak level meter which can be invoked (before making the actual recording) as follows:</p>

<pre>   rec_ng -n

</pre><p>The recording level should be adjusted (using the system-provided mixer program, not SoX) so that the meter is, at most, occasionally full scale and never `in the red' (an exclamation mark is shown). See the <b>-S</b> (<b>--show-progress</b>) option below.</p><h3>Accuracy</h3>
<p>Many file formats that compress audio discard some of the audio signal information. Converting to such a format and back again will not produce an exact copy of the original audio. This is the case for many formats used in telephony (e.g. A-law, GSM) where low signal bandwidth is more important than high audio fidelity and for formats used in portable music players (e.g. MP3, Ogg Vorbis) where adequate fidelity can be retained even with the large compression ratios that are needed to make portable players practical.</p>
<p>Formats that discard audio signal information are called `lossy'. Formats that do not are called `lossless'. The term `quality' is used as a measure of how closely the original audio signal is reproduced when using a lossy format.</p>
<p>Audio file conversion with SoX is lossless when it can be, i.e. when not using lossy compression, when not reducing the sampling rate or number of channels and when the number of bits used in the destination format is not less than in the source format. For example, converting from an 8-bit PCM format to a 16-bit PCM format is lossless but converting from an 8-bit PCM format to (8-bit) A-law isn't.</p>
<p>SoX converts all audio files to an internal, uncompressed 32-bit format before performing any audio processing. This means that manipulating a file that is stored in a lossy format can cause further losses in audio fidelity. E.g. with</p>

<pre>   sox_ng long.mp3 short.mp3 trim 10

</pre><p>SoX first decompresses the input MP3 file, then applies the <b>trim</b> effect and finally creates the output MP3 file by recompressing the audio with a possible reduction in fidelity above that which occurred when the input file was created. Hence, if what is ultimately desired is lossily compressed audio, it is best to perform all audio processing using lossless file formats and then convert to the lossy format only at the final stage. Applying multiple effects with a single SoX invocation will, in general, produce more accurate results than those produced using multiple SoX invocations.</p><h3>Dithering</h3>
<p>Dithering is a technique used to maximize the dynamic range of audio stored at a particular bit-depth. Any distortion introduced by quantization is decorrelated by adding a small amount of white noise to the signal. In most cases, SoX can determine whether the selected processing requires dither and will add it during output formatting if appropriate.</p>
<p>By default, SoX automatically adds TPDF dither when the output bit-depth is less than 24 and any of the following are true:</p>
<ul> <li>bit-depth reduction has been specified explicitly using a command-line option</li> <li>the output file format supports only bit-depths lower than that of the input file format</li> <li>an effect has increased the effective bit-depth within the internal processing chain</li>
</ul>
<p>For example, adjusting the volume with <b>vol 0.25</b> requires two additional bits in which to losslessly store its results (since 0.25 decimal equals 0.01 binary) so, if the input file bit-depth is 16, SoX's internal representation will use 18 bits after processing this volume change. In order to store the output at the same depth as the input, dithering is used to remove the additional bits.</p>
<p>Use the <b>-V</b> option to see what processing SoX has automatically added. The <b>-D</b> (<b>--no-dither</b>) option may be given to override automatic dithering. To invoke dithering manually (e.g. to select a noise-shaping curve) use the <b>dither</b> effect.</p> <h3>Clipping</h3>
<p>Clipping is distortion that occurs when an audio signal level (or `volume') exceeds the range of the chosen representation. In most cases, clipping is undesirable and so should be corrected by adjusting the level prior to the point in the processing chain at which it occurs.</p>
<p>In SoX, clipping can happen when using the <b>vol</b> or <b>gain</b> effects to increase the audio volume. Clipping can also occur with many other effects, when converting one format to another and even when simply playing the audio.</p>
<p>Playing an audio file often involves resampling and processing by analog components and that can introduce a DC offset or amplification, all of which can produce distortion if the audio signal level was initially too close to the clipping point.</p>
<p>For these reasons, it is usual to make sure that an audio file's signal level has some `headroom', i.e. it does not exceed a particular level below the maximum possible level of the given representation. Some standards bodies recommend as much as 9dB headroom, but in most cases, 3dB (≈ 70% linear) is enough. Note that this wisdom seems to have been lost in modern music production; in fact, many CDs, MP3s, etc. are now mastered at levels <i>above</i> 0dBFS and the audio is clipped as delivered.</p>
<p>SoX's <b>stat</b> and <b>stats</b> effects can assist in determining the signal level of an audio file. The <b>gain</b> or <b>vol</b> effect can be used to prevent clipping, e.g.</p>

<pre>   sox_ng dull.wav bright.wav gain -6 treble +6

</pre><p>guarantees that the treble boost will not clip.</p><p>If clipping occurs at any point during processing, SoX displays a warning message to that effect.</p>
<p>See the global <b>-G</b> (<b>--guard</b>) option and the <b>gain</b> and <b>norm</b> effects.</p> <h3>Input File Combining</h3>
<p>SoX's input combiner can be configured with the <b>--combine</b> global option to combine multiple files using one of the following methods: <b>concatenate</b>, <b>sequence</b>, <b>mix</b>, <b>mix-power</b>, <b>merge</b> and <b>multiply</b>, with shorthands <b>-m</b> for <b>--combine mix</b>, <b>-M</b> for <b>merge</b> and <b>-T</b> for <b>multiply</b>.</p>
<p>The default is <b>sequence</b> for <b>play_ng</b>, and <b>concatenate</b> for <b>sox_ng</b>.</p>
<p>For methods other than <b>sequence</b>, multiple input files must have the same sampling rate. If necessary, separate SoX invocations can be used to make sampling rate adjustments prior to combining them. and, with <b>concatenate</b>, the input files must also have the same number of channels.</p>
<p>The <b>sequence</b> combining method is similar to <b>concatenate</b> in that the audio from each input file is sent serially to the output file but here, the output file may be closed and reopened at the transition between input files. This may be just what is needed when sending different types of audio to an output device but is not generally useful when the output is a normal file.</p>
<p>With the <b>mix</b> or <b>mix-power</b> combining methods, the number of channels in each input file need not be the same but SoX issues a warning if they are not and some channels in the output file will not contain audio from every input file. A mixed audio file cannot be unmixed without reference to the original input files.</p>
<p>If the <b>merge</b> combining method is selected the number of channels in each input file need not be the same and a merged audio file comprises all channels from all the input files and unmerging is possible using multiple invocations of SoX with the <b>remix</b> effect. For example, two mono files could be merged to form one stereo file and the first and second mono files would become the left and right channels of the stereo file.</p>
<p>The <b>multiply</b> combining method multiplies the sample values of corresponding channels treated as numbers in the interval -1 to +1. If the number of channels in the input files is not the same, the missing channels will contain silence.</p>
<p>When combining input files, SoX applies any specified effects (including, for example, the <b>vol</b> volume adjustment effect) after the audio has been combined. However, it is often useful to be able to set the volume of the inputs individually (i.e. `balance' them) before combining takes place. For all combining methods, input file volume adjustments can be made manually using the <b>-v</b> option, which can be given for one or more input files. If it is given for only some of the input files, the others receive no volume adjustment. In some circumstances, automatic volume adjustments may be applied. The global <b>-V</b> option can be used to show the input file volume adjustments that have been selected manually or automatically.</p>
<p>Some special considerations need to made when mixing input files:</p>
<p>Unlike the other methods, <b>mix</b> combining can cause clipping in the combiner if no balancing is performed. In this case, if manual volume adjustments are not given, SoX tries to ensure that clipping does not occur by automatically adjusting the volume (amplitude) of each input signal by a factor of ¹/n, where n is the number of input files. If this results in audio that is too quiet or otherwise unbalanced, the input file volumes can be set manually with <b>-v</b>. Using the <b>norm</b> effect on the mix is another alternative.</p>
<p>If mixed audio seems loud enough at some points but too quiet in others, dynamic range compression can be applied to correct this - see the <b>compand</b> effect.</p>
<p>With the <b>mix-power</b> combine method, the mixed volume is approximately equal to that of one of the input signals. This is achieved by balancing using a factor of ¹/√n instead of ¹/n. Note that this balancing factor does not guarantee that clipping will not occur but the number of clips will usually be low and the resulting distortion is usually imperceptible.</p> <h3>Output Files</h3>
<p>SoX's default behaviour is to take one or more input files and write them to a single output file.</p>
<p>This behaviour can be changed by placing the <b>newfile</b> pseudo-effect within the effects list and SoX will enter multiple output mode.</p>
<p>In multiple output mode, a new file is created when the effects prior to the <b>newfile</b> indicate that they are done. The effects chain listed after <b>newfile</b> is then started up and its output is saved to the new file.</p>
<p>In multiple output mode, a unique number is appended automatically to all filenames and, if the filename has an extension, the number is inserted before the extension. This behaviour can be customized by placing <b>%n</b> in the filename where the number should be substituted. An optional number can be placed after the <b>%</b> to indicate a minimum width for the number with leading zeroes. <b>%n</b> defaults to two digits or, if no <b>%n</b> is included, to three digits before the filename extension.</p>
<p>Multiple output mode is not very useful unless an effect that stops the effects chain is specified before <b>newfile</b>. If the end of the file is reached before the effects chain stops, no new file is created as it would be empty.</p>
<p>The following is an example of splitting the first 60 seconds of an input file into two 30 second files and ignoring the rest.</p>

<pre>   sox_ng song.wav ringtone%1n.wav trim 0 30 : newfile : trim 0 30

</pre> <h3>Stopping SoX</h3>
<p>Usually, SoX completes its processing and exits automatically once it has read all audio data from the input files.</p>
<p>It can also be terminated earlier by sending it an interrupt signal, usually by pressing the keyboard interrupt key which is normally Ctrl-C. This is required in some circumstances such as when using SoX to make a recording. When SoX is playing multiple files, Ctrl-C behaves slightly differently: pressing it once skips to the next file; pressing it twice in quick succession causes SoX to exit.</p>
<p>Another way to stop processing early is to use an effect that has a time period or sample count; the <b>trim</b> effect is an example of this. Once all effects chains have stopped, SoX stops.</p> <h2>FILENAMES</h2>
<p>Filenames can be simple file names, relative or absolute path names, URLs (for input files only) or special filenames. URL support requires one of the <b>wget</b>, <b>wget2</b> or <b>curl</b> programs to be installed.</p>
<p>Giving SoX an input or output filename that is the same as the name of a SoX effect does not work since SoX will treat it as an effect specification. You can work around this by calling the file <b>./chorus</b> on Unix or <b>.\chorus</b> on MS/DOS but it is not usually a problem since most audio filenames have a filename extension after a dot, which effect names do not.</p>
<p>Using the same file name as an input and an output is unlikely to work as intended because it is likely to truncate the file before reading all of it.</p> <h3>Special Filenames</h3>
<p>The following filenames may be used in certain circumstances in place of a normal filename:</p>
<dl> 
<dt><b>-</b></dt> 
<dd>SoX can be used in simple pipeline operations by using the special filename `-' which, if used as an input filename, causes SoX to read audio data from the `standard input' (stdin) and, if used as the output filename, will cause SoX to send audio data to the `standard output' (stdout). When using this option for the output file, and sometimes when using it for an input file, the file type (see <b>-t</b> below) must also be given.</dd> 
<dt><b>&quot;|</b><i>program </i>[<i>options</i>] ...<b>&quot;</b></dt> 
<dd>An initial `pipe' character specifies that the given command's standard output (stdout) should be used as an input file. Unlike the special filename <b>-</b>, this can be used for several inputs to one SoX command. For example, if a program genw generates a mono WAV signal on its standard output, the following command makes a stereo file from two generated signals:  <pre>   sox_ng -M &quot;|genw --imd -&quot; &quot;|genw --thd -&quot; out.wav

    </pre> For headerless (raw) audio and some other formats, <b>-t</b> needs to be given before the input command.</dd> 
<dt><b>&quot;</b><i>wildcard-filename</i><b>&quot;</b></dt> 
<dd>Specifies that filename `globbing' (wildcard matching) should be performed by SoX instead of by the shell if the <i>wildcard-filename</i> contains the characters <b>*</b>, <b>?</b> or characters ranges such as <b>[A-Z]</b>. This allows a single set of file options to be applied to a group of files. For example, if the current directory contains three files, file1.vox, file2.vox and file3.vox,  <pre>   play_ng --rate 6k *.vox

    </pre> is expanded by the shell (in most environments) to  <pre>   play_ng --rate 6k file1.vox file2.vox file3.vox

    </pre> which only treats the first `vox' file as having a sample rate of 6k. With  <pre>   play_ng --rate 6k &quot;*.vox&quot;

    </pre> the given sample rate option is applied to all the files. <p>If you do not want SoX to glob the filenames, you can use the option <b>--no-glob</b> before each filename that should not be globbed, which is necessary if you need to process files whose names contain wildcard characters.</p> </dd> 
<dt><b>-p</b>, <b>--sox-pipe</b></dt> 
<dd>This can be used in place of an output filename to specify that its output will be used as the input to another SoX command. For example, in the command:  <pre>   play_ng &quot;|sox_ng -n -p synth 2&quot; &quot;|sox_ng -n -p synth 2 tremolo 10&quot;

    </pre> <b>play_ng</b> thinks it's playing two files in succession that come from pipes, but in fact they both come from other invocations of SoX, each with different effects. <p><b>-p</b> is in fact an alias for `<b>-t sox -</b>'.</p> </dd> 
<dt><b>-d</b>, <b>--default-device</b></dt> 
<dd>This can be used in place of an input or output filename to specify that the default audio device (if one has been built into SoX) is to be used. This is akin to invoking <b>rec_ng</b> or <b>play_ng</b> as described above.</dd> 
<dt><b>-n</b>, <b>--null</b></dt> 
<dd>This can be used in place of an input or output filename to specify that a `null file' is to be used. Here, `null file' refers to a SoX-specific mechanism and is not related to any operating system mechanism with some special name. <p>Using a null file as an input is equivalent to using a normal audio file that contains an infinite amount of silence and, as such, is not generally useful unless used with an effect that specifies a finite time length such as <b>trim</b> or <b>synth</b>.</p> <p>Using a null file as an output amounts to discarding the audio and is mainly useful with effects that produce information about the audio instead of affecting it such as <b>noiseprof</b>, <b>stat</b> and <b>spectrogram</b>.</p> <p>The sampling rate associated with a null file is by default 48kHz but, as with a normal file, this can be overridden using format options such as <b>-r</b> (see below).</p> </dd>
</dl> <h3>Supported File and Audio Device Types</h3>
<p>See <b>soxformat_ng</b>(7) for a list and description of the supported file formats and audio device drivers.</p> <h2>OPTIONS</h2> <h3>Global Options</h3>
<p>These options can be specified on the command line at any point before the first effect name.</p>
<p>The <b>SOX_OPTS</b> environment variable can be used to provide alternative default values for SoX's global options. See <b>ENVIRONMENT</b> (below).</p>
<dl> 
<dt><b>--buffer</b> <i>bytes</i>, <b>--input-buffer</b> <i>bytes</i></dt> 
<dd>Set the size in bytes of the buffers used for processing audio (default 8192). <b>--buffer</b> applies to input, effects and output processing; <b>--input-buffer</b> applies only to input processing, for which it overrides <b>--buffer</b> if both are given. <p>Large values for <b>--buffer</b> may cause SoX to be become slow to respond to requests to terminate or to skip to the next input file.</p> </dd> 
<dt><b>--clobber</b></dt> 
<dd>Don't prompt before overwriting an existing file that has the same name as an output file. This is the default behaviour; to override it, use <b>--no-clobber</b>.</dd> 
<dt><b>--combine concatenate</b>|<b>merge</b>|<b>mix</b>|<b>mix-power</b>|<b>multiply</b>|<b>sequence</b></dt> 
<dd>Select the input file combining method. See <b>Input File Combining</b> above for a description of them.</dd> 
<dt><b>-D</b>, <b>--no-dither</b></dt> 
<dd>Disable automatic dither - see <b>Dithering</b> above. This may be useful to ensure that SoX produces the same output in successive runs or if a file has been converted from 16 to 24 bit with the intention of doing some processing on it, but in fact no processing is needed after all and the original 16 bit file has been lost, in which case no dither is needed when converting the file back to 16 bits. See the <b>stats</b> effect for how to determine the actual bit-depth of the audio within a file.</dd> 
<dt><b>--effects-file </b><i>filename</i></dt> 
<dd>Read a file to obtain all effects and their arguments. The file is parsed as if the values were specified on the command line. A new line can be used in place of the special <b>:</b> marker to separate effect chains. For convenience, such markers at the end of the file are normally ignored; if you want to specify an empty last effects chain, use an explicit <b>:</b> by itself on the last line of the file. This option causes any effects specified on the command line to be discarded.</dd> 
<dt><b>-G</b>, <b>--guard</b></dt> 
<dd>Automatically invoke the <b>gain</b> effect to guard against clipping. E.g.  <pre>   sox_ng -G in.au -b 16 out.au rate 44100 dither -s

    </pre> is shorthand for  <pre>   sox_ng in.au -b 16 out.au gain -h rate 44100 gain -rh dither -s

    </pre> See <b>-V,</b> <b>--norm,</b> and the <b>gain</b> effect.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show SoX's version number and usage information.</dd> 
<dt><b>--help-effect </b><i>name</i></dt> 
<dd>Show usage information for the specified effect. The name <b>all</b> can be used to show it for all available effects.</dd> 
<dt><b>--help-format </b><i>name</i></dt> 
<dd>Show information about the specified file format. The name <b>all</b> can be used to show information for all supported formats.</dd> 
<dt><b>--i</b>, <b>--info</b></dt> 
<dd>If given as the first parameter to <b>sox_ng</b>, behave as <b>soxi_ng</b>.</dd> 
<dt><b>-m</b>|<b>-M</b></dt> 
<dd>Equivalent to <b>--combine mix</b> and <b>--combine merge</b> respectively.</dd> 
<dt><b>--magic</b></dt> 
<dd>If SoX has been built with the optional `libmagic' library, this option enables its use in helping to detect audio file types.</dd> 
<dt><b>--multi-threaded</b>|<b>--single-threaded</b></dt> 
<dd>By default, SoX is `single threaded' but if the <b>--multi-threaded</b> option is given, SoX processes audio channels for most multichannel effects in parallel on hyperthreading and multicore processors. <p>A larger buffer size than the default may be needed to benefit more from multithreaded processing (e.g. 131072; see <b>--buffer</b> above) and setting OMP_WAIT_POLICY=PASSIVE in the environment before launching SoX avoids a defect in OpenMP that can make it incredibly slow if several invocations of SoX are running simultaneously.</p> </dd> 
<dt><b>--no-clobber</b></dt> 
<dd>Prompt before overwriting an existing file with the same name as that given for the output file. <p>Unintentionally overwriting a file is easier than you might think, for example, if you accidentally enter</p>  <pre>   sox_ng file1 file2 effect1 effect2 ...

    </pre> when what you really meant was  <pre>   play_ng file1 file2 effect1 effect2 ...

    </pre> then, without this option, file2 will be overwritten. Hence, using this option is recommended and can be set in the <b>SOX_OPTS</b> environment variable (see <b>ENVIRONMENT</b> below).</dd> 
<dt><b>--norm</b>[<b>=</b><i>dB-level</i>]</dt> 
<dd>Automatically invoke the <b>gain</b> effect to guard against clipping and to normalize the audio. E.g.  <pre>   sox_ng --norm in.au -b 16 out.au rate 44100 dither -s

    </pre> is shorthand for  <pre>   sox_ng in.au -b 16 out.au gain -h rate 44100 gain -nh dither -s

    </pre> Optionally, the audio can be normalized to a given level, usually below 0 dBFS:  <pre>   sox_ng --norm=-3 in.au out.au

    </pre> See <b>-V</b>, <b>-G</b> and the <b>gain</b> effect.</dd> 
<dt><b>--play-rate-arg </b><i>arg</i></dt> 
<dd>Selects a quality option to be used when the <b>rate</b> effect is invoked automatically when playing audio. This option is typically set via the <b>SOX_OPTS</b> environment variable (see <b>ENVIRONMENT</b> below) and its default value, when playing, is <b>-l</b> (low quality but fast). See the <b>rate</b> effect for other alternatives.</dd> 
<dt><b>--plot gnuplot</b>|<b>octave</b>|<b>off</b></dt> 
<dd>If not set to <b>off</b> (the default if <b>--plot</b> is not given), run in a mode that can be used in conjunction with the <b>gnuplot</b> program or the GNU Octave program to assist with the selection and configuration of many of the transfer function-based effects. For the first given effect that supports the selected plotting program, SoX outputs commands to plot the effect's transfer function and stops without actually processing any audio. E.g.  <pre>   sox_ng --plot octave input-file -n highpass 1320 &gt; highpass.plt
   octave highpass.plt

    </pre> </dd> 
<dt><b>-q</b>, <b>--no-show-progress</b></dt> 
<dd>Run in quiet mode when SoX wouldn't otherwise do so. This is the opposite of the <b>-S</b> option. To suppress error and warning messages, see <b>-V</b> below.</dd> 
<dt><b>-R</b></dt> 
<dd>Run in `repeatable' mode. When this option is given, SoX embeds a time stamp in the output file if its format supports comments and will seed pseudo random number generators, as used by <b>dither</b>, with that number, ensuring that successive SoX invocations with the same inputs and the same parameters yield the same output.</dd> 
<dt><b>--replay-gain track</b>|<b>album</b>|<b>off</b></dt> 
<dd>Select whether or not to apply replay gain adjustment to input files. The default is <b>off</b> for <b>sox_ng</b> and <b>rec_ng</b>, <b>album</b> for <b>play_ng</b> when (at least) the first two input files are tagged with the same Artist and Album names and <b>track</b> for <b>play_ng</b> otherwise.</dd> 
<dt><b>-S</b>, <b>--show-progress</b></dt> 
<dd>Display input file format/header information, processing progress as a percentage of the input file(s), elapsed time, remaining time (if known, in brackets) and the number of samples written to the output file. Also shown is a peak level meter, and an indication of whether clipping has occurred. The peak level meter shows up to two channels and is calibrated for digital audio as follows:  <table> <tr> <td style="text-align: center;"><i>dB FSD</i></td> <td><i>Display</i></td> <td style="text-align: center;"><i> </i></td> <td><i>dB FSD</i></td> <td>Display</td> </tr> <tr> <td style="text-align: center;">-25</td> <td>-</td> <td> </td> <td style="text-align: center;">-11</td> <td>====</td> </tr> <tr> <td style="text-align: center;">-23</td> <td>=</td> <td> </td> <td style="text-align: center;">-9</td> <td>====-</td> </tr> <tr> <td style="text-align: center;">-21</td> <td>=-</td> <td> </td> <td style="text-align: center;">-7</td> <td>=====</td> </tr> <tr> <td style="text-align: center;">-19</td> <td>==</td> <td> </td> <td style="text-align: center;">-5</td> <td>=====-</td> </tr> <tr> <td style="text-align: center;">-17</td> <td>==-</td> <td> </td> <td style="text-align: center;">-3</td> <td>======</td> </tr> <tr> <td style="text-align: center;">-15</td> <td>===</td> <td> </td> <td style="text-align: center;">-1</td> <td>=====!</td> </tr> <tr> <td style="text-align: center;">-13</td> <td>===-</td> </tr> </table> <p>A three-second peak-held value of the headroom in dBs is shown to the right of the meter if the headroom is less than 6dB.</p> <p>This option is enabled by default when using SoX to play or record audio but can be disabled with <b>-q</b>.</p> </dd> 
<dt><b>-T</b></dt> 
<dd>Equivalent to <b>--combine multiply</b></dd> 
<dt><b>--temp </b><i>directory</i></dt> 
<dd>Specify that any temporary files should be created in the given directory. This can be useful if there are permission or free space problems with the default location. In this case, using `<b>--temp .</b>' (to use the current directory) is often a good solution.</dd> 
<dt><b>--version</b></dt> 
<dd>Show SoX's version number and exit.</dd>
</dl>
<dl> 
<dt><b>-V</b>[<i>level</i>]</dt> 
<dd>Set verbosity. This is particularly useful for seeing how any automatic effects have been invoked by SoX. <p>SoX displays messages on the console (stderr) according to the following verbosity levels:</p> </dd>
</dl> <dl> 
<dt>0</dt> 
<dd>No messages are shown at all; use the exit status to determine if an error has occurred.</dd> 
<dt>1</dt> 
<dd>Only error messages are shown. These are generated if SoX cannot complete the requested commands.</dd> 
<dt>2</dt> 
<dd>Warning messages are also shown. These are generated if SoX can complete the requested commands but not exactly according to the requested command parameters, or if clipping occurs. This is the default.</dd> 
<dt>3</dt> 
<dd>Descriptions of SoX's processing phases are also shown, to see exactly how SoX is processing your audio.</dd> 
<dt>4 to 6</dt> 
<dd>Messages to help with debugging SoX are also shown.</dd>
<dd>Each occurrence of the <b>-V</b> option increases the verbosity level by 1. Alternatively, the verbosity level can be set to an absolute number by specifying it immediately after the <b>-V</b>, e.g. <b>-V0</b> shuts it up.</dd></dl> <h3>Input File Options</h3>
<p>These options apply to the first input filename that follows them on the command line.</p>
<dl> 
<dt><b>--ignore-length</b></dt> 
<dd>Override the audio length given in an audio file's header. If this option is given, SoX keeps reading audio until it reaches the end of the input file.</dd> 
<dt><b>-v</b>, <b>--volume</b> <i>factor</i></dt> 
<dd>Intended for use when combining multiple input files, this option adjusts the volume of the file that follows it on the command line by a factor of <i>factor</i>. This allows it to be `balanced' w.r.t. the other input files. This is a linear (amplitude) adjustment, so a number less than 1 decreases the volume and a number greater than 1 increases it. If a negative number is given then, in addition to the volume adjustment, the audio signal will be inverted. <p>See the <b>norm</b>, <b>vol</b> and <b>gain</b> effects, <b>Input File Balancing</b> above and the <b>Special Filenames</b>' section on <i>wildcard-filenames</i>.</p> </dd>
</dl> <h3>Input &amp; Output File Format Options</h3>
<p>These options apply to the input or output file whose name they immediately precede on the command line and are used mainly when working with headerless file formats or when specifying a format for the output file that is different from that of the input file.</p>
<dl> 
<dt><b>-b</b> <i>bits</i>, <b>--bits</b> <i>bits</i></dt> 
<dd>Set the number of bits (a.k.a. bit-depth or word length) in each encoded sample. It is not applicable to complex encodings such as MP3 or GSM and not necessary with encodings that have a fixed number of bits such as A-law, μ-law and ADPCM. <p>For an input file, the most common use for this option is to inform SoX of the number of bits per sample in a `raw' (`headerless') audio file. For example</p>  <pre>   sox_ng -r 16k -e signed -b 8 input.raw output.wav

    </pre> converts a particular `raw' file to a self-describing `WAV' file. <p>For an output file, this option can be used to set the output encoding size. By default, the output encoding size is be set to the input encoding size, provided it is supported by the output file type. For example:</p>  <pre>   sox_ng input.cdda -b 24 output.wav

    </pre> converts raw CD digital audio (16-bit, signed-integer) to a 24-bit (signed-integer) `WAV' file.</dd> 
<dt><b>-c</b> <i>CHANNELS</i>, <b>--channels</b> <i>CHANNELS</i></dt> 
<dd>Sets the number of audio channels in the audio file. This can be any number greater than zero. <p>For an input file, the most common use for this option is to inform SoX of the number of channels in a `raw' (headerless) audio file. Occasionally, it may be useful to use this option with a headered file to override the (presumably incorrect) value in the header but this is only supported with certain file types. For example:</p>  <pre>   sox_ng -r 48k -e float -b 32 -c 2 input.raw output.wav

    </pre> converts a `raw' file to a self-describing `WAV' file.  <pre>   play_ng -c 1 music.wav

    </pre> interprets the file data as belonging to a single channel regardless of what is indicated in the file header and if the file does in fact have two channels, it is played at half speed. <p>For an output file, this option provides a shorthand for specifying that the <b>channels</b> effect should be invoked in order to change (if necessary) the number of channels in the audio signal to the number given. For example, the following two commands are equivalent:</p>  <pre>   sox_ng input.wav -c 1 output.wav bass -b 24
   sox_ng input.wav      output.wav bass -b 24 channels 1

    </pre> though the second form is more flexible as it allows effects to be ordered arbitrarily.</dd> 
<dt><b>-e </b><i>ENCODING</i>, <b>--encoding</b> <i>ENCODING</i></dt> 
<dd>Set the audio encoding type, sometimes needed with file types that support more than one encoding scheme such as raw, WAV or AU but not with MP3 or FLAC. The available encoding types are as follows:</dd>
</dl> <dl> 
<dt><b>signed-integer</b></dt> 
<dd>PCM data stored as signed (`two's complement') integers. Commonly used with a 16 or 24 -bit encoding size. A value of 0 represents minimum signal power.</dd> 
<dt><b>unsigned-integer</b></dt> 
<dd>PCM data stored as unsigned integers. Commonly used with an 8-bit encoding size. A value of 0 represents maximum signal power.</dd> 
<dt><b>floating-point</b></dt> 
<dd>PCM data stored as IEEE 753 single precision (32-bit) or double precision (64-bit) floating point (`real') numbers. A value of 0 represents minimum signal power.</dd> 
<dt><b>a-law</b></dt> 
<dd>International telephony standard for logarithmic encoding to 8 bits per sample. It has a precision equivalent to roughly 13-bit PCM and is sometimes encoded with reversed bit-ordering (see the <b>-X</b> option).</dd> 
<dt><b>u-law</b>/<b>mu-law</b></dt> 
<dd>The North American telephony standard for logarithmic encoding to 8 bits per sample, a.k.a. μ-law has a precision equivalent to roughly 14-bit PCM and is sometimes encoded with reversed bit-ordering (see the <b>-X</b> option).</dd> 
<dt><b>oki-adpcm</b></dt> 
<dd>OKI (a.k.a. VOX, Dialogic, or Intel) 4-bit ADPCM has a precision equivalent to roughly 12-bit PCM. ADPCM is a form of audio compression that makes a good compromise between audio quality and encoding/decoding speed.</dd> 
<dt><b>ima-adpcm</b></dt> 
<dd>IMA (a.k.a. DVI) 4-bit ADPCM has a precision equivalent to roughly 13-bit PCM.</dd> 
<dt><b>ms-adpcm</b></dt> 
<dd>Microsoft 4-bit ADPCM has a precision equivalent to roughly 14-bit PCM.</dd> 
<dt><b>gsm-full-rate</b></dt> 
<dd>GSM is currently used for the majority of the world's digital wireless telephone calls. It utilizes several audio formats with different bit rates and associated speech quality. SoX has support for GSM's original 13kbps `Full Rate' audio format.</dd>
</dl> <dl> 
<dt> </dt> 
<dd>Encoding names can be abbreviated where this would not be ambiguous; e.g. <b>unsigned-integer</b> can be given as <b>un</b>, but not <b>u</b> (ambiguous with <b>u-law</b>). <p>For an input file, the most common use for this option is to inform SoX of the encoding of a `raw' (`headerless') audio file (see the examples in <b>-b</b> and <b>-c</b> above).</p> <p>For an output file, this option can be used (perhaps with <b>-b</b>) to set the output encoding. For example:</p>  <pre>   sox_ng input.cdda -e float output1.wav
   sox_ng input.cdda -b 64 -e float output2.wav

    </pre> converts a raw CD digital audio (16-bit signed integer) to floating point `WAV' files of single and double precision respectively. <p>If this option is not given, the output encoding will be the same as the input encoding, provided it is supported by the output file type.</p> </dd> 
<dt><b>--no-glob</b></dt> 
<dd>Specifies that filename `globbing' (wildcard matching) should not be performed by SoX on the following filename. For example, if the current directory contains the two files `five-seconds.wav' and `five*.wav', then  <pre>   play_ng --no-glob &quot;five*.wav&quot;

    </pre> can be used to play just the single file `five*.wav'.</dd> 
<dt><b>-r, </b><b>--rate</b> <i>rate</i>[<b>k</b>]</dt> 
<dd>Gives the sample rate in Hz (or kHz if followed by <b>k</b>) of the file. <p>For an input file, the most common use for this option is to inform SoX of the sample rate of a `raw' (`headerless') audio file (see the examples in <b>-b</b> and <b>-c</b> above). Occasionally it may be useful to use this option with a `headered' file to override the value in the header, though this is only supported with certain file types. For example, if audio was recorded with a sample rate of 48k from a source that played back a little too slowly, say 1.5%,</p>  <pre>   sox_ng -r 48720 input.wav output.wav

    </pre> would correct the speed by changing only the file header (but see the <b>speed</b> effect for the more usual solution to this problem). <p>For an output file, this option provides a shorthand for specifying that the <b>rate</b> effect should be invoked in order to change (if necessary) the sample rate of the audio signal to the given value. For example, the following two commands are equivalent:</p>  <pre>   sox_ng input.wav -r 48k output.wav bass -b 24
   sox_ng input.wav        output.wav bass -b 24 rate 48k

    </pre> though the second form is more flexible as it allows <b>rate</b> options to be given and allows the effects to be ordered arbitrarily.</dd> 
<dt><b>-t</b>, <b>--type</b> <i>FILE-TYPE</i></dt> 
<dd>Give the type of an audio file. For both input and output files, this option is commonly used to inform SoX of the type a `headerless' audio file where the actual/desired type cannot be determined from the filename extension. For example:  <pre>   another-command | sox_ng -t mp3 - output.wav
   sox_ng input.wav -t raw output.bin

    </pre> It can also be used to override the type implied by an input filename extension but, if overriding with a type that has a header, SoX exit with an error message if such a header is not actually present. <p>There are also pseudo filetypes that tell SoX to use a specified format module that handles more than one type of audio file such as <b>-t sndfile</b> and <b>-t ffmpeg</b> or when a type of file can be handled by several different format modules, such as WAV files containing MP3-encoded data.</p> <p>Furthermore, the file type can be used to select a particular audio device driver for recording and playing.</p> <p>See <b>soxformat_ng</b>(7) for a list of supported file types.</p> </dd>
</dl>
<p><b>-L</b>, <b>--endian little</b> <br/> <b>-B</b>, <b>--endian big</b> <br/> <b>-x</b>, <b>--endian swap</b></p>

<dl> 
<dt> </dt> 
<dd>These options specify whether the byte order of the audio data is, respectively, `little endian', `big endian' or the opposite to that of the system on which SoX is being used. Endianness applies only to data encoded as floating point or as signed or unsigned integers of 16 or more bits. It is often necessary to specify one of these options for headerless files and sometimes necessary for (otherwise) self-describing files. A given endian-setting option may be ignored for an input file whose header contains a specific endianness identifier or for an output file that is actually an audio device. <p><b>N.B.</b> Unlike other format characteristics, the endianness (byte, nibble, &amp; bit ordering) of the input file is not automatically used for the output file. For example, when the following is run on a little-endian system:</p>  <pre>   sox_ng -B audio.s16 trimmed.s16 trim 2

    </pre> trimmed.s16 will be created as little-endian;  <pre>   sox_ng -B audio.s16 -B trimmed.s16 trim 2

    </pre> must be used to preserve big-endianness in the output file. <p>The <b>-V</b> option can be used to check the selected orderings.</p> </dd> 
<dt><b>-N</b>, <b>--reverse-nibbles</b></dt> 
<dd>Specifies that the nibble ordering of the samples (i.e. the 2 halves of a byte) should be reversed, which is sometimes useful with ADPCM-based formats. <p>See the N.B. in the section on <b>-x</b> above.</p> </dd> 
<dt><b>-X</b>, <b>--reverse-bits</b></dt> 
<dd>Specifies that the bit ordering of the samples should be reversed, which is sometimes useful with a few (mostly headerless) formats. <p>See the N.B. in the section on <b>-x</b> above.</p> </dd>
</dl> <h3>Output File Format Options</h3>
<p>These options only apply to output files and may only precede an output filename on the command line.</p>
<dl> 
<dt><b>--add-comment </b><i>TEXT</i></dt> 
<dd>Append a comment to the output file header (where applicable).</dd> 
<dt><b>--comment </b><i>TEXT</i></dt> 
<dd>Specify the comment text to store in the output file header (where applicable). <p>SoX provides a default comment `Processed by SoX' if this option (or <b>--comment-file</b>) is not given. To specify that no comment should be stored in the output file, use <b>--comment &quot;&quot; .</b></p> </dd> 
<dt><b>--comment-file </b><i>FILENAME</i></dt> 
<dd>Specify a file containing the comment text to store in the output file header (where applicable).</dd> 
<dt><b>-C</b>, <b>--compression</b> <i>FACTOR</i></dt> 
<dd>Set the compression factor for variably-compressed output file formats. If this option is not given then a default compression factor applies. The compression factor is interpreted differently for different compressed file formats; see the description of the file formats that use this option in <b>soxformat_ng</b>(7) for more information.</dd>
</dl> <h2>EFFECTS</h2>
<p>In addition to converting, playing and recording audio files, SoX can be used to invoke a number of audio effects. Multiple effects may be applied by specifying them one after the other at the end of the SoX command line, forming an `effects chain'. Note that applying multiple effects in real time (i.e. when playing audio) may require a high performance computer.</p>
<p>Some of the SoX effects are primarily intended to be applied to a single instrument or `voice'. To facilitate this, the <b>remix</b> effect and the global SoX option <b>-M</b> can be used to isolate then recombine tracks from a multitrack recording.</p> <h3>Multiple Effects Chains</h3>
<p>A single effects chain is made up of one or more effects. Audio from the input runs through the chain until either the end of the input file is reached or an effect terminates the chain.</p>
<p>SoX supports running multiple effects chains over the input audio. In this case, when one chain indicates that it is done processing audio, the audio data is sent through the next effects chain. This continues until either no more effects chains exist or the input has reached the end of the file.</p>
<p>Effects chains can be separated by placing a <b>:</b> (colon) after an effect; any following effects are a part of a new effects chain.</p>
<p>It is important to place the effect that stops the chain as the first effect in the chain because any samples that are buffered by effects to the left of the terminating effect will be discarded. The amount of samples discarded is related to the <b>--buffer</b> option and it should be kept small, relative to the sample rate, if the terminating effect cannot be first. Further information on stopping effects can be found in the <b>Stopping SoX</b> section.</p>
<p>There are a few pseudo-effects that can help when using multiple effects chains. These include <b>newfile</b>, which starts writing to a new output file before moving to the next effects chain, and <b>restart</b>, which moves back to the first effects chain. Pseudo-effects must be specified as the first effect in a chain and as the only effect in a chain (i.e. they must have a <b>:</b> before and after them).</p>
<p>Here is an example of multiple effects chains. It splits the input file into multiple files, each of 30 seconds in length and each output filename will have unique number in its name, as documented in the <b>Output Files</b> section.</p>

<pre>   sox_ng in.au out.au trim 0 30 : newfile : restart

</pre> <h3>Common Notation And Parameters</h3>
<p>In the descriptions that follow, [square brackets] are used to denote parameters that are optional, {braces} to denote those that are both optional and repeatable, &lt;angle brackets&gt; to denote those that are repeatable but not optional and pipe characters `|' separate options from which to choose one of several alternatives. Where applicable, default values for optional parameters are shown (in parentheses).</p>
<p>The following parameters are used with, and have the same meaning for, several effects:</p>
<dl> 
<dt><i>frequency</i></dt> 
<dd>A frequency in Hz or, if followed by <b>k</b>, in kHz or, if preceded by <b>%</b>, in semitones relative to A (440Hz); alternatively, scientific note names (e.g. E2) may be used.</dd> 
<dt><i>gain</i></dt> 
<dd>A power gain in dB. Zero gives no gain, less than zero gives an attenuation and greater than zero amplifies.</dd> 
<dt><i>duration</i></dt> 
<dd>See <b>Time Specifications</b> below.</dd> 
<dt><i>position</i></dt> 
<dd>A position within the audio stream; the syntax is [<b>=</b>|<b>-</b>|<b>+</b>]<i>timespec</i>, where <i>timespec</i> is a time specification (see below). The optional first character indicates whether the <i>timespec</i> is to be interpreted relative to the start (<b>=</b>) or end (<b>-</b>) of the audio or relative to the previous <i>position</i> (<b>+</b>) if the effect accepts multiple positional arguments. The audio length must be known for end-relative locations to work, though some effects do accept <b>-0</b> for the end of the audio even if the length is unknown. Which of <b>=</b>, <b>-</b> and <b>+</b> is the default depends on the effect and is shown in its syntax as, e.g., <i>position</i>(+). <p>Examples: `=2:00' is two minutes into the audio stream, `-100s' is one hundred samples before the end of the audio, `+0:12+10s' is twelve seconds and ten samples after the previous position and `-0.5+1s' is one sample less than half a second before the end of the audio.</p> </dd> 
<dt><i>width</i>[<b>h</b>|<b>k</b>|<b>o</b>|<b>q</b>]</dt> 
<dd>Used to specify the bandwidth of a filter. A number of different methods to specify the width are available (though not all for every effect). One of the characters shown may be appended to select the desired method as follows:  <table> <tr> <td style="text-align: center;"><i> </i></td> <td style="text-align: center;"><i>Method</i></td> <td><i>Notes</i></td> </tr> <tr> <td style="text-align: center;"><b>h</b></td> <td style="text-align: center;">Hz</td> <td> </td> </tr> <tr> <td style="text-align: center;"><b>k</b></td> <td style="text-align: center;">kHz</td> <td> </td> </tr> <tr> <td style="text-align: center;"><b>b</b></td> <td style="text-align: center;">Hz</td> <td>Old non-frequency-warped response</td> </tr> <tr> <td style="text-align: center;"><b>o</b></td> <td style="text-align: center;">octaves</td> <td> </td> </tr> <tr> <td style="text-align: center;"><b>q</b></td> <td style="text-align: center;">Q-factor</td> <td>See [2]</td> </tr> <tr> <td style="text-align: center;"><b>s</b></td> <td style="text-align: center;">slope</td> <td> </td> </tr> </table> <p>For each effect that uses this parameter, the default method (if no character is appended) is the one that is listed first in the first line of the effect's description.</p> </dd>
</dl> <h3>Time Specifications</h3>
<p>A <i>timespec</i> can be given in one the following two forms:</p>
<dl> 
<dt>[[<i>hours</i><b>:</b>]<i>minutes</i><b>:</b>]<i>seconds</i>[<b>.</b><i>frac</i>][<b>t</b>]</dt> 
<dd>For example, a time specification of `1:30.5' corresponds to one minute, thirty and ½ seconds. The component values do not have to be normalized; e.g. `1:23:45', `83:45', `79:0285', `1:0:1425', `1::1425' and `5025' are all equivalent.</dd> 
<dt><i>samples</i><b>s</b></dt> 
<dd>Specifies the number of samples directly, as in `8000s'. For large sample counts, <i>e notation</i> is supported: `1.7e6s' is the same as `1700000s'.</dd>
</dl>
<p>Time specifications can also be chained with <b>+</b> or <b>-</b> into a new time specification where the right part is added to or subtracted from the total so far. For example, `3:00-200s' means two hundred samples less than three minutes.</p>
<p>If a <i>time specification</i> is a plain whole number with no <b>t</b> or <b>s</b> suffix, whether it is taken as a number of seconds or a number of samples depends on the effect in question. At present, it always means seconds except for the <i>duration</i> parameters of the <b>silence</b> effect.</p> <h3>Supported Effects</h3>
<p>To see whether SoX has support for an optional effect, enter <b>sox_ng -h</b> and look for its name in the <b>EFFECTS</b> list; a categorized list of the effects can be found in the accompanying README file.</p>
<dl> 
<dt><b>allpass</b> [<b>-1</b>|<b>-2</b>] <i>frequency </i>[<i>width</i>[<b>h</b>|<b>k</b>|<b>o</b>|<b>q</b>]]</dt> 
<dd>Apply a two-pole all-pass filter with central frequency <i>frequency</i> and filter width <i>width</i>. An all-pass filter changes the audio's frequency to phase relationship without changing its frequency to amplitude relationship. The filter is described in detail in [1]. <p><b>-1</b> or <b>-2</b> use an experimental 1-pole or 2-pole filter, in which case <i>width</i> does not apply.</p> <p>This effect supports the <b>--plot</b> global option.</p> </dd> 
<dt><b>band</b> [<b>-n</b>] <i>frequency</i> [<i>width</i>[<b>h</b>|<b>k</b>|<b>o</b>|<b>q</b>]]</dt> 
<dd>Apply a band-pass filter. The frequency response drops logarithmically around the center <i>frequency</i>. The <i>width</i> parameter gives the slope of the drop: the frequencies at <i>frequency</i> + <i>width</i> and <i>frequency</i> - <i>width</i> will have half their original amplitudes. Its default value is half of the center frequency. <p><b>band</b> defaults to a mode oriented to pitched audio, i.e. voice, singing or instrumental music. The <b>-n</b> (for noise) option uses the alternate mode for unpitched audio (e.g. percussion), though <b>-n</b> introduces a power gain of about 11dB in the filter, so beware of output clipping. <b>band</b> introduces noise in the shape of the filter, peaking at the center frequency and settling around it.</p> <p>This effect supports the <b>--plot</b> global option.</p> <p>See <b>sinc</b> for a band-pass filter with steeper shoulders.</p> </dd> 
<dt><b>bandpass</b>|<b>bandreject</b> [<b>-c</b>] <i>frequency width</i>[<b>h</b>|<b>k</b>|<b>o</b>|<b>q</b>|<b>b</b>]</dt> 
<dd>Apply a two-pole Butterworth band-pass or band-reject filter with central frequency <i>frequency</i>, and (3dB-point) bandwidth <i>width</i>. The <b>-c</b> option applies only to <b>bandpass</b> and selects a constant skirt gain (peak gain = Q) instead of the default, a constant 0dB peak gain. The filters roll off at 6dB per octave (20dB per decade) and are described in detail in [1]. <p>These effects support the <b>--plot</b> global option.</p> <p>See <b>sinc</b> for a band-pass filter with steeper shoulders.</p> </dd> 
<dt><b>bass</b>|<b>treble </b><i>gain</i> [<i>frequency</i> [<i>width</i>[<b>s</b>|<b>h</b>|<b>k</b>|<b>o</b>|<b>q</b>]]]</dt> 
<dd>Boost or cut the bass (lower) or treble (upper) frequencies of the audio using a two-pole shelving filter with a response similar to that of a standard hifi's tone controls. This is also known as shelving equalization. <p><i>gain</i> gives the gain at 0Hz for <b>bass</b> or, for <b>treble</b>, whichever is the lower of ∼22kHz and the Nyquist frequency. Its useful range is about -20 (for a large cut) to +20 (for a large boost). Beware of <b>Clipping</b> when using a positive <i>gain</i>.</p> <p>The filter can be fine-tuned using the following optional parameters:</p> <p><i>frequency</i> sets the filter's central frequency and so can be used to extend or reduce the frequency range to be boosted or cut. The default values are 100Hz for <b>bass</b> and 3kHz for <b>treble</b>.</p> <p><i>width</i> determines how steep the filter's shelf transition is. In addition to the common width specification methods, `slope' (the default) may be used. Its useful range is about 0.3 for a gentle slope to 1 (the maximum) for a steep slope; and its default value is 0.5.</p> <p>The filters are described in detail in [1].</p> <p>These effects support the <b>--plot</b> global option.</p> <p>See <b>equalizer</b> for a peaking equalization effect.</p> </dd> 
<dt><b>bend</b> [<b>-f </b><i>frame-rate</i>(25)] [<b>-o </b><i>oversampling</i>(16)]</dt> 
<dd>{<i>start-position(+)</i><b>,</b><i>cents</i><b>,</b><i>end-position(+)</i>} <p>Changes the pitch by specified amounts at specified times without changing the duration. Each given triple: <i>start-position</i><b>,</b><i>cents</i><b>,</b><i>end-position</i> specifies one bend. <i>cents</i> is the number of cents (100 cents = 1 semitone) by which to bend the pitch. The other values specify the points in time at which to start and end bending the pitch. During each bend, the frequency changes logarithmically, i.e. by the same number of cents per second.</p> <p>The pitch bending algorithm uses the Discrete Fourier Transform (DFT) at a particular frame rate and oversampling rate. The <b>-f</b> (from 10 to 80) and <b>-o</b> (from 4 to 32) parameters may be used to adjust these parameters and thus control the smoothness of the changes in pitch.</p> <p>For example, an initial tone is generated, then bent three times, yielding four different notes in total:</p>  <pre>   play_ng -n synth 2.5 sin 667 gain 1 \
	bend .35,180,.25  .15,740,.53  0,-520,.3

    </pre> Here, the first <b>bend</b> runs from 0.35 to 0.6 seconds and the second one from 0.75 to 1.28 seconds. Note that the clipping that is produced in this example is deliberate; to remove it, use <b>gain -5</b> in place of <b>gain 1</b>. <p>See <b>pitch</b>.</p> </dd> 
<dt><b>biquad </b><i>b0 b1 b2 a0 a1 a2</i></dt> 
<dd>Apply a biquad Infinite Impulse Response filter with the given coefficients, where <i>b*</i> and <i>a*</i> are the numerator and denominator coefficients respectively. <p>See http://en.wikipedia.org/wiki/Digital_biquad_filter (where a0 = 1).</p> <p>This effect supports the <b>--plot</b> global option.</p> </dd> 
<dt><b>channels </b><i>channels</i></dt> 
<dd>Invoke a simple algorithm to change the number of channels in the audio signal to the given number: mixing if decreasing the number of channels or duplicating if increasing the number of channels. <p>The <b>channels</b> effect is invoked automatically if SoX's <b>-c</b> option specifies a number of channels that is different to that of the input file(s). Alternatively, if this effect is given explicitly, SoX's <b>-c</b> option need not be given. For example, the following two commands are equivalent:</p>  <pre>   sox_ng input.wav -c 1 output.wav bass -b 24
   sox_ng input.wav      output.wav bass -b 24 channels 1

    </pre> though the second form is more flexible as it allows the effects to be ordered arbitrarily. <p>For example, when making a stereo file quadraphonic, the left and right channels are copied into the third and fourth and when mixing a four-channel file down to stereo, the left channel is the mix of the first and third and the right of the second and fourth.</p> <p>See <b>remix</b> for an effect that allows channels to be mixed and selected arbitrarily.</p> </dd> 
<dt><b>chorus [</b><b>-n</b>|<b>-l</b>|<b>-q</b>] [<b>-s</b>|<b>-t</b>] [<i>gain-in [gain-out</i> {<i>delay [decay [speed [depth [</i><b>-s</b>|<b>-t</b>]]]]}]]</dt> 
<dd>Add a chorus effect to the audio. This can make a single voice sound like a chorus but can also be applied to instrumentation. <p>Chorus resembles an <b>echo</b> effect with a short delay but, while <b>echo</b>'s delay is constant, <b>chorus</b>' delay varies by a sinusoidal or triangular modulation.</p> <p>See [3] for further discussion of the chorus effect.</p> <p>The <b>-l</b> flag makes <b>chorus</b> do linear interpolation between samples when the offset into the delay line is not a whole number, which is about 15% slower but makes it considerably less noisy and <b>-q</b> asks for quadratic interpolation which is about 40% slower but makes it even less noisy. <b>-n</b> explicitly asks for no interpolation, the default, fast and fuzzy.</p> <p><b>-s</b> or <b>-t</b> before the stages change the default wave type for all of them.</p> <p>All parameters are all optional and, if missing, assume the following values:</p>  <table> <tr> <td><b>Parameter</b></td> <td><b>Range</b></td> <td><b>Default</b></td> <td><b>Description</b></td> </tr> <tr> <td>gain-in</td> <td style="text-align: center;">-1-1</td> <td style="text-align: center;">0.5</td> <td>Proportion of input delivered clean to the adder</td> </tr> <tr> <td>gain-out</td> <td style="text-align: center;">-1-1</td> <td style="text-align: center;">1</td> <td>Final volume adjustment</td> </tr> <tr> <td>delay</td> <td style="text-align: center;">0-1000</td> <td style="text-align: center;">40-60</td> <td>Fixed delay in milliseconds</td> </tr> <tr> <td>decay</td> <td style="text-align: center;">-1-1</td> <td style="text-align: center;">0.5</td> <td>Volume of delayed output</td> </tr> <tr> <td>speed</td> <td style="text-align: center;">0-192k</td> <td style="text-align: center;">0.25</td> <td>Modulation frequency</td> </tr> <tr> <td>depth</td> <td style="text-align: center;">0-1000</td> <td style="text-align: center;">2</td> <td>Extra delay in milliseconds</td> </tr> <tr> <td>wave</td> <td style="text-align: center;">-s|-t</td> <td style="text-align: center;">-s</td> <td>Sinusoidal/triangular modulation</td> </tr> </table> <p>Each delay ranges from the fixed <i>delay</i> to <i>delay</i> + <i>depth</i>.</p> <p><i>Gain-out</i> is then applied to the sum of the input scaled by <i>gain-in</i> and the outputs from the delays scaled by their <i>decay</i>s.</p> <p>For internal reasons regarding the speed of <b>chorus</b>, there is a limit of 256 chorus stages.</p> <p>A typical delay is around 40ms to 60ms; the modulation speed is best near 0.25Hz and the modulation depth around 2ms. For example, a single delay:</p>  <pre>   play_ng guitar1.wav chorus 0.7 0.9 55 0.4 0.25 2 -t

    </pre> Two delays of the original samples:  <pre>   play_ng guitar1.wav chorus 0.6 0.9 50 0.4 0.25 2 -t \
	 60 0.32 0.4 1.3 -s

    </pre> A fuller-sounding chorus (with three additional delays):  <pre>   play_ng guitar1.wav chorus 0.5 0.9 50 0.4 0.25 2 -t \
	 60 0.32 0.4 2.3 -t 40 0.3 0.3 1.3 -s

    </pre> <b>flanger</b> can do everything that <b>chorus</b> does except multiple stages but works in floating point internally instead of integers so is slower without a floating point processor:  <pre>   chorus -l gain-in gain-out delay decay speed depth -wave

    </pre> is equivalent to  <pre>   flanger delay depth 0 100×decay÷gain-in speed wave 0 \
      vol gain-out÷(gain-in+decay)

    </pre> For a flow diagram of how <b>chorus</b> works, say <b>sox_ng --help-effect chorus</b>.</dd> 
<dt><b>compand </b><i>attack1</i><b>,</b><i>decay1</i>{<b>,</b><i>attack</i><b>,</b><i>decay</i>}</dt> 
<dd>[<i>soft-knee-dB</i><b>:</b>]<i>in-dB1</i>[<b>,</b><i>out-dB1</i>]{<b>,</b><i>in-dB</i><b>,</b><i>out-dB</i>} <br/> [<i>gain</i> [<i>initial-volume-dB</i> [<i>delay</i>]]] <p>Compand (compress or expand) the dynamic range of the audio.</p> <p>The <i>attack</i> and <i>decay</i> parameters (in seconds) determine the time over which the instantaneous level of the input signal is averaged to determine its volume; attacks refer to increases in volume and decays refer to decreases. For most situations, the attack time (its response to the music getting louder) should be shorter than the decay time because the human ear is more sensitive to sudden loud music than sudden soft music. When more than one pair of attack/decay parameters is specified, each input channel is companded separately and the number of pairs must agree with the number of input channels. Typical values are 0.3,0.8 seconds.</p> <p>The second parameter is a list of points on the compander's transfer function specified in dB relative to the maximum possible signal amplitude. The input values must be in a strictly increasing order but the transfer function does not have to be monotonically rising. If omitted, the value of <i>out-dB1</i> defaults to the same value as <i>in-dB1</i>; levels below <i>in-dB1</i> are not companded but may have gain applied to them. The point `0,0' is assumed but may be overridden by `0,<i>out-dBn</i>'. If the list is preceded by a <i>soft-knee-dB</i> value, then the points at where adjacent line segments on the transfer function meet are rounded by the amount given. Typical values for the transfer function are `6:-70,-60,-20'.</p> <p>The third (optional) parameter is an additional gain in dB to be applied at all points on the transfer function and allows easy adjustment of the overall gain.</p> <p>The fourth (optional) parameter is an initial level to be assumed for each channel when companding starts. This lets you supply a nominal level initially so that, for example, a very large gain is not applied to initial signal levels before the companding action has begun to operate: it is quite probable that in such an event, the output would be severely clipped while the compander gain adjusts itself. A typical value (for audio which is initially quiet) is <b>-90</b> dB.</p> <p>The fifth (optional) parameter is a delay in seconds. The input signal is analyzed immediately to control the compander, but it is delayed before being fed to the volume adjuster. Specifying a delay approximately equal to the attack/decay times allows the compander to operate in a predictive rather than a reactive mode. A typical value is 0.2 seconds.</p>  <table> <tr> <td style="text-align: center;">*</td> <td style="text-align: center;">*</td> <td style="text-align: center;">*</td> </tr> </table> <p>The following example might be used to make a piece of music with both quiet and loud passages suitable for listening to in a noisy environment such as a moving vehicle:</p>  <pre>   sox_ng asz.wav asz-car.wav compand 0.3,1 6:-70,-60,-20 -5 -90 0.2

    </pre> The transfer function (`6:-70,...') says that very soft sounds (below -70dB) remain unchanged. This stops the compander from boosting the volume on `silent' passages such as between movements. However, sounds in the range -60dB to 0dB (maximum volume) are boosted so that the 60dB dynamic range of the original music is compressed 3-to-1 into a 20dB range, which is wide enough to enjoy the music but narrow enough to get around the road noise. The `6:' selects 6dB soft-knee companding. The -5 dB output gain is needed to avoid clipping (the number is inexact and was derived by experimentation). The -90 dB for the initial volume will work fine for a clip that starts with near silence and the delay of 0.2 seconds makes the compander react more quickly to sudden volume changes. <p>In the next example, <b>compand</b> is used as a noise-gate for when the noise is at a lower level than the signal:</p>  <pre>   play_ng in.au compand .1,.2 -inf,-50.1,-inf,-50,-50 0 -90 .1

    </pre> Here is another noise-gate, this time for when the noise is at a higher level than the signal (making it, in some ways, similar to a squelch effect):  <pre>   play_ng in.au compand .1,.1 -45.1,-45,-inf,0,-inf 45 -90 .1

    </pre> This effect supports the <b>--plot</b> global option (for the transfer function). <p>For a flow diagram of how <b>compand</b> works, say <b>sox_ng --help-effect compand</b>.</p> <p>See <b>mcompand</b> for a multiple-band companding effect.</p> </dd> 
<dt><b>contrast </b>[<i>enhancement-amount</i>(75)]</dt> 
<dd>Comparable with compression, this effect modifies an audio signal to make it sound louder. <i>enhancement-amount</i> controls the amount of the enhancement and is a number in the range 0-100. Note that <i>enhancement-amount</i> = 0 still gives a significant contrast enhancement. <p>See the <b>compand</b> and <b>mcompand</b> effects.</p> </dd> 
<dt><b>dcshift </b><i>shift</i> [<i>limiter-gain</i>]</dt> 
<dd>Apply a DC shift to the audio. This can be useful to remove a known DC offset (caused perhaps by a hardware problem in the recording chain) from the audio. The effect of a DC offset is reduced headroom and hence volume. The <b>stat</b> or <b>stats</b> effect can be used to determine if a signal has a DC offset. <p>The given <i>dcshift</i> value is a floating point number in the range of ±2 that indicates the amount to shift the audio (which is in the range of ±1).</p> <p>An optional <i>limiter-gain</i> can be specified as well. It should have a value much less than 1 (e.g. 0.05 or 0.02) and is used only on peaks to prevent clipping.</p> <p>An alternative approach to removing a DC offset (albeit with a short delay) is to use the <b>highpass</b> filter effect at a frequency of say 10Hz, as illustrated in the following example:</p>  <pre>   sox_ng -n dc.wav synth 5 sin %0 50
   sox_ng dc.wav fixed.wav highpass 10

    </pre> </dd> 
<dt><b>deemph</b></dt> 
<dd>Apply Compact Disc (IEC 60908) de-emphasis with a treble attenuation shelving filter. <p>Pre-emphasis was applied in the mastering of some CDs issued in the early 1980s. These included many classical music albums, as well as now sought-after issues of albums by The Beatles, Pink Floyd and others. Pre-emphasis should be removed at playback time by a de-emphasis filter in the playback device. However, not all modern CD players have this filter and very few PC CD drives have it; playing pre-emphasized audio without the correct de-emphasis filter results in audio that sounds harsh and is far from what its creators intended.</p> <p>With the <b>deemph</b> effect, it is possible to apply the necessary de-emphasis to audio that has been extracted from a pre-emphasized CD and then either burn the de-emphasized audio to a new CD (which will then play correctly on any CD player) or simply play the correctly de-emphasized audio files on the PC. For example:</p>  <pre>   sox_ng track1.wav track1-deemph.wav deemph

    </pre> and then burn track1-deemph.wav to CD, or  <pre>   play_ng track1-deemph.wav

    </pre> or simply  <pre>   play_ng track1.wav deemph

    </pre> The de-emphasis filter is implemented as a biquad and requires the input audio sample rate to be either 44.1kHz or 48kHz. Its maximum deviation from the ideal response is only 0.06dB (up to 20kHz). <p>This effect supports the <b>--plot</b> global option.</p> </dd> 
<dt><b>delay</b> {<i>position(=)</i>}</dt> 
<dd>Delay zero or more audio channels such that they start at the given <i>position</i>. <p>For example, <b>delay 1.5 +1 3000s</b> delays the first channel by 1.5 seconds, the second channel by 2.5 seconds (one second more than the previous channel), the third channel by 3000 samples and leaves other channels undelayed. The following (one long) command plays a chime sound:</p>  <pre>   play_ng -n synth -j 3 sin %3 sin %-2 sin %-5 sin %-9 \
	sin %-14 sin %-21 fade h .01 2 1.5 delay \
	1.3 1 .76 .54 .27 remix - fade h 0 2.7 2.5 norm -1

    </pre> and this an arpeggiated guitar chord:  <pre>   play_ng -n synth pl G2 pl B2 pl D3 pl G3 pl D4 pl G4 \
	delay 0 .05 .1 .15 .2 .25 remix - fade 0 4 .1 norm -1

    </pre> With no parameters it does nothing. To delay all channels by the same amount, use the <b>pad</b> effect.</dd> 
<dt><b>dither</b> [<b>-S</b>|<b>-s</b>|<b>-f </b><i>filter</i>] [<b>-a</b>] [<b>-p </b><i>precision</i>]</dt> 
<dd>Apply dithering to the audio. Dithering deliberately adds a small amount of noise to the signal in order to mask audible quantization effects that can occur if the output sample size is less than 24 bits. With no options, this effect adds TPDF white noise. <p>The <b>-S</b> option selects a slightly `sloped' TPDF, biased towards higher frequencies. It can be used at any sampling rate but, below ≈22kHz, plain TPDF is probably better and, above ≈ 37kHz, noise-shaping (if available) is probably better.</p> <p>The <b>-s</b> option enables noise-shaping with the <b>shibata</b> filter (the same as <b>-f shibata</b>) and with the <b>-f</b> option it is possible to select a particular noise-shaping filter from the following list: <b>lipshitz</b>, <b>f-weighted</b>, <b>modified-e-weighted</b>, <b>improved-e-weighted</b>, <b>gesemann</b>, <b>shibata</b>, <b>low-shibata</b>, <b>high-shibata</b>, <b>shibata-</b>(<b>A</b>|<b>B</b>)(<b>0</b>|<b>1</b>|<b>2</b>|<b>3</b>|<b>4</b>|<b>5</b>|<b>6</b>) and <b>shibata-A-saturated</b>. The latter <b>shibata-</b> ones use the new shaper coefficients from Naoki Shibata's <b>SSRC</b> package, described at https://shibatch.org/ssrc</p> <p>The filter types are distinguished by the following properties: audibility of noise, level of (inaudible, but in some circumstances problematic) shaped high frequency noise and processing speed and they are available for the following sample rates:</p>  <table> <tr> <td><i>Filter</i></td> <td><i>Sample rates</i></td> </tr> <tr> <td>lipshitz</td> <td>44100</td> </tr> <tr> <td>e- and f-weighted</td> <td>48000</td> </tr> <tr> <td>gesemann</td> <td>44100, 48000</td> </tr> <tr> <td>shibata</td> <td>8000, 11025, 16000, 22050</td> </tr> <tr> <td> </td> <td>32000, 37800, 44100, 48000</td> </tr> <tr> <td>low-shibata</td> <td>44100, 48000</td> </tr> <tr> <td>high-shibata</td> <td>44100</td> </tr> <tr> <td>shibaba-A0 and A1</td> <td>8000, 11025, 22050, 44100,</td> </tr> <tr> <td> </td> <td>48000, 88200, 96000, 192000</td> </tr> <tr> <td>shibata-A2</td> <td>44100, 48000, 88200, 96000, 192000</td> </tr> <tr> <td>shibata-A3 to A6</td> <td>44100, 48000</td> </tr> <tr> <td>shibata-B0 to B6</td> <td>44100, 48000</td> </tr> <tr> <td>shibata-A-saturated</td> <td>8000, 11025, 22050</td> </tr> </table> <p>The <b>-a</b> option enables a mode where dithering (and noise-shaping if applicable) are automatically enabled only when needed. The most likely use for this is when applying fade in or out to an already dithered file, so that the redithering applies only to the faded portions. However, auto dithering is not foolproof, so the fades should be checked carefully for any noise modulation; if this occurs, then either redither the whole file or use <b>trim</b> and <b>fade</b> and concatenate the results.</p> <p>The <b>-p</b> option overrides the target precision in bits and can be from 1 to 24.</p> <p>If the SoX global option <b>-R</b> option is not given, the pseudo-random number generator used to generate the white noise is reseeded, i.e. the generated noise will be different on every invocation.</p> <p>If the target precision is 1-bit, the <b>sdm</b> effect is applied automatically with default settings. Invoke it manually to control its options.</p> <p>See the above section on <b>Dithering</b>.</p> </dd> 
<dt><b>dolbyb</b> [<b>-e</b>|<b>-d</b>] [<b>-u </b><i>upsamp</i>] [<b>-h</b>] [<b>-t </b><i>gain</i>(1.0)] [<b>-a prec</b>(-5.0)] [<b>-f </b>{<b>1</b>|<b>2</b>|<b>3</b>|<b>4</b>}]</dt> 
<dd><b>dolbyb</b> is a Dolby B decoder/encoder based on dolbybcsoftwaredecode which simulates the operation of a Dolby B en/decoder's electronic circuit. <p>By default, <b>dolbyb</b> applies Dolby B decoding to its input signal; with <b>-e</b> it does Dolby B encoding. <b>-d</b> is also accepted but only for symmetry, as it is the default mode of operation.</p> <p><b>-u</b> sets the upsampling ratio to use in the sliding filter. Digital filtering only works well if the sample rate is well above the cutoff frequency of the filter. For Dolby B's sliding filter, that frequency can be as high as 34kHz and this does not work well if the sample rate is only 44.1Khz. To get around this, it upsamples the audio to a higher rate when it passes through this filter. By default, <b>-u0</b>, the upsampling rate is set automatically so that the upper sample rate is at least 200Khz; upsampling can be switched off with <b>-u1</b>.</p> <p>If <b>-h</b> is given, upsampling is used throughout the effect from when the audio enters to when it leaves, not just in the sliding filter. As <b>dolbyb</b>'s up/downsampling algorithm is simple (repeating and averaging samples) you may obtain higher quality results by upsampling with <b>rate</b> before <b>dolbyb -u1</b> and downsampling it afterwards.</p> <p><b>-t</b> (&quot;threshold&quot;) adjusts the gain when the audio is fed to the Dolby gain control circuits. When a tape deck is encoding or decoding a magnetic tape, it knows the signal level at the tape heads but with audio files the maximum signal level may not accurately represent the tape's maximum flux density (200nWb/m for cassette tapes), giving erroneous results. The <b>-t</b> option adjusts the volume level at which the sliding filter reacts to overcome this. Its default value is 1.0, which assumes that the maximum amplitude of the signal represents the maximum recording level on tape; higher values assume that it was recorded too quietly and values below 1.0 are for when it was recorded too loud.</p> <p>To begin with, when you have little idea of what level to use, try a wide range of levels like 5, 10, 15 and 20. If the result sounds muffled, the threshold is too low and if it seems to have too much treble, the threshold is too high. Once you know the approximate level, you can try more closely-spaced levels and listen carefully to find the best level possible. Logic would suggest listening to where tracks fade out, to see if the treble increases, but this method doesn't seem to work well and the best way seems to be to see how low the level can be set before the results sound dull and muffled, then choose a level a bit higher than this; you can just about hear the difference between results that differ in threshold setting by about 2.</p> <p>In decode mode, the program has to use trial and error to get the right output sample values. <b>-a</b> sets how accurate it needs to be before it is considered OK. A figure of 0.0 dB would mean an accuracy of about 1 sample value. The default is -5.0 dB, which is accurate to less than one sample value.</p> <p><b>-f</b> selects one of four types of filter to use. The program originally simulated an analog circuit for a Dolby B noise reducer. However, too much filtering in the side path was altering the phase of the side path audio, which caused problems when the side path was recombined with the main signal. Basically signals don't add together very well if there is too much difference in the phase. To fix this, there are now 4 filter modes with hopefully less of a phase change:</p> </dd>
</dl> <dl> 
<dt><b>-f1</b></dt> 
<dd>is the original method.</dd> 
<dt><b>-f2</b></dt> 
<dd>is a newer method that seems to work better than 1.</dd> 
<dt><b>-f3</b></dt> 
<dd>is another rearrangement which in practice doesn't seem to be any better than 1.</dd> 
<dt><b>-f4</b></dt> 
<dd>seems to work best, hence it is the default mode.</dd>
</dl>
<p>For further detail on these parameters and advice on digitizing and processing Dolby B-encoded tapes, consult the wiki pages at https://codeberg.org/sox_ng/libdolbyb</p> <dl> 
<dt><b>dop</b></dt> 
<dd>DSD over PCM. 1-bit DSD data is packed into 24-bit samples for transport over non-DSD-aware links.</dd> 
<dt><b>downsample</b> [<i>factor</i>(2)]</dt> 
<dd>Downsample the signal by an integer factor: Only the first of each <i>factor</i> samples is retained, the others are discarded. <p>No decimation filter is applied. If the input is not a properly band-limited baseband signal, aliasing will occur. This may be desirable, e.g., for frequency translation.</p> <p>The new lower sample rate propagates forward in the effects chain but, unless you specify the new sample rate with <b>-r</b> before the output filename or with a final (no-op) <b>rate</b> effect, it will be resampled back up to the original sample rate.</p> <p>For a general resampling effect with antialiasing, see <b>rate</b>. See <b>upsample</b>.</p> </dd> 
<dt><b>earwax</b></dt> 
<dd>This effect takes a 44.1kHz stereo signal and adds audio cues that, when listened to on headphones, move the sound stage from inside your head to outside and in front of you, as if listening to loudspeakers. <p>To see how <b>earwax</b> works, say <b>sox_ng --help-effect earwax</b>.</p> </dd> 
<dt><b>echo </b><i>gain-in gain-out</i> &lt;<i>delay decay</i>&gt;</dt> 
<dd>Add echoes to the audio. In nature, echoes are reflected sound and digital echo effects emulate this and are often used to help fill out the sound of a single instrument or vocal. <p><i>Gain-in</i> controls how much of the input signal is delivered clean to the output, <i>delay</i> is the time difference in milliseconds between the original signal and its reflection, <i>decay</i> is the loudness of the reflected signal and <i>gain-out</i> is a final volume adjustment of the result.</p> <p>There is no limit to the number of delay/decay pairs you can use and gains and decays can be negative or greater than 1 if you wish.</p> <p><b>echo</b> extends the length of the signal by the maximum delay time.</p> <p>For example, this makes it sound as if there are twice as many instruments as are actually playing:</p>  <pre>   play_ng lead.aiff echo 0.8 0.88 60 0.4

    </pre> If the delay is very short, it sound like a metallic robot: music:  <pre>   play_ng lead.aiff echo 0.8 0.88 6 0.4

    </pre> A longer delay sounds like an open air concert in the mountains:  <pre>   play_ng lead.aiff echo 0.8 0.9 1000 0.3

    </pre> One mountain more, and:  <pre>   play_ng lead.aiff echo 0.8 0.9 1000 0.3 1800 0.25

    </pre> For a flow diagram of how <b>echo</b> works, say <b>sox_ng --help-effect echo</b>.</dd> 
<dt><b>echos </b><i>gain-in gain-out</i> &lt;<i>delay decay</i>&gt;</dt> 
<dd> <p>Echos stands for `Echo in Sequel' and adds a sequence of echoes to the audio. That is, the first echo takes the input, the second the input and the first echo, the third the input and the output of the second echo and so on. A single <b>echos</b> has the same effect as a single <b>echo</b>. Each <i>delay decay</i> pair gives the delay in milliseconds (with a minimum of one sample) and the decay of that echo. <i>Gain-out</i> is a final volume multiplier applied to the sum of the input × <i>gain-in</i> and the delays' outputs × their respective decays.</p> <p><b>echos</b> extends the length of the signal by the maximum delay time.</p> <p>For example:</p> <p>The sample is bounced twice in symmetric echos:</p>  <pre>   play_ng lead.aiff echos 0.8 0.7 700 0.25 700 0.3

    </pre> The sample is bounced twice in asymmetric echos:  <pre>   play_ng lead.aiff echos 0.8 0.7 700 0.25 900 0.3

    </pre> The sample sounds as if it were played in a garage:  <pre>   play_ng lead.aiff echos 0.8 0.7 40 0.25 63 0.3

    </pre> For a flow diagram of how <b>echos</b> works, say <b>sox_ng --help-effect echos</b>.</dd> 
<dt><b>equalizer </b><i>frequency width</i>[<b>q</b>|<b>o</b>|<b>h</b>|<b>k</b>] <i>gain</i></dt> 
<dd>Apply a two-pole peaking equalization filter. With this filter, the signal level at and around a selected frequency can be increased or decreased while, unlike band-pass and band-reject filters, the level at all other frequencies is unchanged. <p><i>frequency</i> gives the filter's central frequency in Hz, <i>width</i> gives its bandwidth and <i>gain</i> the required gain or attenuation in dB. Beware of <b>Clipping</b> when using a positive <i>gain</i>.</p> <p>In order to produce complex equalization curves, this effect can be given several times, each with a different central frequency.</p> <p>The filter is described in detail in [1].</p> <p>This effect supports the <b>--plot</b> global option.</p> </dd> 
<dt><b>fade</b> [<i>type</i>] <i>fade-in-length</i> [<i>stop-position(=)</i> [<i>fade-out-length</i>]]</dt> 
<dd>Apply a fade effect to the beginning, end, or both of the audio. <p>An optional <i>type</i> can be specified to select the shape of the fade curve: <b>q</b> for quarter of a sine wave, <b>h</b> for half a sine wave, <b>t</b> for linear (`triangular') slope, <b>l</b> for logarithmic, and <b>p</b> for inverted parabola. The default is logarithmic.</p> <p>A fade-in starts from the first sample and ramps the signal level from 0 to full volume over the time given as <i>fade-in-length</i>. Specify 0 if no fade-in is wanted.</p> <p>For a fade-out, the audio is truncated at <i>stop-position</i> and the signal level is ramped from full volume down to 0 over an interval of <i>fade-out-length</i> before the <i>stop-position</i>. If <i>fade-out-length</i> is not specified, it defaults to the same value as <i>fade-in-length</i>. No fade-out is performed if <i>stop-position</i> is not specified. If the audio length can be determined from the input file header and any previous effects, then `-0' (or, for historical reasons, `0') may be specified for <i>stop-position</i> to indicate the usual case of a fade out that ends at the end of the input audio stream.</p> <p>See the <b>splice</b> effect.</p> </dd> 
<dt><b>fir</b> [<i>coefs-file</i>|<i>coef</i> &lt;<i>coef</i>&gt;]</dt> 
<dd>Use SoX's FFT convolution engine with given Finite Impulse Response filter coefficients. If a single argument is given, it is the name of a file containing the filter coefficients (white space separated; may contain `#' comments). If the filename is `-' or if no argument is given, the coefficients are read from the `standard input' (stdin); otherwise, coefficients may be given on the command line. Examples:  <pre>   sox_ng in.au out.au fir .0195 -.082 .234 .891 -.145 .043
   sox_ng in.au out.au fir coefs.txt

    </pre> with coefs.txt containing  <pre>   # HP filter: freq=10000
     1.2311233052619888e-01
    -4.4777096106211783e-01
     5.1031563346705155e-01
    -6.6502926320995331e-02

    </pre> This effect supports the <b>--plot</b> global option.</dd> 
<dt><b>firfit</b> [<i>knots-file</i>|&lt;<i>freq gain</i>&gt;]</dt> 
<dd>Use SoX's FFT convolution engine to make a filter whose frequency response approximates a spline passing through a series of frequency/gain pairs. If a single argument is given, it is the name of a file containing the knots (white space separated; may contain `#' comments). If the given filename is `-' or if no argument is given, the knots are read from the `standard input' (stdin); otherwise, knots may be given on the command line. <p><i>Gains</i> are in dB and the knot frequencies must be in increasing order.</p> <p>Examples:</p>  <pre>   sox_ng in.au out.au firfit 20 0 10000 -3

    </pre> gives a gentle low-pass filter and  <pre>   sox_ng in.au out.au firfit knots.txt

    </pre> with knots.txt containing  <pre>   # Approximate telephone response
   300  -100
   400   -10
   480     0
   2800    0
   3000  -10
   3400 -100

    </pre> approximates the response of a carbon microphone telephone. <p>This effect supports the <b>--plot</b> global option.</p> </dd> 
<dt><b>flanger</b> [-n|-l|-q] [-s|-t] [<i>delay</i>(0) [<i>depth</i>(2) [<i>regen</i>(0) [<i>width</i>(71) [<i>speed</i>(0.5) [<i>shape</i>(sine)] [<i>phase</i>(25) [<i>interp</i>(linear)]]]]]]]</dt> 
<dd>Apply a flanging effect to the audio. See [3] for a detailed description of flanging. <p>The parameters give the base delay and the added swept delay in milliseconds, the percentage of regeneration (the delayed signal feedback), <i>width</i> the percentage of delayed signal that is mixed with the original, <i>speed</i> the number of sweeps per second, the shape of the swept wave (<b>sine</b> or <b>triangle</b>), the percentage of phase shift of the swept wave in multichannel flanges (0 = 100 = the same phase on each channel) and the type of digital delay line interpolation (<b>none</b>, <b>linear</b> or <b>quadratic</b>).</p> <p><b>sine</b>, <b>triangle</b>, <b>none</b>, <b>linear</b> and <b>quadratic</b> can be abbreviated.</p> <p>The input and the delay's output are mixed and balanced so they don't clip, so a <i>width</i> of 100 gives 50:50 mixing; to obtain only the delayed output and none of the input, specify <i>width</i> as <b>inf</b>.</p> <p>Despite containing a delay, <b>flanger</b> does not extend the length of the signal so, if you also want the last dregs of the delayed output and feedback, <b>pad</b> the signal beforehand.</p> <p><b>sine</b>, <b>triangle</b>, <b>none</b>, <b>linear</b> and <b>quadratic</b> can be abbreviated and <b>-s</b>, <b>-t</b>, <b>-n</b>, <b>-l</b> and <b>-q</b> are alternative ways to set the waveshape and the interpolation type without having to specify the rest of the parameters.</p> <p>For a flow diagram of how <b>flanger</b> works, say <b>sox_ng --help-effect flanger</b>.</p> </dd> 
<dt><b>gain </b>[<b>-e</b>|<b>-B</b>|<b>-b</b>|<b>-r</b>] [<b>-n</b>] [<b>-l</b>|<b>-h</b>] [<i>gain-dB</i>(0)]</dt> 
<dd>Apply amplification or attenuation to the audio signal or, in some cases, to some of its channels. Note that use of any of <b>-e</b>, <b>-B</b>, <b>-b</b>, <b>-r</b> and <b>-n</b> requires temporary file space to store the audio to be processed, so may be unsuitable for use with streamed audio. <p>Without other options, <i>gain-dB</i> adjusts the signal power level by the given number of dB: positive amplifies (beware of clipping), negative attenuates. With other options, the <i>gain-dB</i> amplification or attenuation is applied after the processing due to those options.</p> <p>With the <b>-e</b> option, the levels of the audio channels of a multichannel file are equalized, i.e. gain is applied to all channels other than that with the highest peak level so that all channels attain the same peak level (but, without also giving <b>-n</b>, the audio is not normalized).</p> <p>The <b>-B</b> (balance) option is similar to <b>-e</b>, but with <b>-B,</b> the RMS level is used instead of the peak level. <b>-B</b> might be used to correct stereo imbalance caused by an imperfect record turntable cartridge. Note that, unlike <b>-e</b>, <b>-B</b> might cause some clipping.</p> <p><b>-b</b> is similar to <b>-B</b> but has clipping protection, i.e. if necessary to prevent clipping whilst balancing, attenuation is applied to all channels. In conjunction with <b>-n</b>, <b>-B</b> and <b>-b</b> are synonymous.</p> <p>The <b>-r</b> option is used in conjunction with a prior invocation of <b>gain</b> with the <b>-h</b> option - see below for details.</p> <p>The <b>-n</b> option normalizes the audio to 0dB FSD. It is often used in conjunction with a negative <i>gain-dB</i> so that the audio is normalized to a given level below 0dB. For example,</p>  <pre>   sox_ng in.au out.au gain -n

    </pre> normalizes to 0dB, and  <pre>   sox_ng in.au out.au gain -n -3

    </pre> normalizes to -3dB. <p>The <b>-l</b> option invokes a simple limiter. For example,</p>  <pre>   sox_ng in.au out.au gain -l 6

    </pre> applies 6dB of gain but never clips. Note that limiting more than a few dBs more than occasionally in a piece of audio is not recommended as it can cause audible distortion. See the <b>compand</b> effect for a more capable limiter. <p>The <b>-h</b> option is used to apply gain to provide headroom for subsequent processing. For example, with</p>  <pre>   sox_ng in.au out.au gain -h bass +6

    </pre> 6dB of attenuation is applied prior to the bass boosting effect, ensuring that it does not clip. Of course, with <b>bass</b>, it is obvious how much headroom is needed but, with other effects (e.g. rate, dither), it is not always as clear. Another advantage of using <b>gain -h</b> rather than an explicit attenuation is that, if the headroom is not used by subsequent effects, it can be reclaimed with <b>gain -r</b>, for example:  <pre>   sox_ng in.au out.au gain -h bass +6 rate 44100 gain -r

    </pre> The above effects chain guarantees never to clip nor amplify; it attenuates if necessary to prevent clipping, but by only as much as is needed to do so. <p>Output formatting (dithering and bit-depth reduction) also requires headroom which cannot be reclaimed, e.g.</p>  <pre>   sox_ng in.au out.au gain -h bass +6 rate 44100 gain -rh dither

    </pre> Here, the second <b>gain</b> invocation reclaims as much of the headroom as it can from the preceding effects but retains as much headroom as is needed for subsequent processing. The SoX global option <b>-G</b> can be given to automatically invoke <b>gain -h</b> and <b>gain -r</b>. <p>See the <b>norm</b> and <b>vol</b> effects.</p> </dd> 
<dt><b>highpass</b>|<b>lowpass</b> [<b>-1</b>|<b>-2</b>] <i>frequency</i> [width[<b>q</b>|<b>o</b>|<b>h</b>|<b>k</b>]]</dt> 
<dd>Apply a high-pass or low-pass filter with 3dB point <i>frequency</i>. The filter can be either single-pole (with <b>-1</b>), or double-pole (the default, or with <b>-2</b>). <i>width</i> applies only to double-pole filters; the default is Q = 0.707 and gives a Butterworth response. The filters roll off at 6dB per pole per octave (20dB per pole per decade). The double-pole filters are described in detail in [1]. <p>These effects support the <b>--plot</b> global option.</p> <p>See <b>sinc</b> for filters with a steeper roll-off.</p> </dd> 
<dt><b>hilbert</b> [<b>-n </b><i>taps</i>]</dt> 
<dd>Apply an odd-tap Hilbert transform filter, phase shifting the signal by 90 degrees. <p>This is used in many matrix coding schemes and for analytic signal generation. The process is often written as a multiplication by <i>i</i> (or <i>j</i>), the imaginary unit.</p> <p>An odd-tap Hilbert transform filter has a band-pass characteristic, attenuating the lowest and highest frequencies. Its bandwidth can be controlled by the number of filter taps, which can be specified with <b>-n</b>. By default, the number of taps is chosen for a cutoff frequency of about 75 Hz.</p> <p>This effect supports the <b>--plot</b> global option.</p> </dd> 
<dt><b>ladspa</b> [<b>-l</b>] [<b>-r</b>] <i>module</i> [<i>plugin</i>] {<i>argument</i>}</dt> 
<dd>Apply a LADSPA [5] (Linux Audio Developer's Simple Plugin API) plugin. Despite the name, LADSPA is not Linux-specific and a wide range of effects is available as LADSPA plugins, such as CMT [6] (the Computer Music Toolkit) and Steve Harris's plugin collection [7]. The first argument is the plugin module, the second the name of the plugin (a module can contain more than one plugin) and any other arguments are for the control ports of the plugin. Missing arguments are supplied by default values if possible. <p>Normally, the number of input ports of the plugin must match the number of input channels and the number of output ports determines the output channel count. However, the <b>-r</b> (replicate) option allows cloning a mono plugin to handle multichannel input.</p> <p>Some plugins introduce latency which SoX may optionally compensate for. The <b>-l</b> (latency compensation) option automatically compensates for latency as reported by the plugin via an output control port named &quot;latency&quot;.</p> <p>If it is set, the environment variable <b>LADSPA_PATH</b> is used as the search path for plugins. See <b>LADSPA_PATH</b> in the section <b>ENVIRONMENT</b>.</p> </dd> 
<dt><b>loudness</b> [<i>gain</i> [<i>reference</i>]]</dt> 
<dd>Loudness control is similar to the <b>gain</b> effect but provides equalization for the human auditory system. See http://en.wikipedia.org/wiki/Loudness for a detailed description of loudness. The gain is adjusted by the given <i>gain</i> parameter (usually negative) and the signal equalized according to ISO 226 w.r.t. a reference level of 65dB, though an alternative <i>reference</i> level may be given if the original audio has been equalized at some other level. A default gain of -10dB is used if a <i>gain</i> value is not given. <p>See the <b>gain</b> effect.</p> </dd> 
<dt><b>lowpass</b> [<b>-1</b>|<b>-2</b>] <i>frequency</i> [width[<b>q</b>|<b>o</b>|<b>h</b>|<b>k</b>]]</dt> 
<dd>Apply a low-pass filter. See the description of the <b>highpass</b> effect for details.</dd> 
<dt><b>mcompand</b> <b>&quot;</b><i>compand-args</i><b>&quot;</b> {<i>frequency </i><b>&quot;</b><i>compand-args</i><b>&quot;</b>}</dt> 
<dd> <p>The quoted <i>compand-args</i> are as for the <b>compand</b> effect: <br/> <i>attack1</i><b>,</b><i>decay1</i>{<b>,</b><i>attack</i><b>,</b><i>decay</i>} <br/> [<i>soft-knee-dB</i><b>:</b>]<i>in-dB1</i>[<b>,</b><i>out-dB1</i>]{<b>,</b><i>in-dB</i><b>,</b><i>out-dB</i>} <br/> [<i>gain</i> [<i>initial-volume-dB</i> [<i>delay</i>]]]</p> <p>The multi-band compander is similar to the single-band compander but the audio is first divided into bands using Linkwitz-Riley crossover filters and a separately specifiable compander is run on each band. See the <b>compand</b> effect for the definition of its parameters. Compand parameters are specified between double quotes and the crossover frequency for that band is given by <i>crossover-freq</i>; these can be repeated to create multiple bands.</p> <p>The following examples approximate Dolby A compression and decompression, as used for tape noise reduction in professional recording studios:</p>  <pre>   # Dolby A compressor
   sox_ng in.au dolbyA.au mcompand \
      &quot;.1,.1 4:-56,-46,-36,-26,-26,-20,-17,-15,-9,-9&quot; 80 \
      &quot;.1,.1 4:-56,-46,-36,-26,-26,-20,-17,-15,-9,-9&quot; 3k \
      &quot;.1,.1 4:-56,-46,-36,-26,-26,-20,-17,-15,-9,-9&quot; 9k \
      &quot;.1,.1 4:-56,-42,-36,-23,-26,-18,-17,-14,-9,-9&quot;
   # Dolby A decompressor
   sox_ng dolbyA.au out.au mcompand \
      &quot;.1,.1 4:-46,-56,-26,-36,-20,-26,-15,-17,-9,-9&quot; 80 \
      &quot;.1,.1 4:-46,-56,-26,-36,-20,-26,-15,-17,-9,-9&quot; 3k \
      &quot;.1,.1 4:-46,-56,-26,-36,-20,-26,-15,-17,-9,-9&quot; 9k \
      &quot;.1,.1 4:-42,-56,-23,-36,-18,-26,-14,-17,-9,-9&quot;

    </pre> Real Dolby A probably compands each channel separately but that is left as an exercise to interested readers. <p>See <b>compand</b> for a single-band companding effect.</p> </dd> 
<dt><b>noiseprof</b> [<i>profile-file</i>]</dt> 
<dd>Calculate a profile of the audio for use in noise reduction. See the description of the <b>noisered</b> effect for details.</dd> 
<dt><b>noisered</b> [<i>profile-file</i> [<i>amount</i>]]</dt> 
<dd>Reduce noise in the audio signal by profiling and filtering. This effect is moderately effective at removing consistent background noise such as hiss or hum. To use it, first run SoX with the <b>noiseprof</b> effect on a section of audio that ideally would contain silence but in fact contains noise - such sections are typically found at the beginning or the end of a recording. <b>noiseprof</b> writes a noise profile to <i>profile-file</i> or to stdout if no <i>profile-file</i> or if `-' is given. E.g.  <pre>   sox_ng speech.wav -n trim 0 1.5 noiseprof speech.noise-profile

    </pre> To actually remove the noise, run SoX again, this time with the <b>noisered</b> effect; <b>noisered</b> reduces noise according to a noise profile generated by <b>noiseprof</b>, from <i>profile-file</i> if it is given or from stdin if no <i>profile-file</i> or if `-' is given. E.g.  <pre>   sox_ng speech.wav cleaned.wav noisered speech.noise-profile 0.3

    </pre> How much noise should be removed is specified by <i>amount</i>-<i>a</i> number between 0 and 1 with a default of 0.5. Higher numbers remove more noise but present a greater likelihood of removing wanted components of the audio signal. Before replacing an original recording with a noise-reduced version, experiment with different <i>amount</i> values to find the optimal one for your audio; use headphones to check that you are happy with the results, paying particular attention to quieter sections of the audio. <p>On most systems, the two stages - profiling and reduction - can be combined using a pipe, e.g.</p>  <pre>   sox_ng noisy.wav -n trim 0 1 noiseprof | \
      play_ng noisy.wav noisered

    </pre> </dd> 
<dt><b>norm</b> [<i>dB-level(0)</i>]</dt> 
<dd>Normalize the audio. <b>norm</b> is just an alias for <b>gain -n</b>; see the <b>gain</b> effect for details.</dd> 
<dt><b>oops</b></dt> 
<dd>Out Of Phase Stereo effect. Mixes stereo to twin mono where each mono channel contains the difference between the left and right stereo channels. This is sometimes known as the `karaoke' effect as it often has the effect of removing most or all of the vocals from a recording. It is equivalent to <b>remix 1,2i 1,2i</b>.</dd> 
<dt><b>overdrive</b> [<i>gain</i>(20) [<i>color</i>(20)]]</dt> 
<dd>Non-linear distortion. The <i>color</i> parameter controls the amount of even harmonic content in the overdriven output. Both parameters range from 0 to 100.</dd> 
<dt><b>pad</b> { <i>[%]length</i>[<b>@</b><i>position(=)</i>] }</dt> 
<dd>Pad the audio with silence at the beginning, at the end or at any specified points throughout the audio. <i>length</i> is the amount of silence to insert and <i>position</i> the position in the input audio stream at which to insert it. Any number of lengths and positions may be specified, provided that a specified position is not less that the previous one. <i>Position</i> is optional for the first and last lengths specified and if omitted correspond to the beginning and the end of the audio respectively. For example, <b>pad 1.5 1.5</b> adds 1.5 seconds of silence at each end of the audio, whilst <b>pad 4000s@3:00</b> inserts 4000 samples of silence 3 minutes into the audio. If silence is wanted only at the end of the audio, either specify the end position or specify a zero-length pad at the start. <p>If a pad specification starts with with a <b>%</b> sign, the output is padded to a multiple of <i>length</i> at the specified position. For example, <b>pad 0 %10</b> adds silence at the end of the audio up to the next multiple of 10 seconds.</p> <p>See <b>delay</b> for an effect that can add silence at the beginning of the audio on a channel-by-channel basis.</p> </dd> 
<dt><b>phaser</b> [<b>-n</b>|<b>l</b>|<b>q</b>] [<b>-s</b>|<b>t</b>] [<i>gain-in</i>(.4) <i>gain-out</i>(.74) <i>delay</i>(3) <i>regen</i>(.4) <i>speed</i>(.5) [<b>-s</b>|<b>-t</b>(<b>-s</b>)]</dt> 
<dd>Add a phasing effect to the audio. See [3] for a detailed description of phasing. <p><i>delay</i> gives the maximum delay in milliseconds from 0 to 1000, <i>regen</i> the amount of feedback from the delay from −1 to +1 and <i>speed</i> the frequency of delay-time modulation wave in Hz.</p> <p>The modulation is either sinusoidal (<b>-s</b>), which is preferable for multiple instruments, or triangular (<b>-t</b>) which gives single instruments a sharper phasing effect. <i>regen</i> can be from −1 to +1 but should usually be less than 0.5 to avoid clipping and <i>gain-out</i> is the final volume adjustment from −1 to +1.</p> <p>The <b>-l</b> flag makes <b>phaser</b> do linear interpolation between samples when the offset into the delay line is not a whole number, which is about 15% slower but much less noisy and <b>-q</b> does quadratic interpolation, which is about 50% slower but even less noisy. <b>-n</b> explicitly asks for no interpolation, the default, fast and fuzzy.</p> <p>In sox_ng, <b>-s</b> or <b>-t</b> can be given at the start or the end; to be compatible with earlier versions of SoX, supply all the parameters with one of these at the end, use <i>gain-in</i> and <i>gain-out</i> from 0 to 1, <i>delay</i> from 0 to 5, <i>speed</i> from 0.1 to 2 and don't use interpolation.</p> <p>Technically, the SoX <b>phaser</b> is not a phaser; it is a flanger. A flanger does comb filtering with equidistant spacing (e.g. 100Hz, 200Hz, 300Hz, 400Hz, ...), while a real phaser does comb filtering with factored spacing (e.g. 100Hz, 200Hz, 400Hz, 800Hz, ...) that sounds more harmonic.</p> <p>For example:</p>  <pre>   play_ng snare.flac phaser 0.8 0.74 3 0.4 0.5 -t

    </pre> Gentler:  <pre>   play_ng snare.flac phaser 0.9 0.85 4 0.23 1.3 -s

    </pre> A popular sound:  <pre>   play_ng snare.flac phaser 0.89 0.85 1 0.24 2 -t

    </pre> More severe:  <pre>   play_ng snare.flac phaser 0.6 0.66 3 0.6 2 -t

    </pre> For a flow diagram of how <b>phaser</b> works, say <b>sox_ng --help-effect phaser</b>.</dd> 
<dt><b>pitch </b>[<b>-q</b>] <i>shift</i> [<i>segment</i> [<i>search</i> [<i>overlap</i>]]]</dt> 
<dd>Change the audio pitch but not the tempo. <p><i>shift</i> gives the pitch shift as positive or negative `cents' (i.e. 100ths of a semitone).</p> <p><b>Pitch</b> and <b>tempo</b> share the same fundamental algorithm; see the <b>tempo</b> effect for a description of the other parameters.</p> <p>See the <b>bend</b>, <b>speed</b> and <b>tempo</b> effects.</p> </dd> 
<dt><b>rate</b> [<b>-q</b>|<b>-l</b>|<b>-m</b>|<b>-g</b>|<b>-h</b>|<b>-e</b>|<b>-v</b>|<b>-u</b>] [override-options] [<i>frequency</i>]</dt> 
<dd>Change the audio sampling rate (i.e. resample the audio) to any given <i>frequency</i> (even non-integer if this is supported by the output file format) using a quality level defined as follows:  <table> <tr> <td style="text-align: center;"><i> </i></td> <td style="text-align: center;"><i>Quality</i></td> <td style="text-align: center;"><i>B/W</i></td> <td style="text-align: center;"><i>Rej dB</i></td> <td><i>Typical Use</i></td> </tr> <tr> <td style="text-align: center;"><b>-q</b></td> <td style="text-align: center;">quick</td> <td style="text-align: center;">n/a</td> <td style="text-align: center;">≈30@Fs/4</td> <td>playback on ancient hardware</td> </tr> <tr> <td style="text-align: center;"><b>-l</b></td> <td style="text-align: center;">low</td> <td style="text-align: center;">80%</td> <td style="text-align: center;">100</td> <td>playback on old hardware</td> </tr> <tr> <td style="text-align: center;"><b>-m</b></td> <td style="text-align: center;">medium</td> <td style="text-align: center;">95%</td> <td style="text-align: center;">100</td> <td>audio playback</td> </tr> <tr> <td style="text-align: center;"><b>-g</b></td> <td style="text-align: center;">generic</td> <td style="text-align: center;">95%</td> <td style="text-align: center;">100</td> <td>16-bit</td> </tr> <tr> <td style="text-align: center;"><b>-h</b></td> <td style="text-align: center;">high</td> <td style="text-align: center;">95%</td> <td style="text-align: center;">125</td> <td>20-bit for 16-bit mastering</td> </tr> <tr> <td style="text-align: center;"><b>-e</b></td> <td style="text-align: center;">extreme</td> <td style="text-align: center;">95%</td> <td style="text-align: center;">150</td> <td>24-bit</td> </tr> <tr> <td style="text-align: center;"><b>-v</b></td> <td style="text-align: center;">very high</td> <td style="text-align: center;">95%</td> <td style="text-align: center;">175</td> <td>28-bit for 24-bit mastering</td> </tr> <tr> <td style="text-align: center;"><b>-u</b></td> <td style="text-align: center;">ultra</td> <td style="text-align: center;">95%</td> <td style="text-align: center;">200</td> <td>32-bit</td> </tr> </table> <p>These can also be selected with <b>-Q </b><i>n</i> with <i>n</i> from 0 to 7.</p> <p>B/W (bandwidth) is the percentage of the audio frequency band that is preserved and <i>Rej dB</i> is the level of noise rejection. Increasing levels of resampling quality come at the expense of increasing amounts of time to process the audio. If no quality option is given, the quality level used is `high' when processing audio and `low' when playing it. See <b>Playing &amp; Recording Audio</b> above.</p> <p>The `quick' algorithm uses cubic interpolation; all others use band-limited interpolation. By default, all algorithms have a linear phase response; for `medium' and above, the phase response is configurable (see below).</p> <p>The <b>rate</b> effect is invoked automatically if SoX's <b>-r</b> option specifies a rate that is different to that of the input file(s). Alternatively, if this effect is given explicitly, then SoX's <b>-r</b> option need not be given. For example, the following two commands are equivalent:</p>  <pre>   sox_ng input.wav -r 48k output.wav bass -b 24
   sox_ng input.wav        output.wav bass -b 24 rate 48k

    </pre> though the second command is more flexible as it allows <b>rate</b> options to be given, and allows the effects to be ordered arbitrarily. <p>A user notes that resampling tracks and then concatenating them is more likely to create clicks at the joints than joining them first and resampling the result, due to edge effects.</p> <p><b>Override Options</b></p> <p>The simple quality selection described above provides settings that satisfy the needs of the vast majority of resampling tasks. Occasionally, however, it may be desirable to fine-tune the resampler's filter response; for qualities `medium' and above, this can be achieved using the override options in the following table:</p>  <table> <tr> <td><b>-M/-I/-L</b></td> <td>Phase response=minimum/intermediate/linear</td> </tr> <tr> <td><b>-s</b></td> <td>Steep filter (bandwidth=99%)</td> </tr> <tr> <td><b>-a</b></td> <td>Allow aliasing/imaging above the pass band</td> </tr> <tr> <td><b>-b </b><i>width</i></td> <td>Any bandwidth % (74-99.7 or 85-99.7 with 0fR)</td> </tr> <tr> <td><b>-p </b><i>phase</i></td> <td>Any phase response (0=minimum, 25=intermediate, 50=linear, 100=maximum)</td> </tr> </table> <p>All resamplers use filters that can sometimes create `echo' (a.k.a. `ringing') artefacts with transient signals such as those that occur with `finger snaps' or other highly percussive sounds. Such artefacts are much more noticeable to the human ear if they occur before the transient (`pre-echo') than if they occur after it (`post-echo'). Note that the frequency of any such artefacts is related to the smaller of the original and new sampling rates but if this is at least 44.1kHz, the artefacts will lie outside the range of human hearing.</p> <p>A phase response setting may be used to control the distribution of any transient echo between `pre' and `post': with minimum phase, there is no pre-echo but the longest post-echo; with linear phase, pre- and post-echo are in equal amounts (in signal terms, but not in audibility); the intermediate phase setting attempts to find the best compromise by selecting a small length (and level) of pre-echo and a medium-length of post-echo.</p> <p>A minimum, intermediate or linear phase response is selected using the <b>-M</b>, <b>-I</b> and <b>-L</b> options; a custom phase response can be created with the <b>-p</b> option. Note that phase responses between `linear' and `maximum' (greater than 50) are rarely useful.</p> <p>A resampler's bandwidth setting determines how much of the frequency content of the original signal (w.r.t. the original sample rate when upsampling or the new sample rate when downsampling) is preserved during conversion. The term `pass band' is used to refer to all frequencies up to the bandwidth point (e.g. for a 44.1kHz sampling rate and a resampling bandwidth of 95%, the pass band represents frequencies from 0Hz (DC) to circa 21kHz). Increasing the resampler's bandwidth results in a slower conversion and can increase transient echo artefacts (and vice versa).</p> <p>The <b>-s</b> `steep filter' option changes the resampling bandwidth from the default of 95% (based on the 3dB point) to 99%. The <b>-b</b> option allows the bandwidth to be set to any value in the range 74-99.7% but bandwidth values greater than 99% are not recommended for normal use as they can cause excessive transient echo.</p> <p>If the <b>-a</b> option is given, aliasing/imaging above the pass band is allowed. For example, with 44.1kHz sampling rate and a resampling bandwidth of 95%, this means that frequency content above 21kHz can be distorted. However, since this is above the pass band (i.e. above the highest frequency of interest/audibility), this may not be a problem. The benefits of allowing aliasing/imaging are reduced processing time and reduced (by almost half) transient echo artefacts.</p> <p>The <b>-d</b> option sets the bit-accuracy in the range 15 to 33, or <b>-R</b> sets the bit-accuracy to obtain rejection of a specified number of dB.</p> <p>Examples:</p>  <pre>   sox_ng input.wav -b 16 output.wav rate -s -a 44100 dither -s

    </pre> is default (high) quality resampling with overrides for a steep filter, to allow aliasing, at a 44.1kHz sample rate and noise-shaped dithering to a 16-bit WAV file.  <pre>   sox_ng input.wav -b 24 output.aiff rate -v -I -b 90 48k

    </pre> is very high quality resampling with overrides for an intermediate phase, a bandwidth of 90%, at a 48k sampling rate and storing the output to a 24-bit AIFF file. <p><b>Advanced Options</b></p> <p>The <b>-i</b> option forces the use of a particular interpolator coefficient from -1 to 2.</p> <p>The <b>-c</b> option tries to limit the number of coefficients to a number of kilobytes; its argument can be from 100 up.</p> <p>The <b>-B</b> option sets the percentage of the pass-band to preserve, from 53 to 95.</p> <p>The <b>-A</b> option sets the percentage of the bandwidth without aliasing, from 85 to 100.</p> <p><b>-f</b> sets zero pass-band roll-off instead of 0.01dB for -Q 0-2.</p> <p><b>-n</b> disables internal small-integer optimizations and</p> <p><b>-t</b> increases the irrational ratio accuracy.</p> </dd> 
<dt><b>remix</b> [<b>-a</b>|<b>-m</b>] [<b>-p</b>] &lt;<i>out-spec</i>&gt;</dt> 
<dd><i>out-spec</i>	= <b>0</b> | <i>in-spec</i>{<b>,</b><i>in-spec</i>} <br/> <i>in-spec</i>	= [<i>in-chan</i>][<b>-</b>[<i>in-chan2</i>]][<i>vol-spec</i>] <br/> <i>vol-spec</i>	= <b>p</b>|<b>i</b>|<b>v</b>[<i>volume</i>] <p>Select and mix input audio channels into output audio channels. Each output channel is specified in turn by a given <i>out-spec</i> which is a list of contributing input channels and volume specifications.</p> <p>Note that this effect operates on the audio channels within the SoX effects processing chain; it should not be confused with the <b>-m</b> global option, where multiple files are mix-combined before entering the effects chain.</p> <p>An <i>out-spec</i> contains comma-separated input channel numbers and hyphen-delimited channel number ranges; alternatively, <b>0</b> may be given to create a silent output channel. For example,</p>  <pre>   sox_ng input.wav output.wav remix 6 7 8 0

    </pre> creates an output file with four channels, where channels 1, 2, and 3 are copies of channels 6, 7, and 8 in the input file, and channel 4 is silent. Whereas  <pre>   sox_ng input.wav output.wav remix 1-3,7 3

    </pre> creates a (somewhat bizarre) stereo output file where the left channel is a mix-down of input channels 1, 2, 3 and 7 and the right channel is a copy of input channel 3. <p>Where a range of channels is specified, the channel numbers to the left and right of the hyphen are optional and default to 1 and to the number of input channels respectively. Thus</p>  <pre>   sox_ng input.wav output.wav remix -

    </pre> performs a mix-down of all input channels to mono. <p>By default, where an output channel is mixed from multiple input channels, each input channel is scaled by a factor of ¹/n. Custom mixing volumes can be set by following a given input channel or range of input channels with a <i>vol-spec</i> (volume specification) which is one of the letters <b>p</b>, <b>i</b>, or <b>v</b>, followed by a volume number, the meaning of which depends on the given letter:</p>  <table> <tr> <td><i>Letter</i></td> <td><i>Volume number</i></td> <td><i>Notes</i></td> </tr> <tr> <td style="text-align: center;"><b>p</b></td> <td>power adjust in dB</td> <td>0 = no change</td> </tr> <tr> <td style="text-align: center;"><b>i</b></td> <td>power adjust in dB</td> <td>As for <b>p</b> but invert the audio</td> </tr> <tr> <td style="text-align: center;"><b>v</b></td> <td>voltage multiplier</td> <td>1 = no change; 0.5 ≈ 6dB attenuation; 2 ≈ 6dB gain; -1 = invert</td> </tr> </table> <p>If an <i>out-spec</i> includes at least one <i>vol-spec</i> then, by default, ¹/n scaling is not applied to any other channels in the same <i>out-spec</i> (though maybe in other <i>out-spec</i>s) though the <b>-a</b> (automatic) option can be given to retain the automatic scaling in this case. For example,</p>  <pre>   sox_ng input.wav output.wav remix 1,2 3,4v0.8

    </pre> results in channel level multipliers of 0.5,0.5 and 1,0.8, whereas  <pre>   sox_ng input.wav output.wav remix -a 1,2 3,4v0.8

    </pre> results in channel level multipliers of 0.5,0.5 and 0.5,0.8. <p>The <b>-m</b> (manual) option disables all automatic volume adjustments, so</p>  <pre>   sox_ng input.wav output.wav remix -m 1,2 3,4v0.8

    </pre> results in channel level multipliers of 1,1 and 1,0.8. <p>The volume number is optional and omitting it corresponds to no volume change; however, the only case in which this is useful is in conjunction with <b>i</b>. For example, if <i>input.wav</i> is stereo, then</p>  <pre>   sox_ng input.wav output.wav remix 1,2i

    </pre> is a mono equivalent of the <b>oops</b> effect. <p>If the <b>-p</b> option is given, any automatic ¹/n scaling is replaced by ¹/√n (`power') scaling; this gives a louder mix but one that may occasionally clip.</p> <p>One use of the <b>remix</b> effect is to split an audio file into a set of files, each containing one of the constituent channels in order to perform subsequent processing on individual audio channels. When more than a few channels are involved, a script such as the following is useful:</p>  <pre>#! /bin/sh
chans=`soxi_ng -c &quot;$1&quot;`
while [ $chans -ge 1 ]; do
   chans0=`printf %02i $chans`   # 2 digits hence up to 99 chans
   out=`echo &quot;$1&quot;|sed &quot;s/\(.*\)\.\(.*\)/\1-$chans0.\2/&quot;`
   sox_ng &quot;$1&quot; &quot;$out&quot; remix $chans
   chans=`expr $chans - 1`
done

    </pre> If a file <i>input.wav</i> containing six audio channels were given, the script would produce six output files: <i>input-01.wav</i>, <i>input-02.wav</i>, ..., <i>input-06.wav</i>. <p>See the <b>swap</b> effect.</p> </dd> 
<dt><b>repeat</b> [<i>count</i>(1)|<b>-</b>]</dt> 
<dd>Repeat the entire audio <i>count</i> times, or once if <i>count</i> is not given. The special value <b>-</b> requests infinite repetition. It requires temporary file space to store the audio to be repeated. Note that repeating once yields two copies: the original audio and the repeated audio.</dd> 
<dt><b>reverb</b> [<b>-w</b>] [<i>reverberance</i>(50%) [<i>HF-damping</i>(50%) [<i>room-scale</i>(100%)</dt> 
<dd>[<i>stereo-depth</i>(100%) [<i>pre-delay</i>(0ms) [<i>wet-gain</i>(0dB)]]]]]] <p>Add reverberation to the audio using the `freeverb' algorithm. A reverberation effect is sometimes desirable for concert halls that are too small or contain so many people that the hall's natural reverberance is diminished. Applying a small amount of stereo reverb to a dry mono signal usually makes it sound more natural. See [3] for a detailed description of reverberation.</p> <p>This effect increases the volume of the audio and continues to reverberate after the input finishes so, to prevent clipping and keep the audible part of the final reverberation, a typical invocation might be:</p>  <pre>   play_ng dry.au gain -3 pad 0 1 reverb

    </pre> The <b>-w</b> option can be given to select only the `wet' signal, thus allowing it to be processed further, independently of the `dry' signal. E.g.  <pre>   play_ng -m in.au &quot;|sox_ng in.au -p reverse reverb -w reverse&quot;

    </pre> for a reverse reverb effect.</dd> 
<dt><b>reverse</b></dt> 
<dd>Reverse the audio completely. Requires temporary file space to store the audio to be reversed.</dd> 
<dt><b>riaa</b></dt> 
<dd>Apply RIAA vinyl playback equalization. The sampling rate must be 44.1, 48, 88.2, 96 or 192kHz. <p>This effect supports the <b>--plot</b> global option.</p> </dd> 
<dt><b>saturation</b> [<i>type</i> [<i>blend</i> [<i>offset</i> [<i>drive|color|threshold</i>]]]]</dt> 
<dd>Add saturation, which can produce effects ranging from subtle warmth to crunchy fuzz. The <i>type</i> parameter selects the saturation type: <b>tanh</b> (the default), <b>sqrt</b> or <b>diode</b>. <p>For all types, the <i>blend</i> parameter (default 1) controls the mixture of wet and dry signals in the output, with 1 being fully wet. The <i>offset</i> parameter (default 0) adds a DC offset to the input to produce asymmetric distortion. The offset is removed from the output, so that a zero input level produces a zero output level, but when the input is non-zero the output waveform is likely to be asymmetric.</p> <p>The <b>tanh</b> saturation type uses the hyperbolic tangent function to apply soft clipping. The <i>drive</i> parameter (default 1) controls the input gain and thus the amount of distortion.</p> <p>The <b>sqrt</b> saturation type uses a mixture of two functions: <i>x*sqrt(|x|)</i> and <i>sgn(x)*sqrt(|x|)</i>, which give different tonal qualities to the output. The <i>color</i> parameter (default 0.5) controls the mixture of these functions, with 0 being purely <i>x*sqrt(|x|)</i> and 1 being purely <i>sgn(x)*sqrt(|x|)</i>.</p> <p>The <b>diode</b> saturation type models the effect of using a pair of diodes to clip the signal when it exceeds a <i>threshold</i> (default 0.5). The <i>blend</i> parameter, by mixing the wet and dry signals, effectively controls the amount of attenuation that occurs above the threshold, from no attenuation when <i>blend</i> is 0 to complete attenuation (hard clipping) when <i>blend</i> is 1.</p> <p>See the <b>overdrive</b> effect for another kind of non-linear distortion. When the <i>offset</i> parameter is used to produce asymmetric distortion, the <b>highpass</b> effect can be used to rebalance the waveform's positive and negative amplitude.</p> </dd> 
<dt><b>sdm</b> [<b>-f </b><i>filter</i>] [<b>-t </b><i>order</i>] [<b>-n </b><i>num</i>] [<b>-l </b><i>latency</i>]</dt> 
<dd>Apply a 1-bit sigma-delta modulator producing DSD output. The input should be previously upsampled, e.g. with the <b>rate</b> effect, to a high rate, 2.8224MHz for DSD64. The <b>-f</b> option selects the noise-shaping filter from the following list where the number indicates the order of the filter:  <table> <tr> <td>clans-4</td> <td>sdm-4</td> </tr> <tr> <td>clans-5</td> <td>sdm-5</td> </tr> <tr> <td>clans-6</td> <td>sdm-6</td> </tr> <tr> <td>clans-7</td> <td>sdm-7</td> </tr> <tr> <td>clans-8</td> <td>sdm-8</td> </tr> </table> </dd> 
<dt> </dt> 
<dd>The noise filter may be combined with a partial trellis/viterbi search by supplying the following options:</dd>
</dl> <dl> 
<dt><b>-t </b><i>order</i></dt> 
<dd>Trellis order, max 32.</dd> 
<dt><b>-n </b><i>num</i></dt> 
<dd>Number of paths to consider, max 32.</dd> 
<dt><b>-l </b><i>latency</i></dt> 
<dd>Output latency, max 2048.</dd>
</dl> <dl> 
<dt> </dt> 
<dd>The result of using these parameters is hard to predict and can include high noise levels or instability. Caution is advised.</dd> 
<dt><b>silence </b>[<b>-l</b>] <i>above-periods</i> [<i>duration threshold</i>[<b>d</b>|<b>%</b>]]</dt> 
<dd>[<i>below-periods duration threshold</i>[<b>d</b>|<b>%</b>]] <p>Removes silence from the beginning, middle or end of the audio, where `silence' is determined by a specified threshold.</p> <p>The <i>above-periods</i> value is used to indicate whether audio should be trimmed at the beginning of the audio. A value of zero indicates that no silence should be trimmed from the beginning in which case <i>duration</i> and <i>threshold</i> are omitted. When a non-zero <i>above-periods</i> is specified, you must also specify a <i>duration</i> and <i>threshold</i> and it trims audio until it finds non-silence. It will normally be 1 when trimming silence from the beginning of the audio, but it can be increased to higher values to trim all audio up to the Nth non-silence period. For example, if you have an audio file with two songs that each contains 2 seconds of silence before the song, you could specify an <i>above-period</i> of 2 to strip out both silences and the first song.</p> <p><i>duration</i> indicates the amount of time for which non-silence must be detected before it stops trimming the silence before it. By increasing <i>duration</i>, short bursts of quiet noise can be treated as silence and trimmed off. <i>duration</i> has the peculiarity that a bare number is interpreted as a sample count, not as a number of seconds. To specify seconds, either use the <b>t</b> suffix (as in <b>2t</b>), a decimal point (as in <b>2.0</b>) or specify minutes too (as in <b>0:02</b>).</p> <p><i>threshold</i> indicates the maximum sample value in any channel is considered silence. For digital audio, a value of 0 may be fine but for audio recorded from analog you may wish to increase the value to include background noise. <i>threshold</i> numbers may be suffixed with <b>d</b> to indicate that the value is in decibels or <b>%</b> to indicate a percentage of the maximum possible sample value. By default, it is in percent.</p> <p>To trim silence from the end of the audio, specify a <i>below-periods</i> count, which means to remove all audio after the last onset of silence is detected. Normally, this will be 1 but it can be increased to leave shorter periods of silence and the audio that follows them intact. For example, if you have a track with 1 second of silence in the middle and 1 second at the end, you could set <i>below-period</i> to 2 to leave the middle silence and what follows it and remove from the final silence on.</p> <p>When <i>below-periods</i> is given, its <i>duration</i> specifies the length of silence that must exist before audio is not copied any more. By specifying a higher <i>duration</i>, shorter silences that are wanted can be left in the audio. For example, if you have a song with 1 second of silence in the middle and 2 seconds of silence at the end, a <i>duration</i> of 2 could be used to skip over the middle silence and trim the end instead of starting trimming from half way through.</p> <p>Unfortunately, the length of the silence at the end has to be longer than any preceding silence for this to work so you must know the length of the silence at the end.</p> <p>A more reliable way to trim silence from the end is to use the <b>silence</b> effect in combination with the <b>reverse</b> effect. By first reversing the audio, you can use the <i>above-periods</i> to trim from what looks like the front of the file, then reverse it again to get back to normal.</p> <p>To remove silence from the middle of a file, give a negative <i>below-periods</i>. This value is then treated as positive value and is also used to indicate that the effect should restart processing as specified by the <i>above-periods</i>, making it suitable for removing periods of silence in the middle of the audio.</p> <p>The <b>-l</b> option indicates that <i>below-periods</i>' <i>duration</i> of `silent' audio should be left intact at the beginning of each period of silence, for example, if you want to remove long pauses between words but do not want to remove the pauses completely.</p> <p>The following example shows how this effect can be used to make a recording that does not contain the silence that usually occurs between pressing the record button and the start of the performance:</p>  <pre>   rec_ng <i>parameters filename other-effects</i> silence 1 5 2%

    </pre> This example should remove the start of the recording until there's a period of non-silence longer than 0.2s and louder than 0.1%, then start searching for a silence that's longer than 1s and quieter than 3% and remove it if found, leaving the first 1s of it in place, then start copying again until a silence is found that's longer than 1s and quieter than 3%, trim that to 1s and so on.  <pre>   sox_ng in.au out.au silence -l 1 0.2 0.1% -1 1.0 3%

    </pre> </dd> 
<dt><b>sinc</b> [<b>-a</b><i> att</i>|<b>-b</b><i> beta</i>] [<b>-p</b><i> phase</i>|<b>-M</b>|<b>-I</b>|<b>-L</b>] [<b>-t</b><i> tbw</i>|<b>-n</b><i> taps</i>]</dt> 
<dd>[<i>freqHP</i>][<b>-</b><i>freqLP</i> [<b>-t</b> tbw|<b>-n</b> taps]] [<b>-r</b>]] [<b>-d</b>]] <p>Apply a kaiser-windowed low-pass, high-pass, band-pass or band-reject filter to the signal. The <i>freqHP</i> and <i>freqLP</i> parameters give the frequencies of the 6dB points of a high-pass and low-pass filter that may be invoked individually or together. If both are given, <i>freqHP</i> less than <i>freqLP</i> creates a band-pass filter and <i>freqHP</i> greater than <i>freqLP</i> creates a band-reject filter. For example, the invocations</p>  <pre>   sinc 3k
   sinc -4k
   sinc 3k-4k
   sinc 4k-3k

    </pre> create a high-pass, low-pass, band-pass and band-reject filter respectively. <p>The default stop band attenuation of 120dB can be overridden with <b>-a</b>; alternatively, the kaiser window's `beta' parameter can be given directly with <b>-b</b>.</p> <p>The default transition bandwidth of 5% of the total band can be overridden with <b>-t</b> (and <i>tbw</i> in Hertz); alternatively, the number of filter taps can be given directly with <b>-n</b> and is limited to the range of 11-32767.</p> <p>If both <i>freqHP</i> and <i>freqLP</i> are given, a <b>-t</b> or <b>-n</b> option given to the left of the frequencies applies to both frequencies; one of these options given to the right of the frequencies applies only to <i>freqLP</i>.</p> <p>The <b>-p</b>, <b>-M</b>, <b>-I</b> and <b>-L</b> options control the filter's phase response; see the <b>rate</b> effect for details.</p> <p>The <b>-r</b> option controls whether the filter should round the number of taps to the closest integer instead of truncating it.</p> <p>The <b>-d</b> option specifies that, if a low-pass filter is being created and the cutoff frequency is at or above the Nyquist frequency, the <b>sinc</b> effect should be deleted from the effects chain instead of failing.</p> <p>This effect supports the <b>--plot</b> global option.</p> </dd> 
<dt><b>softvol</b> [<i>volume</i>(1.0) [<i>double-time</i>(0) [<i>headroom</i>(0)]]]</dt> 
<dd>The soft volume effect applies a simple multiplier to the audio ensuring that it does not clip. When a sample would have clipped the volume multiplier is automatically reduced to compensate. <p>It is a simple compander with the advantages of running fast, having no pre- or post-echo and reacting on the crests of the wave, so its volume-reduction glitches don't add audible noise.</p> <p><i>volume</i> sets the initial volume multiplier; the default of 1.0 means no change.</p> <p><i>double-time</i> says that the volume should slowly increase at a rate that makes it double every <i>double-time</i> seconds. A good value for usual music is 10 and the default value of 0 says that the volume should not increase automatically.</p> <p><i>headroom</i> is in dB and limits the loudest amplitude to less than the 32-bit maximum. This may be necessary when the final bit-depth reduction and/or dithering make it clip. A value of 0.1 is sufficient to protect down to a bit-depth of 8 with dithering.</p> <p>When playing sound in interactive mode, the `<b>v</b>' and `<b>V</b>' keys reduce and increase the volume if there is a <b>softvol</b> in the effects chain. If there are more than one, which one it adjusts is probably random.</p> </dd> 
<dt><b>spectrogram </b>[<i>options</i>]</dt> 
<dd>Create a spectrogram of the audio. The audio is passed unmodified through the SoX processing chain. This effect is optional - type <b>sox_ng --help</b> and check the list of supported effects to see if it has been included. <p>The spectrogram is rendered in a Portable Network Graphic (PNG) file and shows time in the X axis, frequency in the Y axis and audio signal magnitude in the Z axis, represented by the color (or optionally the intensity) of the pixels in the X-Y plane. If the audio signal contains multiple channels, these are shown from top to bottom starting from channel 1, which is the left channel for stereo audio.</p> <p>For example, if `my.wav' is a stereo file, then</p>  <pre>   sox_ng my.wav -n spectrogram

    </pre> creates a spectrogram of the entire file in the file `spectrogram.png'. More often though, analysis of a smaller portion of the audio is required; e.g. with  <pre>   sox_ng my.wav -n remix 2 trim 20 30 spectrogram

    </pre> the spectrogram shows information only from the second (right) channel of thirty seconds of audio starting from twenty seconds in. To analyze a small portion of the frequency domain, the <b>rate</b> effect may be used, e.g.  <pre>   sox_ng my.wav -n rate 6k spectrogram

    </pre> allows detailed analysis of frequencies up to 3kHz (half the sampling rate) i.e. where the human auditory system is most sensitive. See also the -R option below. With  <pre>   sox_ng my.wav -n trim 0 10 spectrogram -x 600 -y 200 -z 100

    </pre> the given options control the size of the spectrogram's X, Y &amp; Z axes (in this case, the spectrogram area of the produced image will be 600 by 200 pixels in size and the Z axis range will be 100 dB). Note that the produced image includes axes, legends etc. and will be larger than the specified spectrogram size unless the <b>-r</b> option is given: if each spectrogram is <i>x</i> × <i>y</i> and there are <i>c</i> channels, the image will be <i>x</i> + 144 by (<i>y</i> × <i>c</i>) + 78, plus <i>c</i> − 1 if <b>-a</b> was not given, and 20 pixels higher than this if you gave <b>-t</b> <i>Title</i>. A raw spectrogram will be <i>x</i> by <i>y</i> × <i>c</i>. <p>In this example</p>  <pre>   sox_ng -n -n synth 6 tri 10k:14k spectrogram -z 100 -w kaiser

    </pre> an analysis window with high dynamic range is selected to best display the spectrogram of a swept triangular wave. For a similar example, append the following to the `chime' command in the description of the <b>delay</b> effect (above):  <pre>   rate 2k spectrogram -X 200 -Z -10 -w kaiser

    </pre> Options are also available to control the appearance (color set, brightness, contrast etc.) and filename of the spectrogram; e.g. with  <pre>   sox_ng my.wav -n spectrogram -m -l -o print.png

    </pre> a spectrogram is created suitable for printing on a black and white printer. <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-x </b><i>num</i></dt> 
<dd>Change the (maximum) width (X axis) of the spectrogram from its default value of 800 pixels to a given number between 100 and a million. See <b>-X</b> and <b>-d</b>.</dd> 
<dt><b>-X </b><i>num</i></dt> 
<dd>X axis pixels per second; the default is auto-calculated to fit the audio to the X axis size if its duration is known or given with -d, or 100 otherwise. If given without a <b>-x</b> option when the length of the audio is known, this option determines the width of the spectrogram; otherwise, it affects the duration of the spectrogram. <i>num</i> can be from 1 (low time resolution) to 5000 (high time resolution) and need not be an integer. SoX may make a slight adjustment to the given number for processing quantization reasons; if so, SoX reports the actual number used (viewable when the SoX global option <b>-V</b> is in effect).</dd> 
<dt><b>-y </b><i>num</i></dt> 
<dd>Sets the size of the Y axis per channel in pixels; this is the number of frequency `bins' used in the Fourier analysis that produces the spectrogram. By default the Y axis size is chosen automatically, depending on the <b>-Y</b> height and the number of channels, with a minimum of 64.</dd> 
<dt><b>-Y </b><i>num</i></dt> 
<dd>Sets the total height of the spectrogram(s). The default value is 550 pixels and the maximum is a million. If <i>num</i> is not an exact multiple of the number of channels, the actual total height will be a few pixel rows less.</dd> 
<dt><b>-z </b><i>num</i></dt> 
<dd>Z axis (color) range in dB, default 120. This sets the dynamic range of the spectrogram to be -<i>num</i> dBFS to 0 dBFS. <i>Num</i> may range from 20 to 180. Decreasing dynamic range effectively increases the contrast of the spectrogram display and vice versa.</dd> 
<dt><b>-Z </b><i>num</i></dt> 
<dd>Sets the upper limit of the Z axis in dBFS. A negative <i>num</i> effectively increases the brightness of the spectrogram display and vice versa.</dd> 
<dt><b>-n</b></dt> 
<dd>Normalizes the upper limit of the Z axis so that the loudest pixels are shown using the brightest color in the palette - a kind of automatic <b>-Z</b> flag.</dd> 
<dt><b>-q </b><i>num</i></dt> 
<dd>Sets the Z axis quantization, i.e. the number of different colors (or intensities) in which to render Z axis values. A small number (e.g. 4) gives a poster-like effect making it easier to discern magnitude bands of similar level and results in a smaller PNG file. The number given specifies the number of colors to use in the Z axis range; two colors are reserved to represent out-of-range values.</dd> 
<dt><b>-w </b><i>name</i></dt> 
<dd>Select a window function: <b>Hann</b> (the default), <b>Hamming</b>, <b>Bartlett</b>, <b>Rectangular</b>, <b>Kaiser</b> or <b>Dolph</b>. The spectrogram is produced using the Discrete Fourier Transform (DFT) algorithm and a significant parameter of this algorithm is the choice of window function. By default, SoX uses the Hann window, which has good all-round properties for frequency resolution and dynamic range. For better frequency resolution but lower dynamic range, select a Hamming window; for higher dynamic range but poorer frequency resolution, select a Dolph window.</dd> 
<dt><b>-W </b><i>num</i></dt> 
<dd>Window adjustment parameter. This can be used to make small adjustments to the Kaiser and Dolph windows. A positive number (up to ten) increases its dynamic range, a negative number decreases it.</dd> 
<dt><b>-s</b></dt> 
<dd>Allow slack overlapping of DFT windows. This can, in some cases, increase image sharpness and give greater adherence to the <b>-x</b> value but at the expense of a little spectral loss.</dd> 
<dt><b>-m</b></dt> 
<dd>Creates a monochrome spectrogram (the default is color).</dd> 
<dt><b>-h</b></dt> 
<dd>Selects a high-color palette which is less visually pleasing than the default color palette but it may make it easier to differentiate different levels. If this option is used in conjunction with <b>-m</b>, the result is hybrid monochrome/color palette.</dd> 
<dt><b>-p </b><i>num</i></dt> 
<dd>Permute the colors in a color or hybrid palette. The <i>num</i> parameter, from 1 (the default) to 6, selects the permutation.</dd> 
<dt><b>-l</b></dt> 
<dd>Creates a `printer-friendly' spectrogram with a light background (the default has a dark background).</dd> 
<dt><b>-a</b></dt> 
<dd>Suppress the display of the axis lines. This is sometimes useful in helping to discern artefacts at the spectrogram edges.</dd> 
<dt><b>-r</b></dt> 
<dd>Raw spectrogram: suppress the display of axes and legends.</dd> 
<dt><b>-A</b></dt> 
<dd>Selects an alternative, fixed color set. This is provided only for compatibility with spectrograms produced by another package. It should not normally be used as it has some problems, not least, a lack of differentiation at the bottom end which results in masking of low-level artefacts.</dd> 
<dt><b>-t </b><i>text</i></dt> 
<dd>Set the image title, the text to display above the spectrogram. If you need it to be `chorus' or some other effect's name, surround it by spaces inside double quotes.</dd> 
<dt><b>-c </b><i>text</i></dt> 
<dd>Set (or clear) the image comment, the text to display below and to the left of the spectrogram.</dd> 
<dt><b>-o </b><i>file</i></dt> 
<dd>The name of the spectrogram output PNG file, default `spectrogram.png'. If `-' is given, the spectrogram is sent to the `standard output' (stdout).</dd> 
<dt><b>-L</b></dt> 
<dd>Plot the frequency on a logarithmic axis.</dd> 
<dt><b>-R </b><i>L</i>:<i>H</i></dt> 
<dd>Specify the frequency range (from <i>L</i> to <i>H</i>). The frequencies can have an optional suffix  <pre>   sox_ng mymusic.mp3 -n spectrogram -L -R 100:8k

    </pre> By default, the lowest frequency is 0Hz for a linear graph or 1Hz for a logarithmic graph and the highest is the Nyquist frequency.</dd>
</dl> <dl> 
<dt> </dt> 
<dd><b>Advanced Options</b> <br/> In order to process a smaller section of audio without affecting other effects or the output signal (unlike when the <b>trim</b> effect is used), the following options may be used:</dd>
</dl> <dl> 
<dt><b>-d </b><i>duration</i></dt> 
<dd>This option sets the X axis resolution such that audio with the given <i>duration</i> (a time specification) fits the selected (or default) X axis width. It defaults, if the audio length is known, to the audio length minus the start time. For example,  <pre>   sox_ng input.mp3 output.wav -n spectrogram -d 1:00 stats

    </pre> creates a spectrogram showing the first minute of the audio, while the <b>stats</b> effect is applied to the entire audio signal. <p>See <b>-X</b> for an alternative way of setting the X axis resolution.</p> </dd> 
<dt><b>-S </b><i>position(=)</i></dt> 
<dd>Start the spectrogram at the given point in the audio stream. For example  <pre>   sox_ng input.aiff output.wav spectrogram -S 1:00

    </pre> creates a spectrogram showing all but the first minute of the audio (the output file, however, receives the entire audio stream).</dd>
</dl> <dl> 
<dt> </dt> 
<dd>For the ability to perform off-line processing of spectral data, see <b>stat -freq</b>.</dd> 
<dt><b>speed </b><i>factor</i>[<b>c</b>]</dt> 
<dd>Adjust the audio speed (pitch and tempo together). <i>factor</i> is either the ratio of the new speed to the old speed (greater than 1 speeds it up, less than 1 slows it down) or, if the letter <b>c</b> is appended, it's the number of cents (100ths of a semitone) by which the pitch (and tempo) should be adjusted: greater than 0 increases, less than 0 decreases. <p>Technically, the speed effect only changes the sample rate information, leaving the samples themselves untouched. The <b>rate</b> effect is invoked automatically to resample to the output sample rate, using its default quality/speed. For higher quality or higher speed resampling, in addition to the <b>speed</b> effect, specify the <b>rate</b> effect with the desired quality option.</p> <p>See the <b>bend</b>, <b>pitch</b> and <b>tempo</b> effects.</p> </dd> 
<dt><b>speexdsp </b>[<b>-agc</b> [<i>target_level</i>(100)]] [<b>-denoise</b> [<i>max_db</i>(15)]] [<b>-dereverb</b>]</dt> 
<dd>[<b>-fps</b> <i>frames_per_second</i>(20)] [<b>-spf</b> <i>samples_per_frame</i>] <p>Use the Speex DSP library to improve perceived sound quality.</p> <p>If no options are specified, the <b>-agc</b> and <b>-denoise</b> features are enabled.</p> </dd>
</dl> <dl> 
<dt><b>-agc </b>[<i>target_level</i>]</dt> 
<dd>Enable automatic gain control and optionally specify a target volume level from 1 to 100.</dd> 
<dt><b>-denoise </b>[<i>max_db</i>]</dt> 
<dd>Enable noise reduction and optionally specify the maximum attenuation from 1 to 100.</dd> 
<dt><b>-dereverb</b></dt> 
<dd>Enable reverb reduction.</dd> 
<dt><b>-fps </b><i>frames_per_second</i></dt> 
<dd>Specify the number of frames per second from 1-100.</dd> 
<dt><b>-spf </b><i>samples_per_frame</i></dt> 
<dd>Specify the number of samples per frame. The default is derived from the <b>-fps</b> setting so that frames abut but do not overlap.</dd>
</dl> <dl> 
<dt><b>splice </b> [<b>-h</b>|<b>-t</b>|<b>-q</b>] {<i>position(=)</i>[<b>,</b><i>excess</i>[<b>,</b><i>leeway</i>]]}</dt> 
<dd>Splice audio sections together. This effect provides two things over simple audio concatenation: a (usually short) cross-fade is applied at the join and a wave similarity comparison is made to help determine the best place at which to make the join. <p>One of the options <b>-h</b>, <b>-t</b>, or <b>-q</b> may be given to select the fade envelope as half cosine wave (the default), triangular (a.k.a. linear), or quarter cosine wave (e.g. for a cross-fade of correlated audio).</p>  <table> <tr> <td style="text-align: center;"><i> </i></td> <td><i>Audio</i></td> <td><i>Fade level</i></td> <td><i>Transitions</i></td> </tr> <tr> <td style="text-align: center;"><b>-h</b></td> <td>correlated</td> <td>constant gain</td> <td>smooth</td> </tr> <tr> <td style="text-align: center;"><b>-t</b></td> <td>correlated</td> <td>constant gain</td> <td>abrupt</td> </tr> <tr> <td style="text-align: center;"><b>-q</b></td> <td>uncorrelated</td> <td>constant power</td> <td>smooth</td> </tr> </table> <p>To perform a splice, first use the <b>trim</b> effect to select the audio sections to be joined together. As when performing a tape splice, the end of the section to be spliced onto should be trimmed with a small <i>excess</i> (default 0.005 seconds) after the ideal joining point. The beginning of the audio section to splice on should be trimmed with the same <i>excess</i> before the ideal joining point plus an additional <i>leeway</i> (default 0.005 seconds). SoX should then be invoked with the two audio sections as input files and the <b>splice</b> effect given with the position at which to perform the splice - this is length of the first audio section (including the excess).</p> <p>The following diagram uses the tape analogy to illustrate the splice operation. The effect simulates the diagonal cuts and joins the two pieces:</p>  <pre>     length1   excess
   -----------&gt;&lt;---&gt;
   _________   :   :  _________________
            \  :   : :\     `
             \ :   : : \     `
              \:   : :  \     `
               *   : :   * - - *
                \  : :   :\     `
                 \ : :   : \     `
   _______________\: :   :  \_____`____
                     :   :   :     :
                     &lt;---&gt;   &lt;-----&gt;
                     excess  leeway

    </pre> where * indicates the joining points. <p>For example, a long song begins with two verses which start (as determined e.g. by using the <b>play_ng</b> command with the <b>trim</b> (<i>start</i>) effect) at times 0:30.125 and 1:03.432. The following commands cut out the first verse:</p>  <pre>   sox_ng too-long.wav part1.wav trim 0 30.130

    </pre> (5 ms excess, after the first verse starts)  <pre>   sox_ng too-long.wav part2.wav trim 1:03.422

    </pre> (5 ms excess plus 5 ms leeway, before the second verse starts)  <pre>   sox_ng part1.wav part2.wav just-right.wav splice 30.130

    </pre> For another example, the SoX command  <pre>   play_ng &quot;|sox_ng -n -p synth 1 sin %1&quot; &quot;|sox_ng -n -p synth 1 sin %3&quot;

    </pre> generates and plays two notes, but there is a nasty click at the transition; the click can be removed by splicing instead of concatenating the audio, i.e. by appending <b>splice 1</b> to the command. Clicks at the beginning and end of the audio can be removed by <i>preceding</i> the splice effect with <b>fade q .01 2 .01</b>. <p>Provided your arithmetic is good enough, multiple splices can be performed with a single <b>splice</b> invocation. For example, with a Bourne shell script `acpo':</p>  <pre>   #! /bin/sh
   # Audio Copy and Paste Over
   # acpo infile copy-start copy-stop paste-over-start outfile
   # No chained time specifications allowed for the parameters
   # (i.e. such that contain +/-).
   e=0.005                      # Using default excess
   l=$e                         # and leeway.
   sox_ng &quot;$1&quot; piece.wav trim $2-$e-$l =$3+$e
   sox_ng &quot;$1&quot; part1.wav trim 0 $4+$e
   sox_ng &quot;$1&quot; part2.wav trim $4+$3-$2-$e-$l
   sox_ng part1.wav piece.wav part2.wav &quot;$5&quot; \
      splice $4+$e +$3-$2+$e+$l+$e

    </pre> two splices are used to `copy and paste' audio. <p>It is also possible to use this effect to perform general cross-fades, e.g. to join two songs. In this case, <i>excess</i> would typically be a number of seconds, the <b>-q</b> option would typically be given to select an `equal power' cross-fade and <i>leeway</i> should be zero (which is the default if <b>-q</b> is given). For example, if f1.wav and f2.wav are audio files to be cross-faded, then</p>  <pre>   sox_ng f1.wav f2.wav out.wav splice -q $(soxi_ng -D f1.wav),3

    </pre> cross-fades the files where the point of equal loudness is 3 seconds before the end of f1.wav, i.e. the total length of the cross-fade is 2 × 3 = 6 seconds ($(...) is POSIX shell notation that is replaced by the output of the enclosed command).</dd> 
<dt><b>stat</b> [<b>-s </b><i>scale</i>] [<b>-rms</b>] [<b>-freq</b>] [<b>-v</b>] [<b>-d</b>] [<b>-a</b>] [<b>-h</b>]</dt> 
<dd>Display time and frequency domain statistical information about the audio. Audio is passed unmodified through the SoX processing chain. <p>The information is output to the `standard error' (stderr) stream and is calculated (where <i>n</i> is the duration of the audio in samples, <i>c</i> is the number of audio channels, <i>r</i> is the audio sample rate and <i>xk</i> represents the value (in the range -1 to +1) of each successive sample in the audio), as follows:</p>  <table> <tr> <td><i>Samples read</i></td> <td><i>n</i>×<i>c</i></td> </tr> <tr> <td><i>Length (seconds)</i></td> <td><i>n</i>÷<i>r</i></td> </tr> <tr> <td><i>Scaled by</i></td> <td>See <b>-s</b> below.</td> </tr> <tr> <td><i>Maximum amplitude</i></td> <td>max(<i>xk</i>) The maximum sample value in the audio; usually this will be a positive number.</td> </tr> <tr> <td><i>Minimum amplitude</i></td> <td>min(<i>xk</i>) The minimum sample value in the audio; usually this will be a negative number.</td> </tr> <tr> <td><i>Midline amplitude</i></td> <td>½min(<i>xk</i>)+½max(<i>xk</i>)</td> </tr> <tr> <td><i>Mean norm</i></td> <td>¹/nΣ│<i>xk</i>│ The average of the absolute value of each sample in the audio.</td> </tr> <tr> <td><i>Mean amplitude</i></td> <td>¹/nΣ<i>xk</i> The average of each sample in the audio. If this figure is non-zero, then it indicates the presence of a DC offset which could be removed using the <b>dcshift</b> effect.</td> </tr> <tr> <td><i>RMS amplitude</i></td> <td>√(¹/nΣ<i>xk</i>²) The level of a DC signal that would have the same power as the audio's average power.</td> </tr> <tr> <td><i>Maximum delta</i></td> <td>max(│<i>xk</i>-<i>xk-1</i>│)</td> </tr> <tr> <td><i>Minimum delta</i></td> <td>min(│<i>xk</i>-<i>xk-1</i>│)</td> </tr> <tr> <td><i>Mean delta</i></td> <td>¹/n-1Σ│<i>xk</i>-<i>xk-1</i>│</td> </tr> <tr> <td><i>RMS delta</i></td> <td>√(¹/n-1Σ(<i>xk</i>-<i>xk-1</i>)²)</td> </tr> <tr> <td><i>EBUR128 Momentary</i></td> <td>The maximum momentary loudness over 400ms</td> </tr> <tr> <td><i>EBUR128 Short Term</i></td> <td>The maximum short term loudness over 3 seconds</td> </tr> <tr> <td><i>EBUR128 Integrated</i></td> <td>The integrated loudness over the whole file</td> </tr> <tr> <td><i>EBUR128 True Peak</i></td> <td>The maximum of the True Peak of each channel</td> </tr> <tr> <td><i>Rough frequency</i></td> <td>In Hz.</td> </tr> <tr> <td><i>Volume Adjustment</i></td> <td>The parameter to the <b>vol</b> effect which would make the audio as loud as possible without clipping. See the discussion on <b>Clipping</b> above for reasons why it is rarely a good idea actually to do this.</td> </tr> </table> <p>Note that the delta measurements are not applicable to multichannel audio and EBU R 128 (=ITU-R BS.1770) measurements are in Loudness Units referenced to Full Scale (LUFS),</p> <p>The <b>-s</b> option can be used to scale the input data by a given factor. The default value of <i>scale</i> is 2147483647 (the maximum value of a 32-bit signed integer) as internal effects always work with those. A lower value means that a different sample value should be considered as the full-scale amplitude.</p> <p>The <b>-rms</b> option converts all average values to `root mean square' format.</p> <p>The <b>-freq</b> option outputs the input's power spectrum (a 4096-point DFT) instead of the statistics listed above. This should only be used with a single-channel audio file.</p> <p>The <b>-v</b> option displays only the `Volume Adjustment' value.</p> <p>The <b>-d</b> option displays a hex dump of the 32-bit signed PCM data audio in SoX's internal buffer. This is mainly used to help track down endian problems that sometimes occur in cross-platform versions of SoX.</p> <p>The <b>-a</b> option outputs the average power spectrum instead of the power spectrum for each 4096-point DFT.</p> <p>The <b>-h</b> option uses the &quot;histogram algorithm&quot; to calculate the integrated EBU R-128 loudness, which requires less memory but is less accurate.</p> <p>The <b>-j</b> option outputs the statistics in JSON format, e.g.:</p>  <pre>{
  &quot;samples_read&quot;: 22699008,
  &quot;length&quot;: 236.448,
  &quot;scaled_by&quot;: 2.14748e+09,
  &quot;maximum_amplitude&quot;: 0.818604,
  &quot;minimum_amplitude&quot;: -0.532471,
  &quot;midline_amplitude&quot;: 0.143066,
  &quot;mean_norm&quot;: 0.0352694,
  &quot;mean_amplitude&quot;: 0.00180676,
  &quot;rms_amplitude&quot;: 0.056726,
  &quot;maximum_delta&quot;: 0.367126,
  &quot;minimum_delta&quot;: 0,
  &quot;mean_delta&quot;: 0.0177341,
  &quot;rms_delta&quot;: 0.0268538,
  &quot;rough_frequency&quot;: 3616,
  &quot;volume_adjustment&quot;: 1.22159
}

    </pre> If <b>-rms</b> was given, &quot;scaled_by&quot; will be &quot;scaled_by_rms&quot; and if <b>-e</b> was given, you also get  <pre>  &quot;ebur128_momentary&quot;: -30.3408,
  &quot;ebur128_short_term&quot;: -35.4501,
  &quot;ebur128_integrated&quot;: -21.3583,

    </pre> Some fields may be absent if their values are incalculable (EBUR128 figures) or would be infinite (like the RMS of silence). <p>As JSON uses scientific notation, it can shows the values of very small numbers that the usual output shows as zero.</p> <p>The most common use of <b>stat</b> is to measure the characteristics of a single audio file, for which the syntax is:</p>  <pre>   sox_ng file.wav -n stat

    </pre> where <b>-n</b> means &quot;No audio output is required.&quot;</dd> 
<dt><b>stats</b> [<b>-b </b><i>bits</i>|<b>-x </b><i>bits</i>|<b>-s </b><i>scale</i>] [<b>-w </b><i>time</i>] [<b>-j</b>]</dt> 
<dd>Display time domain statistical information about the audio channels; audio is passed unmodified through the SoX processing chain. Statistics are calculated and displayed for each audio channel and, where applicable, an overall figure is also given. <p>For example, for a typical well-mastered stereo music file:</p>  <pre>                Overall     Left      Right
   DC offset   0.000803 -0.000391  0.000803
   Min level  -0.750977 -0.750977 -0.653412
   Max level   0.708801  0.708801  0.653534
   Pk lev dB      -2.49     -2.49     -3.69
   RMS lev dB    -19.41    -19.13    -19.71
   RMS Pk dB     -13.82    -13.82    -14.38
   RMS Tr dB     -85.25    -85.25    -82.66
   Crest factor       -      6.79      6.32
   Flat factor     0.00      0.00      0.00
   Pk count           2         2         2
   Bit-depth      16/16     16/16     16/16
   Num samples    7.72M
   Length s     174.973
   Scale max   1.000000
   Window s       0.050

    </pre> <i>DC offset</i>, <i>Min level</i>, and <i>Max level</i> are shown, by default, in the range ±1. If the <b>-b</b> (bits) options is given, these three measurements are scaled to a signed integer with the given number of bits from 2 to 32. For example, for 16 bits, the scale would be -32768 to +32767. The <b>-x</b> option behaves the same way as <b>-b</b> except that the signed integer values are displayed in hexadecimal. The <b>-s</b> option scales the three measurements by a given floating point number. <p><i>Pk lev dB</i> and <i>RMS lev dB</i> are the standard peak and RMS levels measured in dBFS. <i>RMS Pk dB</i> and <i>RMS Tr dB</i> are peak and trough values of the RMS level measured over a short window (default: 50ms). That can be changed with the <b>-w</b> option in seconds from 0.01 to 10.</p> <p><i>Crest factor</i> is the ratio of peak to RMS level (note: not in dB).</p> <p><i>Flat factor</i> is a measure of the flatness (i.e. consecutive samples with the same value) of the signal at its peak levels (i.e. either <i>Min level</i> or <i>Max level</i>).</p> <p><i>Pk count</i> is the number of occasions (not the number of samples) that the signal attained either <i>Min level</i>, or <i>Max level</i>. The primary goal of the Peak Count value is to answer the question &quot;has this audio been clipped?&quot;, quite possibly as a result of the frowned-upon-by-some but common practice of 'brick wall limiting' in modern mastering. The closer the &quot;Peak Count&quot; is to 1, the higher the confidence that the audio has not been clipped.</p> <p>The right-hand <i>Bit-depth</i> figure is the standard definition of bit-depth, i.e. that all bits other than this number of the most significant bits are always zero. The left-hand figure is the number of bits at the least significant end of those most significant bits that would be sufficient to represent all sample values accurately (including the sign bit).</p> <p>In mathematical terms, the right-hand figure is the ordinal, counting from the most significant bit, of the least significant bit that is set to one in at least one sample. The left-hand figure is the ordinal, counting from the least significant repeated sign bit across all samples, of the least significant bit that is set to one in at least one sample.</p> <p>Bit-depths are not intended to be properties of the signal per se but properties of its 2's-complement PCM encoding.</p> <p>The primary use case of bit-depth measurement concerns manipulation of PCM audio by simple bit shifting, to answer questions such as: &quot;Is it likely that this 24-bit PCM file was created by simply converting a 16-bit PCM file to 24-bit?&quot; or &quot;Can I losslessly shift all the samples in this PCM audio file m-bits left or n-bits right?&quot;</p> <p>For multichannel audio, an overall figure for each of the above measurements is given and derived from the channel figures as follows: <i>DC offset</i>: maximum magnitude; <i>Max level</i>, <i>Pk lev dB</i>, <i>RMS Pk dB</i>, <i>Bit-depth</i>: maximum; <i>Min level</i>, <i>RMS Tr dB</i>: minimum; <i>RMS lev dB</i>, <i>Flat factor</i>, <i>Pk count</i>: average; <i>Crest factor</i>: not applicable.</p> <p><i>Length s</i> is the duration in seconds of the audio and, unlike <b>stat</b>, <i>Num samples</i> is equal to the sample rate multiplied by <i>Length</i>. <i>Scale max</i> is the scaling applied to the first three measurements; specifically, it is the maximum value that could apply to <i>Max level</i>. <i>Window s</i> is the length of the window used for the peak and trough RMS measurements.</p> <p>The <b>-j</b> option outputs JSON with three fields:</p> </dd>
</dl> <dl> 
<dt>&quot;channel_count&quot;</dt> 
<dd>An integer.</dd> 
<dt>&quot;overall&quot;</dt> 
<dd>An object with a member for each row of the first column of the usual output, which are all numbers except for &quot;bit_depth&quot;, which is an array of two numbers.</dd> 
<dt>&quot;channels&quot;</dt> 
<dd>An array of objects with the per-channel values.</dd>
</dl><p>To know the overall and the channels' member names, have a look at the output.</p><p>Like <b>stat</b>, the usual way to measure the characteristics of a single audio file is:</p>

<pre>   sox_ng file.wav -n stats

</pre>
<dl> 
<dt><b>stretch [</b><i>factor</i> [<i>window </i>[<i>fade </i>[<i>shift </i>[<i>fading</i>]]]]]</dt> 
<dd>Change the audio duration but not its pitch by cross-fading between short windows of samples. This effect is broadly equivalent to the <b>tempo</b> effect with <i>factor</i> inverted and <i>search</i> set to zero so, in general, its results are comparatively poor; it is retained as it can sometimes outperform <b>tempo</b> for small <i>factor</i>s. <p><i>factor</i> determines the change in length: &gt;1 lengthens and &lt;1 shortens. By default, it is 1 (no change)</p> <p><i>window</i> is the length of the cross-fading window in milliseconds with a default of 20.</p> <p>The <i>fade</i> option chooses the type of crossfading: <b>linear</b> and <b>half-cosine</b> give equal-gain crossfading and cannot clip; <b>sqrt</b> and <b>quarter-cosine</b> give two kinds of equal-power crossfading.</p> <p>The <i>shift</i> ratio can be from 0 to 1 and its default depends on the stretch factor: 1 when speeding up, 0.8 when slowing down.</p> <p>The <i>fading</i> ratio, from 0 to 0.5, seems to be how much of each window is cross-faded with the adjacent ones. The default value depends on <i>factor</i> and <i>shift</i>: 1.0 − (<i>factor</i> × <i>shift</i>) if speeding up, 1.0 − <i>shift</i> if slowing down, with a maximum of 0.5.</p> <p>The duration of <b>stretch</b>'s output is slightly longer than the duration of the input multiplied by <i>factor</i> as it has to empty the delay line it uses; <b>tempo</b> is more precise.</p> </dd> 
<dt><b>swap</b></dt> 
<dd>Swap stereo channels. If the input is not stereo, pairs of channels are swapped and a possible odd last channel is passed through. E.g., for seven channels, the output order will be 2, 1, 4, 3, 6, 5, 7. <p>See <b>remix</b> for an effect that allows arbitrary channel selection, ordering and mixing.</p> </dd> 
<dt><b>synth</b> [<b>-j </b><i>key</i>] [<b>-n</b>] [<i>length</i> [<i>offset</i> [<i>phase</i> [<i>p1</i> [<i>p2</i> [<i>p3</i>]]]]]]</dt> 
<dd>{<i>type</i> [<i>combine</i> [<i>fixed</i>[<b>,</b><i>extra</i>[<b>,</b><i>mix</i>]]]] [<i>freq</i>[<b>:</b>|<b>+</b>|<b>/</b>|<b>-</b><i>freq2</i>] [<i>offset</i> [<i>phase</i> [<i>p1</i> [<i>p2</i> [<i>p3</i>]]]]]]} <p><b>synth</b> generates fixed or swept frequency audio tones with various wave shapes and wide-band noise of various colors. Multiple synth effects can be cascaded to produce more complex waveforms and at each stage it is possible to choose whether the generated waveform is mixed with or modulated onto the output of the previous stage, and the audio for each channel in a multichannel audio file can be synthesized independently.</p> <p>It generates audio at maximum volume (0dBFS), which means that there is a high chance of clipping so, in many cases, you will want to follow it with the <b>gain</b> effect to prevent this from happening. (See <b>Clipping</b> above.)</p> <p>Though this effect is used to generate audio, an input file must still be given, the characteristics of which are used to set the synthesized audio length, the number of channels and the sampling rate. However, since the input file's audio is not normally needed, a `null file' (with the special input filename <b>-n</b>) is often given instead and the length specified as a parameter to <b>synth</b> or by some other effect that has an associated length.</p> <p>By default, the tuning used with note notations is equal temperament; the <b>-j</b> <i>key</i> option selects just intonation, where <i>key</i> is a whole number of semitones relative to A (so for example, -9 or 3 selects the key of C) or a note in scientific notation. ,SP By default, the <b>synth</b> effect incorporates the functionality of <b>gain -h</b> (see the <b>gain</b> effect for details); <b>synth</b>'s <b>-n</b> option may be given to disable this behaviour.</p> <p><i>length</i> is the length of audio to synthesize. A value of 0 indicated to use the input length, which is also the default. Note that, if the input is <b>-n</b> and the <i>length</i> is 0 or absent, it continues generating audio until it is stopped in some other way.</p> <p><i>type</i> is one of</p> </dd>
</dl> <dl> 
<dt><b>sine</b></dt> 
<dd>A sinusoidal wave is the default type and ignores all the <i>p</i> parameters.</dd> 
<dt><b>square</b></dt> 
<dd>A square wave. <i>p1</i> sets the percentage of each cycle that is `on' with a default of 50.  <pre>  |_______        | +1
  |       |       |
  |_______|_______|  0
  |       |       |
  |       |_______| -1
  |               |
  0       p1      1

    </pre> </dd> 
<dt><b>triangle</b></dt> 
<dd><i>p1</i> sets the percentage of each cycle that is `rising' with a default of 50.  <pre>  |    .    | +1
  |   / \   |
  |__/___\__|  0
  | /     \ |
  |/       \| -1
  |         |
  0    p1   1

    </pre> </dd> 
<dt><b>sawtooth</b></dt> 
<dd>A sawtooth wave. With a <i>phase</i> of 0 it starts at -1 and rises to 1, and of 10 it starts at -0.9. The offset makes no difference.  <pre>  |    /| +1
  |   / |
  |__/__|  0
  | /   |
  |/    | -1
  0     1

    </pre> </dd> 
<dt><b>trapezium</b></dt> 
<dd>The trapezoidal wave starts at -1, rises linearly to 1, stays there, falls linearly to -1, stays there and repeats. <i>p1</i> sets the percentage of the cycle in which the wave is rising with a default of 10, <i>p2</i> sets the percentage through each cycle at which falling begins with a default of 50 and <i>p3</i> sets the percentage through each cycle at which falling ends with a default of 60.  <pre>  |    ______             |+1
  |   /      \            |
  |__/________\___________| 0
  | /          \          |
  |/            \_________|-1
  |                       |
  0   p1    p2   p3       1

    </pre> </dd> 
<dt><b>exp</b></dt> 
<dd>The exponential wave rises from -1 to 1 where it peaks and immediately begins an exponential fall. <i>p1</i> sets the position of the maximum with a default of 50. <i>p2</i> sets the minimum amplitude in multiples of 2dB down from the maximum with a default of 50 (100dB); values below 50 raise the shoulders of the wave and values above 50 lower the shoulders, increasing the pointedness of the spike.  <pre>  |                           | +1
  |            /\             |
  |          _'  `_           | 0
  |        _-      -_         |
  |____---'          `---____ | f(p2)
  |                           |
  0             p1             1

    </pre> </dd> 
<dt><b>whitenoise</b></dt> 
<dd>Random noise with equal power at every frequency. All noise generators ignore the <i>frequency</i> and <i>phase</i> parameters but if a DC offset is given, the signal's amplitude is automatically adjusted to prevent clipping so, for noise in the range 0 to 1, an offset of 0.5 would give a signal ranging from 0.0 to 1.0 and -0.9 from -1.0 to -0.8 <p><b>noise</b> is a handy alias for <b>whitenoise</b></p> </dd> 
<dt><b>tpdfnoise</b></dt> 
<dd>Noise with a Triangular Probability Density Function.</dd> 
<dt><b>pinknoise</b></dt> 
<dd>Random noise with the power at each frequency inversely proportional to the frequency.</dd> 
<dt><b>brownnoise</b></dt> 
<dd>Random noise with the power at each frequency inversely proportional to the frequency squared.</dd> 
<dt><b>pluck</b></dt> 
<dd>A plucked string simulation in which an array of sample values representing a taut string is set in motion with a burst of noise and decayed over time. <p>A plucked note's <i>frequency</i> can be from 27.5 to 4220Hz and the sampling rate must be between 44100 and 48000Hz.</p> <p>If a DC <i>offset</i> is used, the amplitude is automatically adjusted to prevent clipping.</p> <p><i>p1</i> affects the sustain with a default of 40 (2dB per second); higher values give a slower decay and lower values a faster one.</p> <p><i>p2</i> and <i>p3</i> are tone controls for the initial excitation, with default values of 20 and 90 and a special case when <i>p3</i> is exactly 100. If the <i>phase</i> is non-zero, it uses a different kind of random numbers.</p> </dd>
</dl> <dl> 
<dt> </dt> 
<dd>If the <i>offset</i>, <i>phase</i> and <i>p</i> parameters are given before the first <i>type</i>, they set the default values for all the following stages. <p><i>combine</i> is one of</p> </dd>
</dl> <dl> 
<dt><b>create</b></dt> 
<dd>Puts each stage's output in a new output channel and is the default:</dd> 
<dt><b>mix</b></dt> 
<dd>Mixes the generated audio 50:50 with the input signal.</dd> 
<dt><b>amod</b></dt> 
<dd>Amplitude-modulates (multiplies) the input signal by the synthesized one considered as a value from 0 (for the most negative value) to 1 (for the most positive value).</dd> 
<dt><b>fmod</b></dt> 
<dd>Multiplies the input signal with the synthesized one (ring modulation).</dd> 
<dt><b>vdelay</b></dt> 
<dd>Mixes the input signal with a delayed version of it using the synthesized signal to modulate the depth of the delay. The following three-part option <i>fixed</i>[,<i>extra</i>[,<i>mix</i>]] specifies the fixed and additional parts of the delay in milliseconds and what percentage of the output consists of the delayed signal from 0 for all input signal to 100 for all delayed signal with a default of 50 (half and half). <p>The synthesized signal's value from -1 to +1 varies the delay from <i>fixed</i> seconds to <i>fixed</i> + (0 to <i>extra</i>) seconds.</p> <p>It interpolates linearly between the input samples and can be used to make precision phaser, flanger and chorus-like effects, vibrato and frequency modulation (FM) synthesis (actually phase modulation, as used in the Yamaha DX7).</p> <p>A chorus-like effect:</p>  <pre>   sox_ng solo.au -d synth sine vdelay 50,2,50 .25 0 75

    </pre> A flanger:  <pre>   sox_ng solo.au -d synth triangle vdelay 0,2,41.52 0.5 0 0

    </pre> </dd>
</dl> <dl> 
<dt> </dt> 
<dd><i>freq</i> and <i>freq2</i> are the frequencies at the beginning and end of the synthesis and the default frequency is 440Hz. <p>If <i>freq2</i> is given, <i>length</i> must also have been given and the generated tone is swept between the given frequencies. The two given frequencies must be separated by one of the characters `:', `+', `/' and `-', which specify the sweep function as follows:</p> </dd>
</dl> <dl> 
<dt><b>:</b></dt> 
<dd>Linear: the tone changes by a fixed number of hertz per second.</dd> 
<dt><b>+</b></dt> 
<dd>Square: a second-order function is used to change the tone.</dd> 
<dt><b>/</b></dt> 
<dd>Exponential: the tone changes by a fixed number of semitones per second.</dd> 
<dt><b>-</b></dt> 
<dd>Exponential: as `/', but the initial phase is always zero, and with stepped (less smooth) frequency changes.</dd>
</dl> <dl> 
<dt> </dt> 
<dd>The frequency or frequency range is not used for the noise types. <p><i>offset</i> is the bias (DC offset) of the signal in percent; default=0.</p> <p><i>phase</i> is the phase shift as a percentage of 1 cycle with a default of 0 (not used for noise).</p> <p>For example, the following produces a 3-second 48kHz audio file containing a sine wave swept from 300 to 3300Hz:</p>  <pre>   sox_ng -n output.wav synth 3 sine 300-3300

    </pre> Multiple channels can be synthesized by specifying the set of parameters shown between curly braces multiple times; the following puts the swept tone in the left channel and brown noise in the right:  <pre>   sox_ng -n output.wav synth 3 sine 300-3300 brownnoise

    </pre> The following example shows how two synth effects can be cascaded to create a more complex waveform:  <pre>   play_ng -n synth 0.5 sine 200-500 synth 0.5 sine fmod 700-100

    </pre> The following could be used to help tune a guitar:  <pre>   for n in E2 A2 D3 G3 B3 E4; do
	play_ng -n synth 4 pluck $n repeat 2; done

    </pre> </dd> 
<dt><b>tempo </b>[<b>-q</b>] [<b>-m</b>|<b>-s</b>|<b>-l</b>] <i>factor</i> [<i>segment</i>(82) [<i>search</i>(14.68) [<i>overlap</i>(12)]]]</dt> 
<dd>Change the audio playback speed but not its pitch. This effect uses the WSOLA (Waveform Similarity OverLap and Add) algorithm. The audio is chopped up into segments which are then shifted in the time domain and overlapped (cross-faded) at points where their waveforms are most similar as determined by the measurement of `least squares'. <p>By default, linear searches are used to find the best overlapping points. If the optional <b>-q</b> parameter is given, tree searches are used instead. This makes the effect work more quickly, but the result may not sound as good. However, if you must improve the processing speed, this generally reduces the sound quality less than reducing the <i>search</i> or <i>overlap</i> values.</p> <p>The <b>-m</b> option is used to optimize the default values of <i>segment</i>, <i>search</i> and <i>overlap</i> for music processing.</p> <p>The <b>-s</b> option is used to optimize default values of <i>segment</i>, <i>search</i> and <i>overlap</i> for speech processing.</p> <p>The <b>-l</b> option is used to optimize default values of <i>segment</i>, <i>search</i> and <i>overlap</i> for `linear' processing that tends to cause more noticeable distortion but may be useful when <i>factor</i> is close to 1.</p> <p>If <b>-m</b>, <b>-s</b> or <b>-l</b> is specified, the default value of <i>segment</i> is based on <i>factor</i>, while default <i>search</i> and <i>overlap</i> values are based on <i>segment</i>. Any values you provide override these default values.</p> <p><i>factor</i> gives the ratio of new tempo to the old tempo, so 1.1 speeds the tempo up by 10% and 0.9 slows it down by 10%.</p> <p>The optional <i>segment</i> parameter selects the algorithm's segment size in milliseconds. If no other flags are specified, the default value is 82, which is suited to small changes in the tempo of music. For larger changes (e.g. a factor of 2), 41 may give a better result. The <b>-m</b>, <b>-s</b>, and <b>-l</b> flags cause <i>segment</i>'s default value to be adjusted automatically based on <i>factor</i>.</p> <p>The optional <i>search</i> parameter gives the audio length in milliseconds over which the algorithm searches for overlapping points. If no other flags are specified, the default value is 14.68. Larger values use more processing time and may or may not produce better results. A practical maximum is half the value of <i>segment</i>. Search can be reduced to cut processing time at the risk of degrading output quality. The <b>-m</b>, <b>-s</b> and <b>-l</b> flags cause the search default to be adjusted automatically based on <i>segment</i>.</p> <p>The optional <i>overlap</i> parameter gives the segment overlap length in milliseconds. Its default value is 12 but the <b>-m</b>, <b>-s</b> and <b>-l</b> flags automatically adjust it based on the segment size. Increasing <i>overlap</i> increases processing time but may increase quality. A practical maximum for <i>overlap</i> is a little less then <i>search</i>.</p> <p>See <b>speed</b> for an effect that changes tempo and pitch together, <b>pitch</b> and <b>bend</b> for effects that change pitch only and <b>stretch</b> for an effect that changes the tempo using a different algorithm.</p> </dd> 
<dt><b>treble </b><i>gain</i> [<i>frequency</i> [<i>width</i>[<b>s</b>|<b>h</b>|<b>k</b>|<b>o</b>|<b>q</b>]]]</dt> 
<dd>Apply a treble tone control effect. See the description of the <b>bass</b> effect for details.</dd> 
<dt><b>tremolo </b><i>speed</i> [<i>depth</i>]</dt> 
<dd>Apply a tremolo (low frequency sinusoidal amplitude modulation) effect to the audio. The frequency of the tremolo in Hz is given by <i>speed</i> and its <i>depth</i> is a percentage with a default of 40.</dd> 
<dt><b>trim</b> {<i>position(+)</i>}</dt> 
<dd>Cuts out portions of the audio. Any number of <i>position</i>s may be given; audio is not sent to the output until the first <i>position</i> is reached. The effect then alternates between copying and discarding audio at each <i>position</i>. Using a value of 0 for the first <i>position</i> parameter allows copying from the beginning of the audio. <p>For example,</p>  <pre>   sox_ng in.au out.au trim 0 10

    </pre> copies the first ten seconds, while  <pre>   play_ng in.au trim 12:34 =15:00 -2:00

    </pre> and  <pre>   play_ng in.au trim 12:34 2:26 -2:00

    </pre> both play from 12 minutes 34 seconds into the audio up to 15 minutes in (i.e. 2 minutes and 26 seconds long) then resume playing two minutes before the end.</dd> 
<dt><b>upsample</b> [<i>factor(2)</i>]</dt> 
<dd>Upsample the signal by an integer factor: <i>factor</i>-1 zero-valued samples are inserted between each pair of input samples. As a result, the original spectrum is replicated into the new frequency space and attenuated. This attenuation can be compensated for by adding <b>vol </b><i>factor</i>. The <b>upsample</b> effect is typically used in combination with filtering effects. <p>For a general resampling effect with antialiasing, see <b>rate</b>. See <b>downsample</b>.</p> </dd> 
<dt><b>vad </b>[<i>options</i>]</dt> 
<dd>The Voice Activity Detector attempts to trim silence and quiet background sounds from the ends of (fairly high resolution i.e. 16-bit, 44-48kHz) recordings of speech. The algorithm currently uses a simple cepstral power measurement to detect voice, so may be fooled by other things, especially music. The effect can trim only from the front of the audio, so in order to trim from the back, the <b>reverse</b> effect must also be used. E.g.  <pre>   play_ng speech.wav norm vad

    </pre> to trim from the front,  <pre>   play_ng speech.wav norm reverse vad reverse

    </pre> to trim from the back and  <pre>   play_ng speech.wav norm vad reverse vad reverse

    </pre> to trim from both ends. The use of the <b>norm</b> effect is recommended, but remember that neither <b>reverse</b> nor <b>norm</b> is suitable for use with streamed audio.</dd> 
<dt> </dt> 
<dd><b>Options</b> <br/> Default values are shown in parentheses, the allowed range in square brackets.</dd>
</dl> <dl> 
<dt><b>-t </b><i>num</i> (7) [0 - 20]</dt> 
<dd>The measurement level used to trigger activity detection. This might need to be changed depending on the noise level, signal level and other characteristics of the input audio.</dd> 
<dt><b>-T </b><i>num</i> (0.25) [0.01 - 1]</dt> 
<dd>The time constant (in seconds) used to help ignore short bursts of sound.</dd> 
<dt><b>-s </b><i>num</i> (1) [0.1 - 4]</dt> 
<dd>The amount of audio (in seconds) to search for quieter/shorter bursts of audio to include prior to the detected trigger point.</dd> 
<dt><b>-g </b><i>num</i> (0.25) [0.1 - 1]</dt> 
<dd>Allowed gap (in seconds) between quieter/shorter bursts of audio to include prior to the detected trigger point.</dd> 
<dt><b>-p </b><i>num</i> (0) [0 - 4]</dt> 
<dd>The amount of audio (in seconds) to preserve before the trigger point and any found quieter/shorter bursts.</dd>
</dl> <dl> 
<dt> </dt> 
<dd><b>Advanced Options</b> <br/> These allow fine tuning of the algorithm's internal parameters.</dd>
</dl> <dl> 
<dt><b>-b </b><i>num</i> (0.35) [0.1 - 10]</dt> 
<dd>The algorithm uses adaptive noise estimation/reduction in order to detect the start of the wanted audio. This option sets the time in seconds for the initial noise estimate.</dd> 
<dt><b>-N </b><i>num</i> (0.1) [0.1 - 10]</dt> 
<dd>Time constant used by the adaptive noise estimator when the noise level is increasing.</dd> 
<dt><b>-n </b><i>num</i> (0.01) [0.001 - 0.1]</dt> 
<dd>Time constant used by the adaptive noise estimator when the noise level is decreasing.</dd> 
<dt><b>-r </b><i>num</i> (1.35) [0 - 2]</dt> 
<dd>Amount of noise reduction to use in the detection algorithm.</dd> 
<dt><b>-f </b><i>num</i> (20) [5 - 50]</dt> 
<dd>Frequency of the algorithm's processing/measurements.</dd> 
<dt><b>-m </b><i>num</i> (0.1) [0.01 - 1]</dt> 
<dd>Measurement duration. By default, it is twice the measurement period; i.e. with 50% overlap, but if you set <b>-f</b>, you also need to change <b>-m</b> to 2 divided by its value to keep a 50% overlap.</dd> 
<dt><b>-M </b><i>num</i> (0.4) [0-1 - 1]</dt> 
<dd>Time constant used to smooth spectral measurements.</dd> 
<dt><b>-h </b><i>freq</i> (50) [10 -]</dt> 
<dd>`Brick-wall' frequency of the high-pass filter applied at the detector algorithm's input.</dd> 
<dt><b>-l </b><i>freq</i> (6000) [1000 -]</dt> 
<dd>`Brick-wall' frequency of the low-pass filter applied at the detector algorithm's input.</dd> 
<dt><b>-H </b><i>freq</i> (150) [10 -]</dt> 
<dd>`Brick-wall' frequency of the high-pass lifter used in the detector algorithm.</dd> 
<dt><b>-L </b><i>freq</i> (2000) [1000 -]</dt> 
<dd>`Brick-wall' frequency of the low-pass lifter used in the detector algorithm.</dd>
</dl> <dl> 
<dt> </dt> 
<dd>See the <b>silence</b> effect.</dd> 
<dt><b>vol </b><i>gain</i> [<i>type</i> [<i>limiter-gain</i>]]</dt> 
<dd>Apply amplification or attenuation to the audio signal. Unlike <b>-v</b>, which is used for balancing multiple input files as they enter the SoX effects processing chain, <b>vol</b> is an effect like any other so can be applied anywhere in the processing chain and several times if necessary. <p>The amount to change the volume is given by <i>gain</i> which is interpreted, according to the given <i>type</i>, as follows: if <i>type</i> is <b>amplitude</b> (or is omitted), <i>gain</i> is an amplitude ratio (voltage or linear), if <b>power</b>, a power ratio (wattage or voltage squared) and if <b>dB</b>, a power change in dB.</p> <p>When <i>type</i> is <b>amplitude</b> or <b>power</b>, a <i>gain</i> of 1 leaves the volume unchanged, less than 1 decreases it, and greater than 1 increases it; a negative <i>gain</i> inverts the audio signal in addition to adjusting its volume.</p> <p>When <i>type</i> is <b>dB</b>, a <i>gain</i> of 0 leaves the volume unchanged, less than 0 decreases it and greater than 0 increases it.</p> <p>See [4] for a detailed discussion on electrical (and hence audio signal) voltage and power ratios.</p> <p>Beware of <b>Clipping</b> when the increasing the volume.</p> <p>The <i>gain</i> and the <i>type</i> parameters can be concatenated if desired, e.g. <b>vol 10dB</b>.</p> <p>An optional <i>limiter-gain</i> value can be specified and should be a value much less than 1 (e.g. 0.05 or 0.02) and is used only on peaks to prevent clipping. Not specifying this parameter causes no limiter to be used. In verbose mode, this effect displays the percentage of the audio that needed to be limited.</p> <p>See <b>gain</b> for a volume-changing effect with different capabilities and <b>compand</b> for a dynamic range compression/expansion/limiting effect.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>SoX reacts to the following environment variables. To set them on Unix with most shells, use, for example:</p>

<pre>   AUDIODRIVER=oss
   export AUDIODRIVER
   play_ng ...

</pre><p>with Unix csh:</p>
<pre>   setenv AUDIODRIVER oss

</pre><p>or, on Microsoft Windows:</p>
<pre>   set AUDIODRIVER=waveaudio

</pre><p>MS-Windows GUI: via Control Panel : System : Advanced : Environment Variables</p><p>Mac OS X GUI: Refer to Apple's Technical Q&amp;A QA1067 document.</p>
<dl> 
<dt><b>AUDIODRIVER</b></dt> 
<dd>On some systems, SoX may have more than one type of audio driver, e.g. ALSA and OSS or SUNAU and AO and they can have more than one audio device (a.k.a. `sound card'). If more than one audio driver has been built into SoX and the default selected by SoX when recording or playing is not the one that is wanted, the <b>AUDIODRIVER</b> environment variable can be used to override the default. For example, on Unix systems:  <pre>   AUDIODRIVER=oss
   export AUDIODRIVER
   play_ng ...

    </pre> If it is unset, SoX tries to use, in order, <b>coreaudio</b>, <b>pulseaudio</b>, <b>alsa</b>, <b>waveaudio</b>, <b>sndio</b>, <b>oss</b>, <b>sunau</b> and <b>ao</b>. For further details on these, see their entries in <b>soxformat_ng</b>(7).</dd> 
<dt><b>AUDIODEV</b></dt> 
<dd>Override the default audio device, e.g.  <pre>   AUDIODEV=/dev/dsp2
   export AUDIODEV
   play_ng ...
   sox_ng ... -t oss

    </pre> or  <pre>   AUDIODEV=hw:soundwave,1,2
   export AUDIODEV
   play_ng ...
   sox_ng ... -t alsa

    </pre> If AUDIODEV is unset and the audio driver is <b>oss</b>, SoX also responds to the standard environment variable <b>OSS_AUDIODEV</b>.</dd> 
<dt><b>LADSPA_PATH</b></dt> 
<dd>A colon-separated list of directories in which to search for LADSPA plugins. The default depends on how SoX was built but on Unix it defaults to /usr/lib/ladspa, on MacOS/X to /Library/Audio/Plug-Ins/LADSPA. Windows doesn't have a &quot;usual place&quot; for LADSPA plugins, but Ardour puts them in C:\Program Files\Ardour6\lib\ardour6\ladspa or similar.</dd> 
<dt><b>LD_LIBRARY_PATH</b></dt> 
<dd>When searching for the dynamic libraries in which most effects and format handlers may be stored, according to how your SoX was built, look in this colon-separated list of directories before the default location.</dd> 
<dt><b>MIXERDEV</b></dt> 
<dd>When playing a file, use the specified mixer device for the 'v' and 'V' volume control keys.</dd> 
<dt><b>SOX_OPTS</b></dt> 
<dd>Provide alternative default values for SoX's global options. For example:  <pre>   SOX_OPTS=&quot;--buffer 20000 --play-rate-arg -hs --temp /mnt/temp&quot;
   export SOX_OPTS

    </pre> Note that setting <b>SOX_OPTS</b> can create unwanted changes in the behaviour of scripts or other programs that invoke SoX. <b>SOX_OPTS</b> might best be used for things that reflect the environment in which SoX is being run and enabling options such as <b>--no-clobber</b> by default might be handled better using a shell alias since that will not affect SoX's operation in scripts or when it is used by other programs. <p>One way to ensure that scripts and programs cannot be affected by <b>SOX_OPTS</b> is to clear <b>SOX_OPTS</b> at the start of the script, but this loses the benefit of <b>SOX_OPTS</b> carrying system-wide defaults.</p> </dd> 
<dt><b>TEMP</b> and <b>TMP</b></dt> 
<dd>On Windows, tmpfile() is broken - it creates the file in the root directory of the current drive instead of in a valid temporary directory - but if <b>TEMP</b> or <b>TMP</b> are set, it creates them in the directory indicated, otherwise in the current directory. To force use of tmpfile(), use <b>--temp </b>. <p>Alternatively, and on Unix, use <b>--temp</b> (see <b>Global Options</b> above).</p> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>SoX exits 0 when there is no error, 1 if there is a problem with the command-line parameters or 2 if an error occurs during audio processing.</p> <h2>BUGS</h2>
<p>Please report any bugs found in this version of SoX to the mailing list &lt;sox-ng@groups.io&gt;.</p> <h2>CITATION</h2>
<p>To cite SoX in publications please use:</p>

<pre>Lance Norskog, Chris Bagwell et al. (2015).
SoX: Sound eXchange, the Swiss Army knife of audio manipulation.
URL http://sox.sourceforge.net

</pre><p>A BibTeX entry for SoX users is</p>
<pre>@manual{SoX2015,
  title = &quot;SoX: Sound eXchange, the Swiss Army knife of audio manipulation&quot;,
  author = &quot;Norskog, Lance and Bagwell, Chris and others&quot;,
  edition = &quot;14.4.2&quot;,
  year = 2015,
  url = &quot;http://sox.sourceforge.net&quot;,
}

</pre> <h2>SEE ALSO</h2>
<p><b>soxi_ng</b>(1), <b>soxformat_ng</b>(7), <b>libsox_ng</b>(3) <b><a href="/docs/linux/man/1-audacity/">audacity</a></b>(1), <b>ecasound</b>(1), <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1), <b><a href="/docs/linux/man/1-octave/">octave</a></b>(1). <br/> The sox_ng web site at https://codeberg.org/sox_ng/sox_ng <br/> SoX scripting examples at https://codeberg.org/sox_ng/sox_ng/src/branch/main/scripts</p> <h3>References</h3>
<dl> 
<dt>[1]</dt> 
<dd>R. Bristow-Johnson, <i>Cookbook formulae for audio EQ biquad filter coefficients</i>, <br/> https://www.w3.org/TR/audio-eq-cookbook</dd> 
<dt>[2]</dt> 
<dd>Wikipedia, <i>Q-factor</i>, <br/> http://en.wikipedia.org/wiki/Q_factor</dd> 
<dt>[3]</dt> 
<dd>Scott Lehman, <i>Effects Explained</i>, <br/> https://codeberg.org/sox_ng/Effects-Explained</dd> 
<dt>[4]</dt> 
<dd>Wikipedia, <i>Decibel</i>, <br/> http://en.wikipedia.org/wiki/Decibel</dd> 
<dt>[5]</dt> 
<dd>Richard Furse, <i>Linux Audio Developer's Simple Plugin API</i>, <br/> http://www.ladspa.org</dd> 
<dt>[6]</dt> 
<dd>Richard Furse, <i>Computer Music Toolkit</i>, <br/> http://www.ladspa.org/cmt/overview.html</dd> 
<dt>[7]</dt> 
<dd>Steve Harris, <i>LADSPA plugins</i>, <br/> http://plugin.org.uk</dd>
</dl> <h2>LICENSE</h2>
<p>Copyright 1998-2013 Chris Bagwell and SoX Contributors. <br/> Copyright 1991 Lance Norskog and Sundry Contributors.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHORS</h2>
<p>Lance Norskog, Chris Bagwell and many others listed in the AUTHORS file that is distributed with the source code.</p>
