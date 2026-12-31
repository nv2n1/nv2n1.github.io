---

title: "sfconvert(1)"
name: "sfconvert"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfconvert/"
description: "sfconvert – convert between various audio formats"
---

<p>sfconvert – convert between various audio formats</p> <h2>SYNOPSIS</h2>
<pre><code>sfconvert infile outfile [ options ... ] [ output keywords ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sfconvert</b> tool can be used to convert audio files from one audio format to another. The files' audio formats have to be supported by <b>libaudiofile</b>.</p> <h2>OPTIONS</h2>
<p>The following keywords specify the format of the output sound file:</p>
<dl> 
<dt><b>byteorder</b> <i>e</i></dt> 
<dd>Desired endianness of output sample data. <i>e</i> may be one of <b>big</b> or <b>little</b>.</dd> 
<dt><b>channels</b> <i>n</i></dt> 
<dd>Number of output channels. <i>n</i> is <b>1</b> for mono, and <b>2</b> for stereo files.</dd> 
<dt><b>format</b> <i>f</i></dt> 
<dd>Audio format of output file. <i>f</i> has to be one of the currently supported formats: <b>aiff</b> (Audio Interchange File Format), <b>aifc</b> (AIFF-C File Format), <b>next</b> (NeXT/Sun Format), <b>wave</b> (MS RIFF WAVE Format), <b>bicsf</b> (Berkeley/IRCAM/CARL Sound File Format), <b>avr</b> (Audio Visual Research File Format), <b>iff</b> (Amiga IFF/8SVX Sound File Format), or <b>nist</b> (NIST SPHERE File Format).</dd> 
<dt><b>integer</b> <i>n</i> <i>s</i></dt> 
<dd>Produce integer samples. <i>n</i> specifies the width of individual samples in bits, <i>s</i> yields the encoding and may be one of <b>2scomp</b> (2's complement signed data), or <b>unsigned</b> (unsigned data). The <b>integer</b> and <b>float</b> options (see below) are mutually exclusive.</dd> 
<dt><b>float</b> <i>m</i></dt> 
<dd>Produce floating point samples with a maximum amplitude of <i>m</i> (usually <b>1.0</b>). This options may not be used together with option <b>integer</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sfinfo/">sfinfo</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>sfconvert</b> was written by Michael Pruett &lt;michael@68k.org&gt;.</p>
<p>This manual page was written by Daniel Kobras &lt;kobras@debian.org&gt; for the Debian GNU/Linux system (but may be used by others). It is based on the sfconvert plain text documentation as distributed with audiofile.</p>
