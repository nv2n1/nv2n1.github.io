---

title: "speexdec(1)"
name: "speexdec"
section: "1"
letter: "s"
url: "/docs/linux/man/1-speexdec/"
description: "speexdec – The reference implementation speex decoder."
---

<p>speexdec – The reference implementation speex decoder.</p> <h2>SYNOPSIS</h2>
<pre><code>speexdec [options] input_file.spx [output_file]</code></pre><h2>DESCRIPTION</h2>
<p>Decodes a Speex file and produce a WAV file or raw file</p> <h3>input_file can be:</h3>
<dl> 
<dt>filename.spx</dt> 
<dd>regular Speex file</dd> 
<dt>-</dt> 
<dd>stdin</dd>
</dl> <h3>output_file can be:</h3>
<dl> 
<dt>filename.wav</dt> 
<dd>Wav file</dd> 
<dt>filename.*</dt> 
<dd>Raw PCM file (any extension other that .wav)</dd> 
<dt>-</dt> 
<dd>stdout</dd> 
<dt>(nothing)</dt> 
<dd>Will be played to soundcard</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--enh</b></dt> 
<dd>Enable perceptual enhancement (default)</dd> 
<dt><b>--no-enh</b></dt> 
<dd>Disable perceptual enhancement</dd> 
<dt><b>--force-nb</b></dt> 
<dd>Force decoding in narrowband</dd> 
<dt><b>--force-wb</b></dt> 
<dd>Force decoding in wideband</dd> 
<dt><b>--force-uwb</b></dt> 
<dd>Force decoding in ultra-wideband</dd> 
<dt><b>--mono</b></dt> 
<dd>Force decoding in mono</dd> 
<dt><b>--stereo</b></dt> 
<dd>Force decoding in stereo</dd> 
<dt><b>--rate</b> n</dt> 
<dd>Force decoding at sampling rate n Hz</dd> 
<dt><b>--packet-loss</b> n</dt> 
<dd>Simulate n % random packet loss</dd> 
<dt><b>-V</b></dt> 
<dd>Verbose mode (show bit-rate)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>This help</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Version information</dd> 
<dt><b>--pf</b></dt> 
<dd>Deprecated, use <b>--enh</b> instead</dd> 
<dt><b>--no-pf</b></dt> 
<dd>Deprecated, use <b>--no-enh</b> instead</dd>
</dl>
<p>More information is available from the Speex site: http://www.speex.org</p>
<p>Please report bugs to the mailing list `speex-dev@xiph.org'.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 Jean-Marc Valin</p>
