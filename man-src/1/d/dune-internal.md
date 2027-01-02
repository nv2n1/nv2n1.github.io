---
title: "dune-internal(1)"
name: "dune-internal"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-internal/"
description: "dune-internal"
---

<p>dune-internal</p> <h2>SYNOPSIS</h2>
<pre><code>dune internal COMMAND …</code></pre><h2>COMMANDS</h2>
<dl> 
<dt><b>bootstrap-info</b> [<i>OPTION</i>]…</dt> 
<dd>Print the generated bootstrap info for Dune itself.</dd> 
<dt><b>digest-db</b> <i>COMMAND</i> …</dt> 
<dd>Inspect Dune's persistent digest database.</dd> 
<dt><b>dump</b> [<i>OPTION</i>]… <i>FILE</i></dt> 
<dd>Dump the contents of a file stored in Dune's persistent database.</dd> 
<dt><b>latest-lang-version</b> [<i>OPTION</i>]…</dt> 
 
<dt><b>sexp-pp</b> [<b>--format</b>=<i>FORMAT</i>] [<i>OPTION</i>]… [<i>FILE</i>]</dt> 
<dd>Pretty print s-expressions read from stdin or a file.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>dune internal</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dune(1)</p>
