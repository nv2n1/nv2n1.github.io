---

title: "jbig2dec(1)"
name: "jbig2dec"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jbig2dec/"
description: "jbig2dec – File format converter specialized in JBIG2 decoding"
---

<p>jbig2dec – File format converter specialized in JBIG2 decoding</p>
 <h2>SYNOPSIS</h2>
<pre><code>jbig2dec [options] file.jbig2
jbig2dec [options] global-stream page-stream</code></pre><h2>DESCRIPTION</h2>
<p>The <b>jbig2dec</b> command converts JBIG2 files to png or pbm files.</p>
<p>When passed a single <i>file</i> argument it is interpreted as a JBIG2 file stream, with either sequential or random-access organization.</p>
<p>When passed two stream arguments, they are interpreted as the global and page-specific portions of an embedded organization, as used in PDF. If a particular page references no global segment stream, /dev/null can be passed for the <i>global-stream</i> argument to request the embedded parser.</p>
 <h2>OPTIONS</h2>
<p>The options are as follows:</p>
<dl> 
<dt><b>-e</b>, <b>--embedded</b></dt> 
<dd>Expect embedded bit stream without file header.</dd> 
<dt><b>-o</b><i> file</i><b>, --output</b><i> file</i></dt> 
<dd>Store the decoded output in <i>file</i>. Defaults to the input with a different extension. Set to <i>-</i> for standard output.</dd> 
<dt><b>-t</b><i> type</i><b>, --format</b><i> type</i></dt> 
<dd>Force a particular output file format. Supported are <i>png</i> and <i>pbm</i>.</dd> 
<dt><b>-d</b>, <b>--dump</b></dt> 
<dd>Print the structure of the JBIG2 file rather than explicitly decoding it.</dd> 
<dt><b>-m</b>, <b>--hash</b></dt> 
<dd>Print a hash of the decoded document.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress warnings and other diagnostic output.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Report additional information about the decoding process. Pass just <b>-v</b> for information about the file as it's being decoded. This is the same as <b>--verbose=2</b>. Pass <b>--verbose=3</b> or higher for debugging information.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show program version information.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show usage summary.  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://bugs.ghostscript.com</p>
<p>Contact the developers on Discord: https://discord.gg/taPnFQp5gb or via the mailing list &lt;gs-devel@ghostscript.com&gt;.</p>
 <h2>AUTHOR</h2>
<p>This manpage was initially written by Sebastian Rasmussen &lt;sebras@gmail.com&gt; for jbig2dec and the Debian Project.</p>
