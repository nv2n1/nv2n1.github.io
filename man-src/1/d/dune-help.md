---
title: "dune-help(1)"
name: "dune-help"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-help/"
description: "dune-help – Additional Dune help."
---

<p>dune-help – Additional Dune help.</p> <h2>SYNOPSIS</h2>
<pre><code>dune help [--build-info] [--man-format=FMT] [OPTION]… [TOPIC]</code></pre><h2>DESCRIPTION</h2>
<p><b>dune help TOPIC</b> provides additional help on the given topic. The following topics are available:</p>
<dl> 
<dt><b>config</b></dt> 
<dd>dune-config</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--build-info</b></dt> 
<dd>Show build information.</dd> 
<dt><b>--man-format</b>=<i>FMT</i> (absent=<b>pager</b>)</dt> 
<dd>Show output in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>dune help</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>These environment variables affect the execution of <b>help</b>:</p>
<dl> 
<dt><b>CLICOLOR</b></dt> 
<dd>If different than <b>0</b>, ANSI colors are supported and should be used when the program isn't piped. If equal to <b>0</b>, don't output ANSI color escape codes</dd> 
<dt><b>CLICOLOR_FORCE</b></dt> 
<dd>If different than <b>0</b>, ANSI colors should be enabled no matter what.</dd> 
<dt><b>DUNE_CACHE_ROOT</b></dt> 
<dd>If set, determines the location of all the different caches used by dune.</dd>
</dl> <h2>BUGS</h2>
<p>Check bug reports at https://github.com/ocaml/dune/issues</p> <h2>SEE ALSO</h2>
<p>dune(1)</p>
