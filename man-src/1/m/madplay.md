---

title: "madplay(1)"
name: "madplay"
section: "1"
letter: "m"
url: "/docs/linux/man/1-madplay/"
description: "madplay – decode and play MPEG audio stream(s)"
---

<p>madplay – decode and play MPEG audio stream(s)</p> <h2>SYNOPSIS</h2>
<pre><code>madplay [options] file ...
madplay [options] -o [type:]path file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>madplay</b> is a command-line MPEG audio decoder and player based on the MAD library (<i>libmad</i>).</p>
<p>MAD is a high-quality MPEG audio decoder. It currently supports MPEG-1 and the MPEG-2 extension to Lower Sampling Frequencies, as well as the so-called MPEG 2.5 format. All three audio layers (Layer I, Layer II, and Layer III a.k.a. MP3) are fully implemented.</p>
<p>Among the special features of MAD are 24-bit PCM resolution and 100% fixed-point (integer) computation. Since MAD is implemented entirely without the use of floating point arithmetic, it performs especially well on architectures without an FPU.</p>
<p>MAD does not yet support MPEG-2 multichannel audio (although it should be backward compatible with such streams) nor does it currently support AAC.</p>
<p>By default <b>madplay</b> reads and decodes one or more input <i>file</i>s containing MPEG audio data and plays them on the native audio device. If the input file is a single dash (-), data is read from standard input.</p>
<p>Decoded output may optionally be redirected to a file instead of being played on the audio device by using the <b>-o</b> (<b>--output</b>) option.</p>
<p>For each <i>file</i>, <b>madplay</b> will also attempt to read and display ID3 tag information. The supported tag versions are ID3v1, ID3v1.1, ID3v2.2, ID3v2.3, and ID3v2.4. If a tag contains relative volume adjustment information (RVA2), <b>madplay</b> will use the information to adjust the master volume for output. This behavior can be changed with the <b>-A</b> (<b>--adjust-volume</b>) and <b>-G</b> (<b>--replay-gain</b>) options.</p>
<p>If the <b>-T</b> (<b>--show-tags-only</b>) option is used, decoding is not performed but tag information is still displayed. When used in conjunction with <b>-v</b> (<b>--verbose</b>), encoder as well as ID3 tags are shown.</p> <h2>OPTIONS</h2> <h3>Verbosity</h3>
<dl> 
<dt><b>-v</b> or <b>--verbose</b></dt> 
<dd>Generally show more information than the default. During decoding, show information about the stream including playing time, audio layer, bit rate, sampling frequency, and stereo mode.</dd> 
<dt><b>-q</b> or <b>--quiet</b></dt> 
<dd>Generally show less information than the default. Do not show any information during decoding except warnings.</dd> 
<dt><b>-Q</b> or <b>--very-quiet</b></dt> 
<dd>Generally show no information except severe errors. Do not show any information or warnings during decoding.</dd> 
<dt><b>--display-time=</b><i>mode</i></dt> 
<dd>Set the default verbose time display mode to <i>mode</i>, which must be one of <b>remaining</b>, <b>current</b>, or <b>overall</b>. This is only relevant with <b>-v</b> (<b>--verbose</b>). See <b>--tty-control</b> below for details on changing the time display mode during playback.</dd>
</dl> <h3>Decoding</h3>
<dl> 
<dt><b>--downsample</b></dt> 
<dd>Reduce the decoded sampling frequency 2:1. This also reduces the computational overhead of the decoder.</dd> 
<dt><b>-i</b> or <b>--ignore-crc</b></dt> 
<dd>Ignore CRC information in the audio stream. This causes frames with CRC errors to be decoded and played anyway. This option is not recommended, but since some encoders have been known to generate bad CRC information, this option is a work-around to play streams from such encoders.</dd> 
<dt><b>--ancillary-output=</b><i>path</i></dt> 
<dd>Write ancillary data from the MPEG audio stream to <i>path</i>. If <i>path</i> is a single dash (-), the data will be written to standard output. Bits from the ancillary data stream are packed into octets; if any bits remain, the final octet will be padded with zero bits. See the <b>NOTES</b> section below for further information about this option.</dd>
</dl> <h3>Audio Output</h3>
<dl> 
<dt><b>-o</b> or <b>--output=</b>[<i>type</i><b>:</b>]<i>path</i></dt> 
<dd>Direct output to <i>path</i>, rather than playing audio on the native audio device. The format of the output is specified by <i>type</i> which can be any of the supported output formats (see <b>Output Formats</b> below.) If a format is not specified, one will be inferred from <i>path</i>. If <i>path</i> is a single dash (-), the output will be written to standard output.</dd> 
<dt><b>-b</b> or <b>--bit-depth=</b><i>depth</i></dt> 
<dd>Request an output precision of <i>depth</i> bits per sample. Higher bit depths yield higher quality sound. Typical bit depths are 8, 16, 24, and 32, however other depths may also be possible. Whether the request can be honored depends on the capabilities of the audio device or output format. See the <b>NOTES</b> section below for further details about this option.</dd> 
<dt><b>-R</b> or <b>--sample-rate=</b><i>hertz</i></dt> 
<dd>Request an output sampling frequency of <i>hertz</i> samples per second (Hz). The sample rate must be in the range 1000 to 65535 Hz. Whether the request can be honored depends on the capabilities of the audio device or output format. If the effective rate is not the same as the rate of the decoded audio, output may be resampled, possibly resulting in lower quality sound.</dd> 
<dt><b>-d</b> or <b>--no-dither</b></dt> 
<dd>Do not dither output PCM samples. This may result in lower quality sound but is useful for analyzing output from the decoder.</dd> 
<dt><b>--fade-in</b>[<b>=</b><i>duration</i>]</dt> 
<dd>Gradually fade-in the audio from each file over <i>duration</i>. If not specified, the default duration is <b>0:05</b> (five seconds.)</dd> 
<dt><b>-a</b> or <b>--attenuate=</b><i>decibels</i> or <b>--amplify=</b><i>decibels</i></dt> 
<dd>Attenuate or amplify the signal by <i>decibels</i> (dB). The signal is attenuated if the decibel value is negative; it is amplified if the value is positive. The value must be in the range -175 to +18 dB. The value may be fractional, e.g. -1.5 dB. A value of 0 dB will leave the signal unchanged. Each step of 6 dB will approximately halve (in the negative direction) or double (in the positive direction) the strength of the signal.</dd> 
<dt><b>-A</b> or <b>--adjust-volume=</b><i>decibels</i></dt> 
<dd>Adjust the relative volume for all files. This option overrides any per-file volume adjustment settings. For example, <b>-A0</b> may be used to ignore relative volume adjustments given by ID3 tags. Relative volume adjustments specified by this option or by ID3 tags are used as the base volume against which the signal is further attenuated or amplified using the <b>-a</b> (<b>--attenuate</b>, <b>--amplify</b>) option or keyboard controls. This option cannot be used together with <b>-G</b> (<b>--replay-gain</b>).</dd> 
<dt><b>-G</b> or <b>--replay-gain</b>[<b>=</b><i>profile</i>]</dt> 
<dd>Enable Replay Gain volume adjustments. Replay Gain information contained in the decoded files (if any) is used to make volume adjustments for output. The <i>profile</i> may be one of <b>radio</b> (the default) or <b>audiophile</b>. See the <b>NOTES</b> section below for further details. When Replay Gain is enabled, a default pre-amp gain of +6 dB is also applied; this can be changed with the <b>-a</b> (<b>--attenuate</b>, <b>--amplify</b>) option.</dd>
</dl> <h3>Channel Selection</h3>
<p>For dual channel streams, an output channel should be selected. If one is not selected, the first (left) channel will be used.</p>
<p>For stereo streams, making a channel selection other than stereo will cause the output to become monaural.</p>
<dl> 
<dt><b>-1</b> or <b>--left</b></dt> 
<dd>Output the first (left) channel only.</dd> 
<dt><b>-2</b> or <b>--right</b></dt> 
<dd>Output the second (right) channel only.</dd> 
<dt><b>-m</b> or <b>--mono</b></dt> 
<dd>Mix the left and right channels together.</dd> 
<dt><b>-S</b> or <b>--stereo</b></dt> 
<dd>Force stereo output, even if the stream is single or dual channel.</dd>
</dl> <h3>Playback</h3>
<dl> 
<dt><b>-s</b> or <b>--start=</b><i>time</i></dt> 
<dd>Begin playing at <i>time</i>, given as an offset from the beginning of the first file (<b>0:00:00</b>), seeking as necessary.</dd> 
<dt><b>-t</b> or <b>--time=</b><i>duration</i></dt> 
<dd>Stop playback after the playing time of the output audio equals <i>duration</i>.</dd> 
<dt><b>-z</b> or <b>--shuffle</b></dt> 
<dd>Randomize the list of files given on the command line for playback.</dd> 
<dt><b>-r</b> or <b>--repeat</b>[<b>=</b><i>max</i>]</dt> 
<dd>Play the input files <i>max</i> times, or indefinitely. Playback can be stopped prematurely by giving a time limit with the <b>-t</b> (<b>--time</b>) option. If <b>-z</b> (<b>--shuffle</b>) is also used, the files will be continuously shuffled and repeated in such a way that the same file is not played again until at least half of the other files have played in the interim.</dd> 
<dt><b>--tty-control</b></dt> 
<dd>Enable keyboard controls during playback. This is the default unless standard input is not a terminal, output is redirected with <b>-o</b> (<b>--output</b>), or either of <b>-q</b> (<b>--quiet</b>) or <b>-Q</b> (<b>--very-quiet</b>) is given. The keyboard controls are:</dd>
</dl> <dl> 
<dt><b>P</b></dt> 
<dd>Pause; press any key to resume.</dd> 
<dt><b>S</b></dt> 
<dd>Stop; press any key to replay the current file from the beginning.</dd> 
<dt><b>F</b></dt> 
<dd>Forward; advance to the next file.</dd> 
<dt><b>B</b></dt> 
<dd>Back; replay the current file, unless it has been playing for less than 4 seconds, in which case replay the previous file.</dd> 
<dt><b>T</b></dt> 
<dd>Time display; change the time display mode. This only works with <b>-v</b> (<b>--verbose</b>). The display mode alternates among overall playing time, current time remaining, and current playing time.</dd> 
<dt><b>+</b></dt> 
<dd>Increase gain; increase the audio output gain by 0.5 dB.</dd> 
<dt><b>-</b></dt> 
<dd>Decrease gain; decrease the audio output gain by 0.5 dB.</dd> 
<dt><b>Q</b></dt> 
<dd>Quit; stop decoding and exit.</dd>
</dl> <dl> 
<dt><b>--no-tty-control</b></dt> 
<dd>Disable keyboard controls during playback. This is the default when standard input is not a terminal, output is redirected with <b>-o</b> (<b>--output</b>), or either of <b>-q</b> (<b>--quiet</b>) or <b>-Q</b> (<b>--very-quiet</b>) is given.</dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt><b>-T</b> or <b>--show-tags-only</b></dt> 
<dd>Show ID3 and/or encoder tags from the input <i>file</i>s but do not otherwise decode or play any audio. By default only ID3 tags are shown (if any). With <b>-v</b> (<b>--verbose</b>), all tags are shown. Encoder tags recognized by <b>madplay</b> include the Xing VBR header tag and the header tag format written by <b><a href="/docs/linux/man/1-lame/">lame</a></b>(1).</dd> 
<dt><b>-V</b> or <b>--version</b></dt> 
<dd>Display the effective version and build options for <b>madplay</b> and exit.</dd> 
<dt><b>--license</b></dt> 
<dd>Display copyright, license, and warranty information and exit.</dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Display usage information and exit.</dd>
</dl> <h2>Output Formats</h2>
<p>Other than playing on the native audio device, the following output formats are supported:</p>
<dl> 
<dt><b>cdda</b></dt> 
<dd>CD audio, 16-bit big-endian 44100 Hz stereo PCM, padded to 2352-byte block boundary (<b>*.cdr</b>, <b>*.cda</b>)</dd> 
<dt><b>aiff</b></dt> 
<dd>Audio IFF, [16-bit] PCM (<b>*.aif</b>, <b>*.aiff</b>)</dd> 
<dt><b>wave</b></dt> 
<dd>Microsoft RIFF/WAVE, [16-bit] PCM (<b>*.wav</b>)</dd> 
<dt><b>snd</b></dt> 
<dd>Sun/NeXT audio, 8-bit ISDN μ-law (<b>*.au</b>, <b>*.snd</b>)</dd> 
<dt><b>raw</b></dt> 
<dd>binary [16-bit] host-endian linear PCM, stereo interleaved</dd> 
<dt><b>hex</b></dt> 
<dd>ASCII hexadecimal [24-bit] linear PCM, stereo interleaved, one sample per output line</dd> 
<dt><b>esd</b></dt> 
<dd>Enlightened Sound Daemon (EsounD) [16-bit] (give speaker host as <i>path</i>)</dd> 
<dt><b>null</b></dt> 
<dd>no output (usually for testing or timing the decoder)</dd>
</dl>
<p>Default bit depths shown in square brackets can be changed with the <b>-b</b> (<b>--bit-depth</b>) option.</p>
<p>Note that EsounD support requires the <i>libesd</i> library.</p> <h2>Time Specifications</h2>
<p>For options which accept a time or duration argument, the following time specifications are recognized:</p>
<dl> 
<dt><i>hh</i><b>:</b><i>mm</i><b>:</b><i>ss</i><b>.</b><i>ddd</i></dt> 
<dd>Hours, minutes, seconds, and decimal fractions of a second. This specification is flexible; <i>hh</i><b>:</b><i>mm</i><b>:</b><i>ss</i>, <i>mmm</i><b>:</b><i>ss</i>, <b>:</b><i>ss</i>, <i>sss</i><b>.</b><i>ddd</i>, <b>.</b><i>ddd</i>, and <i>ssss</i> are all acceptable. The component values are not constrained to any particular range or number of digits.</dd> 
<dt><i>frac</i><b>/</b><i>unit</i></dt> 
<dd>A length of time specified as a rational number, in seconds. This can be used for sample-granularity, for example <b>32/44100</b> for 32 samples, assuming a 44100 Hz sample frequency.</dd> 
<dt><i>time1</i><b>+</b><i>time2</i></dt> 
<dd>A composite time made by adding two time values together. This permits mixing the above specification forms.</dd>
</dl>
<p>The resolution of any time value cannot exceed 1/352800000 seconds.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>error: frame #: lost synchronization</b></dt> 
<dd>If encountered at the beginning of a file, this means the file contains something other than an ID3v2 tag before the MPEG audio data. If encountered in the middle of a file, it may mean the file is corrupt. This message is most commonly encountered, however, at the end of a file if the file contains an ID3v1 tag that is not aligned to an MPEG audio frame boundary. In this case, the message is harmless and may be ignored.</dd> 
<dt><b>error: frame #: bad main_data_begin pointer</b></dt> 
<dd>This message can occur while decoding a Layer III stream that has been cut or spliced without preserving its bit reservoir. The affected frame cannot be properly decoded, but will be used to help restore the bit reservoir for following frames.</dd>
</dl>
<p>Most other messages indicate a deficiency in the input stream.</p>
<p>When a frame cannot be properly decoded, a concealment strategy is used as follows:</p>
<dl> 
<dt>•</dt> 
<dd>If the previous frame was properly decoded, it is repeated in place of the current frame.</dd> 
<dt>•</dt> 
<dd>If the previous frame was <i>not</i> properly decoded, the current frame is muted.</dd>
</dl> <h2>NOTES</h2> <h3>Output Precision</h3>
<p>Because MAD produces samples with a precision greater than 24 bits, by default <b>madplay</b> will dither the samples to the precision of the output format. This produces high quality audio that generally sounds superior to the output of a simple rounding algorithm. However, dithering may unfavorably affect an analytic examination of the output, and therefore it may be disabled by using the <b>-d</b> (<b>--no-dither</b>) option.</p>
<p>The actual precision of output samples can be requested with the <b>-b</b> (<b>--bit-depth</b>) option. Whether the request can be honored depends on the capabilities of the audio device or output format. If this option is not specified, a typical default depth will be used (often 16) or in the case of output to an audio device, the highest bit depth determined to work reliably with the device will be used.</p>
<p>Note that bit depths greater than 24 are effectively the same as 24-bit precision samples padded to the requested depth.</p> <h3>Ancillary Data</h3>
<p>MPEG audio streams contain an ancillary data stream in addition to audio data. Most often this does not contain any useful information and may simply consist of padding bits. The MPEG-2 extension to multichannel audio uses part of this ancillary stream to convey multichannel information; presently MAD does not interpret such data.</p>
<p>For applications which have uses for the stream, ancillary data can be extracted with the <b>--ancillary-output</b> option.</p> <h3>Replay Gain</h3>
<p><b>madplay</b> optionally supports the Replay Gain proposed standard with the <b>-G</b> (<b>--replay-gain</b>) option to make compensating volume adjustments when playing decoded audio from different sources. There are two Replay Gain profiles: <b>radio</b> strives to make gain adjustments that give all tracks equal loudness, while <b>audiophile</b> attempts to give ideal listening loudness. These adjustments are relative to a reference of 83 dB SPL.</p>
<p>A pre-amp gain is also used in conjunction with Replay Gain to achieve the overall desired loudness. When Replay Gain is enabled, this pre-amp gain defaults to +6 dB, however it can be changed with the <b>-a</b> (<b>--attenuate</b>, <b>--amplify</b>) option or keyboard controls.</p>
<p>Note that when enabled, Replay Gain overrides any relative volume adjustments specified by ID3 tags (RVA2). Replay Gain is also incompatible with the <b>-A</b> (<b>--adjust-volume</b>) option; any attempt to use it will be ignored.</p>
<p>Replay Gain information is read either from an ID3 tag (RGAD) or from an encoder tag written by <b><a href="/docs/linux/man/1-lame/">lame</a></b>(1). If both are present, the information in the ID3 tag takes precedence. In accordance with the proposed standard, if the requested Replay Gain profile is not available but the alternate is, the alternate is used instead.</p>
<p>Due to an unfortunate heresy, versions of <b><a href="/docs/linux/man/1-lame/">lame</a></b>(1) since 3.95.1 write Replay Gain information using a reference of 89 dB SPL instead of the 83 dB specified in the Replay Gain proposed standard. To compensate, <b>madplay</b> automatically subtracts 6 dB from the Replay Gain values read from such tags.</p>
<p>Note that <b>madplay</b> does not yet support hard limiting as suggested by the Replay Gain proposed standard; nor does it automatically reduce the pre-amp gain to avoid clipping.</p> <h2>CONFORMING TO</h2>
<p>MAD conforms to Part 3 of the ISO/IEC 11172 (MPEG-1) international standard for decoding MPEG audio. In addition, MAD supports the extension to Lower Sampling Frequencies (LSF) as defined in Part 3 of ISO/IEC 13818 (MPEG-2).</p>
<p>The output from MAD has been tested and found to satisfy the ISO/IEC 11172-4 computational accuracy requirements for compliance. In most configurations, MAD is a <i>Full Layer III ISO/IEC 11172-3 audio decoder</i> as defined by the standard.</p>
<p>The ID3 tag parsing library used by <b>madplay</b> conforms to the ID3v2.4.0 informal standard.</p>
<p>With the exception of the clipping prevention provisions, Replay Gain support provided by <b>madplay</b> is in accordance with the Replay Gain proposed standard published on July 10, 2001 by David Robinson.</p> <h2>BUGS</h2>
<p>The resampling algorithm used by <b>madplay</b> is one of a linear interpolation, and does not produce optimum quality sound.</p>
<p>The granularity of start and stop times (<b>--start</b> and <b>--time</b>) is not yet as fine as this document suggests.</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lame/">lame</a></b>(1), <b>normalize</b>(1), <b><a href="/docs/linux/man/1-sox/">sox</a></b>(1), <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1)</p>
