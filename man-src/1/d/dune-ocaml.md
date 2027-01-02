---
title: "dune-ocaml(1)"
name: "dune-ocaml"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-ocaml/"
description: "dune-ocaml – Command group related to OCaml."
---

<p>dune-ocaml – Command group related to OCaml.</p> <h2>SYNOPSIS</h2>
<pre><code>dune ocaml COMMAND …</code></pre><h2>COMMANDS</h2>
<dl> 
<dt><b>doc</b> [<i>OPTION</i>]…</dt> 
<dd>Build and view the documentation of an OCaml project</dd> 
<dt><b>dump-dot-merlin</b> [<i>OPTION</i>]… [<i>PATH</i>]</dt> 
<dd>Print Merlin configuration</dd> 
<dt><b>merlin</b> <i>COMMAND</i> …</dt> 
<dd>Command group related to merlin</dd> 
<dt><b>ocaml-merlin</b> [<i>OPTION</i>]…</dt> 
<dd>Start a merlin configuration server.</dd> 
<dt><b>top</b> [<i>OPTION</i>]… [<i>DIR</i>]</dt> 
<dd>Print a list of toplevel directives for including directories and loading cma files.</dd> 
<dt><b>top-module</b> [<i>OPTION</i>]… <i>MODULE</i></dt> 
<dd>Print a list of toplevel directives for loading a module into the topevel.</dd> 
<dt><b>utop</b> [<i>OPTION</i>]… [<i>DIR</i>] [<i>ARGS</i>]…</dt> 
<dd>Load library in utop.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>dune ocaml</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dune(1)</p>
