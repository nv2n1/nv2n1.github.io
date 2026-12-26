---

title: "oggdec(1)"
name: "oggdec"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggdec/"
description: "oggdec – simple decoder, Ogg Vorbis file to PCM audio file (Wave or RAW)."
---

<p>oggdec – simple decoder, Ogg Vorbis file to PCM audio file (Wave or RAW).</p>
 <h2>SYNOPSIS</h2>
<pre><code>oggdec [ -Qhv ] [ -b bits_per_sample ] [
    -e endianness ] [ -R ] [ -s signedness ] [ -o
    outputfile ] file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>oggdec</b> decodes Ogg Vorbis files into PCM-encoded (&quot;uncompressed&quot;) audio files, either Wave or RAW format.</p>
<p>For each input file, <b>oggdec</b> writes to a filename based on the input filename, but with the extension changed to &quot;.wav&quot; or &quot;.raw&quot; as appropriate.</p>
<p>If the input file is specified as <b>-</b> , then <b>oggdec</b> will read from stdin, and write to stdout unless an output filename is specified. Likewise, an output filename of <b>-</b> will cause output to be to stdout.</p>
<p>Writing Wave format to stdout is a bad idea. Wave requires a seekable medium for the header to be rewritten after all the data is written out; stdout is not seekable.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-Q, --quiet</dt> 
<dd>Suppresses program output.</dd> 
<dt>-h, --help</dt> 
<dd>Print help message.</dd> 
<dt>-V, --version</dt> 
<dd>Display version information.</dd> 
<dt>-b n, --bits=n</dt> 
<dd>Bits per sample. Valid values are 8 or 16.</dd> 
<dt>-e n, --endian=n</dt> 
<dd>Set endianness for 16-bit output. 0 (default) is little-endian (Intel byte order). 1 is big-endian (sane byte order).</dd> 
<dt>-R, --raw</dt> 
<dd>Output in raw format. If not specified, writes Wave file (RIFF headers).</dd> 
<dt>-s n, --sign=n</dt> 
<dd>Set signedness for output. 0 for unsigned, 1 (default) for signed.</dd> 
<dt>-o filename, --output=filename</dt> 
<dd>Write output to specified filename. This option is only valid if one input [file] is specified, or if raw mode is used.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Decode a file <b>enabler.ogg</b> to <b>enabler.wav</b> <br/> as little-endian signed 16-bit (default options):</p>
<p>oggdec enabler.ogg</p>
<p>Decode a file <b>enabler.ogg</b> to <b>enabler.raw</b> as headerless little-endian signed 16-bit:</p>
<p>oggdec --raw enabler.ogg</p>
<p>Decode <b>enabler.ogg</b> to <b>enabler.crazymonkey</b> as unsigned 8-bit:</p>
<p>oggdec -b 8 -s 0 -o enabler.crazymonkey enabler.ogg</p>
<p>Decode <b>enabler.ogg</b> to <b>enabler.raw</b> as big-endian signed 16-bit (any of the following):</p>
<p>oggdec -R -e 1 -b 16 enabler.ogg</p>
<p>oggdec -R -e 1 -b 16 -o enabler.raw - &lt; enabler.ogg</p>
<p>oggdec -R -e 1 -b 16 - &lt; enabler.ogg &gt; enabler.raw</p>
<p>Mass decoding (foo.ogg to foo.wav, bar.ogg to bar.wav, quux.ogg to quux.wav, etc.):</p>
<p>oggdec *.ogg</p>
 <h2>AUTHORS</h2> <h3>Program Authors</h3>
<p>Michael Smith &lt;msmith@xiph.org&gt;</p> <h3>Manpage Authors</h3>
<p>Frederick Lee &lt;phaethon@linux.ucla.edu&gt;, assisted by a few million monkeys armed with keyboards in irc://irc.openprojects.net/#vorbis</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ogg123/">ogg123</a></b>(1), <b><a href="/docs/linux/man/1-oggenc/">oggenc</a></b>(1), <b><a href="/docs/linux/man/1-vorbiscomment/">vorbiscomment</a></b>(1), <b><a href="/docs/linux/man/1-flac/">flac</a></b>(1), <b><a href="/docs/linux/man/1-speexdec/">speexdec</a></b>(1)</p>
