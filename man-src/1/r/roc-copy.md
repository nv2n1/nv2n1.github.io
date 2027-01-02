---
title: "roc-copy(1)"
name: "roc-copy"
section: "1"
letter: "r"
url: "/docs/linux/man/1-roc-copy/"
description: "roc-copy – copy local audio"
---

<p>roc-copy – copy local audio</p> <h2>SYNOPSIS</h2>
<pre><code>roc-copy OPTIONS</code></pre><h2>DESCRIPTION</h2>
<p>Read audio stream from a file, transform it, and and write it to a another file.</p> <h3>Options</h3> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Increase verbosity level (may be used multiple times)</dd> 
<dt><b>-L<b>,</b><b> --list-supported</b></b></dt> 
<dd>list supported schemes and formats</dd> 
<dt><b>-i<b>,</b><b></b></b><i><b>--input</b><b>=</b></i><b><b>FILE_URI</b></b></dt> 
<dd>Input file URI</dd> 
<dt><b>-o<b>,</b><b></b></b><i><b>--output</b><b>=</b></i><b><b>FILE_URI</b></b></dt> 
<dd>Output file URI</dd> 
<dt><b>--input-format<b>=</b></b><i><b>FILE_FORMAT</b></i></dt> 
<dd>Force input file format</dd> 
<dt><b>--output-format<b>=</b></b><i><b>FILE_FORMAT</b></i></dt> 
<dd>Force output file format</dd> 
<dt><b>--frame-len<b>=</b></b><i><b>TIME</b></i></dt> 
<dd>Duration of the internal frames, TIME units</dd> 
<dt><b>-r<b>,</b><b></b></b><i><b>--rate</b><b>=</b></i><b><b>INT</b></b></dt> 
<dd>Output sample rate, Hz</dd> 
<dt><b>--resampler-backend<b>=</b></b><i><b>ENUM</b></i></dt> 
<dd>Resampler backend (possible values=&quot;default&quot;, &quot;builtin&quot;, &quot;speex&quot;, &quot;speexdec&quot; default=`default')</dd> 
<dt><b>--resampler-profile<b>=</b></b><i><b>ENUM</b></i></dt> 
<dd>Resampler profile (possible values=&quot;low&quot;, &quot;medium&quot;, &quot;high&quot; default=`medium')</dd> 
<dt><b>--profiling</b></dt> 
<dd>Enable self profiling (default=off)</dd> 
<dt><b>--color<b>=</b></b><i><b>ENUM</b></i></dt> 
<dd>Set colored logging mode for stderr output (possible values=&quot;auto&quot;, &quot;always&quot;, &quot;never&quot; default=`auto')</dd>
</dl><h3>File URI</h3>
<p><b>--input</b> and <b>--output</b> options require a file URI in one of the following forms:</p> <ul> <li><b>file:///ABS/PATH</b> -- absolute file path</li> <li><b>file://localhost/ABS/PATH</b> -- absolute file path (alternative form; only &quot;localhost&quot; host is supported)</li> <li><b>file:/ABS/PATH</b> -- absolute file path (alternative form)</li> <li><b>file:REL/PATH</b> -- relative file path</li> <li><b>file://-</b> -- stdout</li> <li><b>file:-</b> -- stdout (alternative form)</li>
</ul><p>Examples:</p> <ul> <li><b>file:///home/user/test.wav</b></li> <li><b>file://localhost/home/user/test.wav</b></li> <li><b>file:/home/user/test.wav</b></li> <li><b>file:./test.wav</b></li> <li><b>file:-</b></li>
</ul><p>The list of supported file formats can be retrieved using <b>--list-supported</b> option.</p>
<p>If the <b>--output</b> is omitted, the conversion results are discarded.</p>
<p>The <b>--input-format</b> and <b>--output-format</b> options can be used to force the file format. If the option is omitted, the file format is auto-detected. This option is always required for stdin or stdout.</p>
<p>The path component of the provided URI is <i>percent-decoded</i>. For convenience, unencoded characters are allowed as well, except that <b>%</b> should be always encoded as <b>%25</b>.</p>
<p>For example, the file named <b>/foo/bar%/[baz]</b> may be specified using either of the following URIs: <b>file:///foo%2Fbar%25%2F%5Bbaz%5D</b> and <b>file:///foo/bar%25/[baz]</b>.</p> <h3>Time units</h3> <dl> 
<dt><b><i>TIME</i> should have one of the following forms:</b></dt> 
<dd>123ns; 1.23us; 1.23ms; 1.23s; 1.23m; 1.23h;</dd>
</dl><h2>EXAMPLES</h2>
<p>Convert sample rate to 48k:</p> 
<pre>$ roc-copy -vv --rate=48000 -i file:input.wav -o file:output.wav
</pre>
<p>Drop output results (useful for benchmarking):</p> 
<pre>$ roc-copy -vv --rate=48000 -i file:input.wav
</pre>
<p>Input from stdin, output to stdout:</p> 
<pre>$ roc-copy -vv --input-format=wav -i file:- \
    --output-format=wav -o file:- &gt;./output.wav &lt;./input.wav
</pre>
<h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables are supported:</p> <dl> 
<dt><b>NO_COLOR</b></dt> 
<dd>By default, terminal coloring is automatically detected. This environment variable can be set to a non-empty string to disable terminal coloring. It has lower precedence than <b>--color</b> option.</dd> 
<dt><b>FORCE_COLOR</b></dt> 
<dd>By default, terminal coloring is automatically detected. This environment variable can be set to a positive integer to enable/force terminal coloring. It has lower precedence than <b>NO_COLOR</b> variable and <b>--color</b> option.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>roc-recv(1)</b>, <b>roc-send(1)</b>, the Roc web site at <i>https://roc-streaming.org/</i></p> <h2>BUGS</h2>
<p>Please report any bugs found via GitHub (<i>https://github.com/roc-streaming/roc-toolkit/</i>).</p> <h2>AUTHORS</h2>
<p>See authors page on the website for a list of maintainers and contributors (<i>https://roc-streaming.org/toolkit/docs/about_project/authors.html</i>).</p> <h2>COPYRIGHT</h2>
<p>2024, Roc Streaming authors</p>
