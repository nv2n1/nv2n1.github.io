---
title: "dune-cache(1)"
name: "dune-cache"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-cache/"
description: "dune-cache – Manage Dune's shared cache of build artifacts."
---

<p>dune-cache – Manage Dune's shared cache of build artifacts.</p> <h2>SYNOPSIS</h2>
<pre><code>dune cache COMMAND …</code></pre><h2>DESCRIPTION</h2>
<p>Dune can share build artifacts between workspaces. We currently only support a few subcommands; however, we plan to provide more functionality soon.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>clear</b> [<i>OPTION</i>]…</dt> 
<dd>Clear the Dune cache.</dd> 
<dt><b>size</b> [<b>--machine-readable</b>] [<i>OPTION</i>]…</dt> 
<dd>Query the size of the Dune cache.</dd> 
<dt><b>trim</b> [<b>--size</b>=<i>BYTES</i>] [<b>--trimmed-size</b>=<i>BYTES</i>] [<i>OPTION</i>]…</dt> 
<dd>Trim the Dune cache.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>dune cache</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dune(1)</p>
