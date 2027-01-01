---

title: "faad(1)"
name: "faad"
section: "1"
letter: "f"
url: "/docs/linux/man/1-faad/"
description: "faad – Process an Advanced Audio Codec stream"
---

<p>faad – Process an Advanced Audio Codec stream</p>
 <h2>SYNOPSIS</h2>
<pre><code>faad [options] [-w | -o &lt;output_filename&gt; | -a &lt;output_filename&gt;] input_filename</code></pre><h2>DESCRIPTION</h2>
<p>This utility provides a command line interface to libfaad2. This program reads in MPEG‐4 AAC files, processes, and outputs them in either Microsoft WAV, MPEG‐4 AAC ADTS, or standard PCM formats.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b><i> &lt;filename&gt;</i><b>, --adtsout</b><i> &lt;filename&gt;</i></dt> 
<dd>Sets the processing to output to the specified file in MPEG‐4 AAC ADTS format</dd> 
<dt><b>-b</b><i> &lt;number&gt;</i><b>, --bits</b><i> &lt;number&gt;</i></dt> 
<dd>Set the output (individual) sample format. The number takes one of the following values:</dd>
</dl> <p>1: 16‐bit PCM data (default).
<br/>
2: 24‐bit PCM data.
<br/>
3: 32‐bit PCM data.
<br/>
4: 32‐bit floating‐point data.
<br/>
5: 64‐bit floating‐point data.</p> <dl> 
<dt><b>-d , --downmix</b></dt> 
<dd>Set the processing to downsample from 5.1 (surround sound and bass) channels to 2 channels (stereo).</dd> 
<dt><b>-f</b><i> &lt;number&gt;</i><b>, --format</b><i> &lt;number&gt;</i></dt> 
<dd>Set the output file format. The number takes one of the following values:</dd>
</dl> <p>1: Microsoft WAV format (default).
<br/>
2: Raw PCM data.</p> <dl> 
<dt><b>-g</b></dt> 
<dd>Set the processing to not perform gapless decoding.</dd> 
<dt><b>-h , --help</b></dt> 
<dd>Shows a usage summary.</dd> 
<dt><b>-i , --info</b></dt> 
<dd>Shows information about the about the input file.</dd> 
<dt><b>-l</b><i> &lt;number&gt;</i><b>, --objecttype</b><i> &lt;number&gt;</i></dt> 
<dd>Sets the MPEGpe for the processing to use. The number takes one of the following values:</dd>
</dl> <p>1: Main object type.
<br/>
2: Low Complexity (LC) object type (default).
<br/>
4: Long Term Prediction (LTP) object type.
<br/>
23: Low Delay (LD) object type.</p> <dl> 
<dt><b>-o</b><i> &lt;filename&gt;</i><b>, --outfile</b><i> &lt;number&gt;</i></dt> 
<dd>Sets the filename for processing output.</dd> 
<dt><b>-q , --quiet</b></dt> 
<dd>Quiet - Suppresses status messages during processing.</dd> 
<dt><b>-t , --oldformat</b></dt> 
<dd>Sets the processing to use the old MPEG‐4 AAC ADTS format when outputting in said format.</dd> 
<dt><b>-w , --stdio</b></dt> 
<dd>Sets the processing output to be sent to the standard out.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Matthew W. S. Bell &lt;matthew (at) bells23.org.uk&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-faac/">faac</a></b>(1)</p>
