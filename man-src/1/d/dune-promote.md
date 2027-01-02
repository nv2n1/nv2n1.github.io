---
title: "dune-promote(1)"
name: "dune-promote"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-promote/"
description: "dune-promote – An alias for promotion apply."
---

<p>dune-promote – An alias for <b>promotion apply</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>dune promote [--build-info] [--file] [OPTION]… [FILE]…</code></pre><h2>DESCRIPTION</h2>
<p><b>dune</b><b> promote</b> is an alias for <b>dune</b><b> promotion apply</b>.</p>
<p>See <b>dune</b><b> promotion apply --help</b> for details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--build-info</b></dt> 
<dd>Show build information.</dd> 
<dt><b>--file</b></dt> 
<dd>Require each FILE argument to match exactly.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>These options are common to all commands.</p>
<dl> 
<dt><b>--debug-backtraces</b></dt> 
<dd>Always print exception backtraces.</dd> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>MORE HELP</h2>
<p>Use `<b>dune</b> <i>COMMAND</i> --help' for help on a single command.</p> <h2>EXIT STATUS</h2>
<p><b>dune promote</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>BUGS</h2>
<p>Check bug reports at https://github.com/ocaml/dune/issues</p> <h2>SEE ALSO</h2>
<p>dune(1)</p>
