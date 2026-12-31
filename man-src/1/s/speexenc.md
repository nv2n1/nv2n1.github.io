---

title: "speexenc(1)"
name: "speexenc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-speexenc/"
description: "speexenc – The reference implementation speex encoder."
---

<p>speexenc – The reference implementation speex encoder.</p> <h2>SYNOPSIS</h2>
<pre><code>speexenc [options] input_file output_file</code></pre><h2>DESCRIPTION</h2>
<p>Encodes input_file using Speex. It can read the WAV or raw files.</p> <h3>input_file can be:</h3>
<dl> 
<dt>filename.wav</dt> 
<dd>wav file</dd> 
<dt>filename.*</dt> 
<dd>Raw PCM file (any extension other than .wav)</dd> 
<dt>-</dt> 
<dd>stdin</dd>
</dl> <h3>output_file can be:</h3>
<dl> 
<dt>filename.spx</dt> 
<dd>Speex file</dd> 
<dt>-</dt> 
<dd>stdout</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--narrowband</b></dt> 
<dd>Narrowband (8 kHz) input file</dd> 
<dt><b>-w</b>, <b>--wideband</b></dt> 
<dd>Wideband (16 kHz) input file</dd>
</dl>
<p><b>-u</b>, <b>--ultra-wideband</b> &quot;Ultra-wideband&quot; (32 kHz) input file</p>
<dl> 
<dt><b>--quality</b> n</dt> 
<dd>Encoding quality (0-10), default 8</dd> 
<dt><b>--bitrate</b> n</dt> 
<dd>Encoding bit-rate (use bit-rate n or lower)</dd> 
<dt><b>--vbr</b></dt> 
<dd>Enable variable bit-rate (VBR)</dd> 
<dt><b>--abr</b> rate</dt> 
<dd>Enable average bit-rate (ABR) at rate bps</dd> 
<dt><b>--vad</b></dt> 
<dd>Enable voice activity detection (VAD)</dd> 
<dt><b>--dtx</b></dt> 
<dd>Enable file-based discontinuous transmission (DTX)</dd> 
<dt><b>--comp</b> n</dt> 
<dd>Set encoding complexity (0-10), default 3</dd> 
<dt><b>--nframes</b> n</dt> 
<dd>Number of frames per Ogg packet (1-10), default 1</dd> 
<dt><b>--comment</b></dt> 
<dd>Add the given string as an extra comment. This may be used multiple times</dd> 
<dt><b>--author</b></dt> 
<dd>Author of this track</dd> 
<dt><b>--title</b></dt> 
<dd>Title for this track</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>This help</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Version information</dd> 
<dt><b>-V</b></dt> 
<dd>Verbose mode (show bit-rate)</dd>
</dl> <h3>Raw input options:</h3>
<dl> 
<dt><b>--rate</b> n</dt> 
<dd>Sampling rate for raw input</dd> 
<dt><b>--stereo</b></dt> 
<dd>Consider raw input as stereo</dd> 
<dt><b>--le</b></dt> 
<dd>Raw input is little-endian</dd> 
<dt><b>--be</b></dt> 
<dd>Raw input is big-endian</dd> 
<dt><b>--8bit</b></dt> 
<dd>Raw input is 8-bit unsigned</dd> 
<dt><b>--16bit</b></dt> 
<dd>Raw input is 16-bit signed</dd>
</dl>
<p>Default raw PCM input is 16-bit, little-endian, mono</p>
<p>More information is available from the Speex site: http://www.speex.org</p>
<p>Please report bugs to the mailing list `speex-dev@xiph.org'.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 Jean-Marc Valin</p>
