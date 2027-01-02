---
title: "dune-trace(1)"
name: "dune-trace"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-trace/"
description: "dune-trace – Commands to view dune's event trace"
---

<p>dune-trace – Commands to view dune's event trace</p> <h2>SYNOPSIS</h2>
<pre><code>dune trace COMMAND …</code></pre><h2>COMMANDS</h2>
<dl> 
<dt><b>cat</b> [<i>OPTION</i>]…</dt> 
 
<dt><b>commands</b> [<b>--trace-file</b>=<i>FILE</i>] [<i>OPTION</i>]…</dt> 
<dd>Display executed processes in shell format</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>dune trace</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dune(1)</p>
