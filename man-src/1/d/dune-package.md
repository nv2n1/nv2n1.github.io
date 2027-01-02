---
title: "dune-package(1)"
name: "dune-package"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-package/"
description: "dune-package – Experimental package management"
---

<p>dune-package – Experimental package management</p> <h2>SYNOPSIS</h2>
<pre><code>dune package COMMAND …</code></pre><h2>DESCRIPTION</h2>
<p>Commands for OCaml package management</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>enabled</b> [<i>OPTION</i>]…</dt> 
<dd>Check if the project indicates that dune's package management features should be enabled. Exits with 0 if package management is enabled and 1 otherwise.</dd> 
<dt><b>lock</b> [<i>OPTION</i>]… [<i>LOCKDIRS</i>]…</dt> 
<dd>Create a lockfile</dd> 
<dt><b>outdated</b> [<i>OPTION</i>]… [<i>LOCKDIRS</i>]…</dt> 
<dd>Check for outdated packages</dd> 
<dt><b>print-digest</b> [<i>OPTION</i>]… <i>PACKAGE</i></dt> 
<dd>Print the digest of a package in the project's lockdir.</dd> 
<dt><b>print-solver-env</b> [<i>OPTION</i>]… [<i>LOCKDIRS</i>]…</dt> 
<dd>Print a description of the environment that would be used to solve dependencies and then exit without attempting to solve the dependencies or generate the lockfile. Intended to be used to debug situations where no solution can be found to a project's dependencies.</dd> 
<dt><b>search</b> [<i>OPTION</i>]… [<i>QUERY</i>]</dt> 
<dd>Search for packages through repositories in workspace.</dd> 
<dt><b>validate-lockdir</b> [<i>OPTION</i>]… [<i>LOCKDIRS</i>]…</dt> 
<dd>Validate that a lockdir contains a solution for local packages</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>These options are common to all commands.</p>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>MORE HELP</h2>
<p>Use `<b>dune</b> <i>COMMAND</i> --help' for help on a single command.</p> <h2>EXIT STATUS</h2>
<p><b>dune package</b> exits with:</p>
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
