---

title: "opusenc(1)"
name: "opusenc"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opusenc/"
description: "opusenc – encode audio into the Opus format"
---

<p>opusenc – encode audio into the Opus format</p>
 <h2>SYNOPSIS</h2>
<pre><code>opusenc [ -h ] [ -V ] [ --help-picture
    ] [ --quiet ] [ --bitrate kbit/s ] [ --vbr ] [
    --cvbr ] [ --hard-cbr ] [ --music ] [ --speech ]
    [ --comp complexity ] [ --framesize 2.5, 5, 10, 20,
    40, 60 ] [ --expect-loss pct ] [ --downmix-mono ] [
    --downmix-stereo ] [ --no-phase-inv ] [ --max-delay
    ms ] [ --title 'track title' ] [ --artist
    author ] [ --album 'album title' ] [
    --tracknumber 'track number' ] [ --genre genre ]
    [ --date YYYY-MM-DD ] [ --comment tag=value ] [
    --picture filename|specification ] [
    --padding n ] [ --discard-comments ] [
    --discard-pictures ] [ --raw ] [ --raw-bits
    bits/sample ] [ --raw-rate Hz ] [ --raw-chan
    N ] [ --raw-endianness flag ] [ --ignorelength ]
    [ --serial serial number ] [ --save-range file ]
    [ --set-ctl-int ctl=value ] input.wav
    output.opus</code></pre><h2>DESCRIPTION</h2>
<p><b>opusenc</b> reads audio data in Wave, AIFF, FLAC, Ogg/FLAC, or raw PCM format and encodes it into an Ogg Opus stream. If the input file is &quot;-&quot; audio data is read from stdin. Likewise, if the output file is &quot;-&quot; the Ogg Opus stream is written to stdout.</p>
<p>Unless quieted <b>opusenc</b> displays fancy statistics about the encoding progress.</p>
 <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt>-h, --help</dt> 
<dd>Show command help</dd> 
<dt>-V, --version</dt> 
<dd>Show the version number</dd> 
<dt>--help-picture</dt> 
<dd>Show help on attaching album art</dd> 
<dt>--quiet</dt> 
<dd>Enable quiet mode. No messages are displayed.  </dd>
</dl> <h3>Encoding options</h3>
<dl> 
<dt>--bitrate N.nnn</dt> 
<dd>Set target bitrate in kbit/s (6-256 per channel) <p>In VBR mode this specifies the average rate for a large and diverse collection of audio. In CVBR and Hard-CBR mode it specifies the specific output bitrate.</p> <p>The default for input with a sample rate of 44.1 kHz or higher is 64 kbit/s per mono stream and 96 kbit/s per coupled pair.</p> </dd> 
<dt>--vbr</dt> 
<dd>Use variable bitrate encoding (default) <p>In VBR mode the bitrate may go up and down freely depending on the content to achieve more consistent quality.</p> </dd> 
<dt>--cvbr</dt> 
<dd>Use constrained variable bitrate encoding. <p>Outputs to a specific bitrate. This mode is analogous to CBR in AAC/MP3 encoders and managed mode in Vorbis coders. This delivers less consistent quality than VBR mode but consistent bitrate.</p> </dd> 
<dt>--hard-cbr</dt> 
<dd>Use hard constant bitrate encoding. <p>With hard-cbr every frame will be exactly the same size, similar to how speech codecs work. This delivers lower overall quality but is useful where bitrate changes might leak data in encrypted channels or on synchronous transports.</p> </dd> 
<dt>--music</dt> 
<dd>Override automatic detection and tune low bitrate encoding for music. By default, music is detected automatically and the classification may vary over time. <p>Tuning impacts lower bitrates that involve tradeoffs between speech clarity and musical accuracy, and has no impact at bitrates typically used for high quality music encoding.</p> </dd> 
<dt>--speech</dt> 
<dd>Override automatic detection and tune low bitrate encoding for speech. By default, speech is detected automatically and the classification may vary over time. <p>Tuning impacts lower bitrates that involve tradeoffs between speech clarity and musical accuracy, and has no impact at bitrates typically used for high quality music encoding.</p> </dd> 
<dt>--comp N</dt> 
<dd>Set encoding computational complexity (0-10, default: 10). Zero gives the fastest encodes but lower quality, while 10 gives the highest quality but slower encoding.</dd> 
<dt>--framesize N</dt> 
<dd>Set maximum frame size in milliseconds (2.5, 5, 10, 20, 40, 60, default: 20) <br/> Smaller framesizes achieve lower latency but less quality at a given bitrate. <br/> Sizes greater than 20ms are only interesting at fairly low bitrates.</dd> 
<dt>--expect-loss N</dt> 
<dd>Set expected packet loss in percent (default: 0)</dd> 
<dt>--downmix-mono</dt> 
<dd>Downmix to mono</dd> 
<dt>--downmix-stereo</dt> 
<dd>Downmix to stereo (if &gt;2 channels input)</dd> 
<dt>--no-phase-inv</dt> 
<dd>Disable use of phase inversion for intensity stereo. This trades some stereo quality for a higher quality mono downmix, and is useful when encoding stereo audio that is likely to be downmixed to mono after decoding.</dd> 
<dt>--max-delay N</dt> 
<dd>Set maximum container delay in milliseconds (0-1000, default: 1000)  </dd>
</dl> <h3>Metadata options</h3>
<dl> 
<dt>--title title</dt> 
<dd>Set the track title comment field to <i>title</i></dd> 
<dt>--artist artist</dt> 
<dd>Set the artist comment field to <i>artist.</i> This may be used multiple times to list contributing artists individually. Note that some playback software does not display multiple artists gracefully.</dd> 
<dt>--album album</dt> 
<dd>Set the album or collection title field to <i>album</i></dd> 
<dt>--tracknumber N</dt> 
<dd>Set the track number comment field to <i>N</i></dd> 
<dt>--date YYYY-MM-DD</dt> 
<dd>Set the date comment field to <i>YYYY-MM-DD.</i> This may be shortened to YYYY-MM or YYYY.</dd> 
<dt>--genre genre</dt> 
<dd>Set the genre comment field to <i>genre.</i> This option may be specified multiple times to tag a track with multiple overlapping genres.</dd> 
<dt>--comment tag=value</dt> 
<dd>Add an extra comment. This may be used multiple times. The argument should be in the form &quot;tag=value&quot;. See the vorbis-comment specification for well known tag names: https://www.xiph.org/vorbis/doc/v-comment.html</dd> 
<dt>--picture filename|specification</dt> 
<dd>Attach album art for the track. <p>Either a <i>filename</i> for the artwork or a more complete <i>specification</i> form can be used. The picture is added to a <b>METADATA_BLOCK_PICTURE</b> comment field similar to what is used in <small>FLAC.</small> The <i>specification</i> is a string whose parts are separated by | (pipe) characters. Some parts may be left empty to invoke default values. Passing a plain filename is just shorthand for the &quot;||||filename&quot; specification.</p> <p>The format of <i>specification</i> is [<b>type</b>]|[<b>media-type</b>]|[<b>description</b>]|[<b>width</b>x<b>height</b>x<b>depth</b>[/<b>colors</b>]]|<b>filename</b></p> <p><i>type</i> is an optional number describing the nature of the picture. Defined values are from one of:</p> <p> <br/> 0: Other <br/> 1: 32x32 pixel 'file icon' (PNG only) <br/> 2: Other file icon <br/> 3: Cover (front) <br/> 4: Cover (back) <br/> 5: Leaflet page <br/> 6: Media (e.g., label side of a CD) <br/> 7: Lead artist/lead performer/soloist <br/> 8: Artist/performer <br/> 9: Conductor <br/> 10: Band/Orchestra <br/> 11: Composer <br/> 12: Lyricist/text writer <br/> 13: Recording location <br/> 14: During recording <br/> 15: During performance <br/> 16: Movie/video screen capture <br/> 17: A bright colored fish <br/> 18: Illustration <br/> 19: Band/artist logotype <br/> 20: Publisher/studio logotype</p> <p>The default is 3 (front cover). More than one --picture option can be specified to attach multiple pictures. There may only be one picture each of type 1 and 2 in a file.</p> <p><i>media-type</i> is optional and is now ignored.</p> <p><i>description</i> is optional. The default is an empty string.</p> <p>The next part specifies the resolution and color information, but is now ignored.</p> <p><i>filename</i> is the path to the picture file to be imported.</p>  </dd> 
<dt>--padding n</dt> 
<dd>Reserve <i>n</i> extra bytes for metadata tags. This can make later tag editing more efficient. Defaults to 512.</dd> 
<dt>--discard-comments</dt> 
<dd>Don't propagate metadata tags from the input file.</dd> 
<dt>--discard-pictures</dt> 
<dd>Don't propagate pictures or art from the input file.  </dd>
</dl> <h3>Input options</h3>
<dl> 
<dt>--raw</dt> 
<dd>Interpret input as raw PCM data without headers</dd> 
<dt>--raw-bits N</dt> 
<dd>Set bits/sample for raw input (default: 16)</dd> 
<dt>--raw-rate N</dt> 
<dd>Set sampling rate for raw input (default: 48000)</dd> 
<dt>--raw-chan N</dt> 
<dd>Set number of channels for raw input (default: 2)</dd> 
<dt>--raw-endianness [0/1]</dt> 
<dd>Set the endianness for raw input: 1 for big endian, 0 for little (default: 0)</dd> 
<dt>--ignorelength</dt> 
<dd>Ignore the data length in Wave headers. Opusenc automatically ignores the length when its implausible (very small or very large) but some STDIN usage may still need this option to avoid truncation.  </dd>
</dl> <h3>Diagnostic options</h3>
<dl> 
<dt>--serial n</dt> 
<dd>Force use of a specific stream serial number, rather than one that is randomly generated. This is used to make the encoder deterministic for testing and is not generally recommended.</dd> 
<dt>--save-range file</dt> 
<dd>Save check values for every frame to a file</dd> 
<dt>--set-ctl-int x=y</dt> 
<dd>Pass the encoder control x with value y (advanced). Preface with s: to direct the ctl to multistream s <br/> This may be used multiple times  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Simplest usage. Take input as input.wav and produce output as output.opus:</p>
<p>opusenc input.wav output.opus</p>
<p>Produce a very high quality encode with a target rate of 160 kbit/s:</p>
<p>opusenc --bitrate 160 input.wav output.opus</p>
<p>Record and send a live stream to an Icecast HTTP streaming server using oggfwd:</p>
<p>arecord -c 2 -r 48000 -twav - | opusenc --bitrate 96 - - | oggfwd icecast.somewhere.org 8000 password /stream.opus</p> <h2>NOTES</h2>
<p>While it is possible to use opusenc for low latency streaming (e.g. with --max-delay set to 0 and netcat instead of Icecast) it's not really designed for this, and the Ogg container and TCP transport aren't the best tools for that application. Shell pipelines themselves will often have high buffering. The ability to set framesizes as low as 2.5 ms in opusenc mostly exists to try out the quality of the format with low latency settings, but not really for actual low latency usage. <br/> Interactive usage should use UDP/RTP directly.</p>
 <h2>AUTHORS</h2>
<p>Gregory Maxwell &lt;greg@xiph.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-opusdec/">opusdec</a></b>(1), <b><a href="/docs/linux/man/1-opusinfo/">opusinfo</a></b>(1), <b>oggfwd</b>(1)</p>
