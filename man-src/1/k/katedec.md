---

title: "katedec(1)"
name: "katedec"
section: "1"
letter: "k"
url: "/docs/linux/man/1-katedec/"
description: "katedec – decodes Kate streams to a textual description"
---

<p>katedec – decodes Kate streams to a textual description</p>
 <h2>SYNOPSIS</h2>
<pre><code>katedec [-hVv] [-o outfile] [-t type] [ infile ]</code></pre><h2>DESCRIPTION</h2>
<p><b>katedec</b> decodes Kate streams to libkate's custom description language.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show command line help.</dd> 
<dt><b>-V</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-v</b></dt> 
<dd>Increase verbosity.</dd> 
<dt><b>-o</b> outfile</dt> 
<dd>Write the output description file to the given file name (writes to stdout if not specified). It is possible to write to multiple files (eg, if the input contains several Kate streams) by passing printf style formatting tags in the filename. Formatting tags are strings starting with a '%' character, followed by the tag itself. Known tags are: <br/> % replaced by a verbatim % character <br/> l replaced by the stream language <br/> c replaced by the stream category <br/> s replaced by the stream serial number, in hexadecimal format <br/> i replaced by the index of the stream in the input file, starting from 0  </dd> 
<dt><b>-t</b> type</dt> 
<dd>Set the output format type: <br/> kate: Kate description format <br/> srt: SubRip format (non text information will be lost)  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Decodes a Kate stream to a textual description:</p>
<p> <br/> katedec -o output.kate input.ogg</p>
<p>Decodes several multiplexed Kate streams to SubRip files:</p>
<p> <br/> katedec -t srt -o output.%l.kate input.ogg</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kateenc/">kateenc</a></b>(1), <b><a href="/docs/linux/man/1-katalyzer/">katalyzer</a></b>(1)</p>
