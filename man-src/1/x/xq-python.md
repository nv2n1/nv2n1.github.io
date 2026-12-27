---
title: "xq-python(1)"
name: "xq-python"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xq-python/"
description: "xq – Command-line XML processor – jq wrapper for XML documents"
---

<p>xq – Command-line XML processor - jq wrapper for XML documents</p> <h2>SYNOPSIS</h2>
<pre><code>jq [options] &lt;jq filter&gt; [file...]</code></pre><h2>DESCRIPTION</h2>
<p>usage: xq [options] &lt;jq filter&gt; [input file...]</p>
<dl> 
 
<dd>[--version] [jq_filter] [files ...]</dd>
</dl>
<p>xq: Command-line XML processor - jq wrapper for XML documents</p>
<p>xq transcodes XML documents to JSON and passes them to jq. See https://github.com/kislyuk/xq for more information.</p> <h3>positional arguments:</h3>
<dl> 
 
<dd>jq_filter files</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--xml-output</b>, <b>-x</b></dt> 
<dd>Transcode jq JSON output back into XML and emit it</dd> 
<dt><b>--xml-item-depth</b> 123</dt> 
<dd>Specify depth of items to emit (default 0; use a positive integer to stream large docs)</dd> 
<dt><b>--xml-dtd</b></dt> 
<dd>Preserve XML Document Type Definition (disables streaming of multiple docs)</dd> 
<dt><b>--xml-root</b> XML_ROOT</dt> 
<dd>When transcoding back to XML, envelope the output in an element with this name</dd> 
<dt><b>--xml-force-list</b> ELT</dt> 
<dd>Emit a list for elements with this name even if they occur only once (option can repeat)</dd> 
<dt><b>--in-place</b>, <b>-i</b></dt> 
<dd>Edit files in place (no backup - use caution)</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>
<p>jq - commandline JSON processor [version 1.8.1]</p>
<dl> 
 
<dd>jq [options] <b>--args</b> &lt;jq filter&gt; [strings...] jq [options] <b>--jsonargs</b> &lt;jq filter&gt; [JSON_TEXTS...]</dd>
</dl>
<p>jq is a tool for processing JSON inputs, applying the given filter to its JSON text inputs and producing the filter's results as JSON on standard output.</p>
<p>The simplest filter is ., which copies jq's input to its output unmodified except for formatting. For more advanced filters see the <a href="/docs/linux/man/1-jq/">jq</a>(1) manpage (&quot;man jq&quot;) and/or https://jqlang.org/.</p>
<p>Example:</p>
<dl> 
 
<dd>$ echo '{&quot;foo&quot;: 0}' | jq .</dd> 
 
<dd>{</dd> 
 
<dd>&quot;foo&quot;: 0</dd> 
 
<dd>}</dd>
</dl> <h3>Command options:</h3>
<dl> 
<dt><b>-n</b>, <b>--null-input</b></dt> 
<dd>use `null` as the single input value;</dd> 
<dt><b>-R</b>, <b>--raw-input</b></dt> 
<dd>read each line as string instead of JSON;</dd> 
<dt><b>-s</b>, <b>--slurp</b></dt> 
<dd>read all inputs into an array and use it as the single input value;</dd> 
<dt><b>-c</b>, <b>--compact-output</b></dt> 
<dd>compact instead of pretty-printed output;</dd> 
<dt><b>-r</b>, <b>--raw-output</b></dt> 
<dd>output strings without escapes and quotes;</dd> 
<dt><b>--raw-output0</b></dt> 
<dd>implies <b>-r</b> and output NUL after each output;</dd> 
<dt><b>-j</b>, <b>--join-output</b></dt> 
<dd>implies <b>-r</b> and output without newline after each output;</dd> 
<dt><b>-a</b>, <b>--ascii-output</b></dt> 
<dd>output strings by only ASCII characters using escape sequences;</dd> 
<dt><b>-S</b>, <b>--sort-keys</b></dt> 
<dd>sort keys of each object on output;</dd> 
<dt><b>-C</b>, <b>--color-output</b></dt> 
<dd>colorize JSON output;</dd> 
<dt><b>-M</b>, <b>--monochrome-output</b></dt> 
<dd>disable colored output;</dd> 
<dt><b>--tab</b></dt> 
<dd>use tabs for indentation;</dd> 
<dt><b>--indent</b> n</dt> 
<dd>use n spaces for indentation (max 7 spaces);</dd> 
<dt><b>--unbuffered</b></dt> 
<dd>flush output stream after each output;</dd> 
<dt><b>--stream</b></dt> 
<dd>parse the input value in streaming fashion;</dd> 
<dt><b>--stream-errors</b></dt> 
<dd>implies <b>--stream</b> and report parse error as an array;</dd> 
<dt><b>--seq</b></dt> 
<dd>parse input/output as application/json-seq;</dd> 
<dt><b>-f</b>, <b>--from-file</b></dt> 
<dd>load the filter from a file;</dd> 
<dt><b>-L</b>, <b>--library-path</b> dir</dt> 
<dd>search modules from the directory;</dd> 
<dt><b>--arg</b> name value</dt> 
<dd>set $name to the string value;</dd> 
<dt><b>--argjson</b> name value</dt> 
<dd>set $name to the JSON value;</dd> 
<dt><b>--slurpfile</b> name file set $name to an array of JSON values read</dt> 
<dd>from the file;</dd> 
<dt><b>--rawfile</b> name file</dt> 
<dd>set $name to string contents of file;</dd> 
<dt><b>--args</b></dt> 
<dd>consume remaining arguments as positional string values;</dd> 
<dt><b>--jsonargs</b></dt> 
<dd>consume remaining arguments as positional JSON values;</dd> 
<dt><b>-e</b>, <b>--exit-status</b></dt> 
<dd>set exit status code based on the output;</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>show the version;</dd> 
<dt><b>--build-configuration</b></dt> 
<dd>show jq's build configuration;</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show the help;</dd> 
<dt><b>--</b></dt> 
<dd>terminates argument processing;</dd>
</dl>
<p>Named arguments are also available as $ARGS.named[], while positional arguments are available as $ARGS.positional[].</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>xq</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>xq</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info xq</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
