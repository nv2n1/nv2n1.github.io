---
title: "opam-help(1)"
name: "opam-help"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opam-help/"
description: "opam-help – Display help about opam and opam commands."
---

<p>opam-help – Display help about opam and opam commands.</p> <h2>SYNOPSIS</h2>
<pre><code>opam help [--man-format=FMT] [OPTION]… [TOPIC]</code></pre><h2>DESCRIPTION</h2>
<p>Prints help about opam commands.</p>
<p>Use `<b>opam</b> help topics' to get the full list of help topics.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>TOPIC</i></dt> 
<dd>The topic to get help on.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--man-format</b>=<i>FMT</i> (absent=<b>pager</b>)</dt> 
<dd>Show output in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>opam help</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>123</dt> 
<dd>on indiscriminate errors reported on standard error.</dd> 
<dt>124</dt> 
<dd>on command line parsing errors.</dd> 
<dt>125</dt> 
<dd>on unexpected internal errors (bugs).</dd>
</dl> <h2>SEE ALSO</h2>
<p>opam(1)</p>
