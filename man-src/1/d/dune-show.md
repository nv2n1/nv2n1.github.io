---
title: "dune-show(1)"
name: "dune-show"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-show/"
description: "dune-show – Command group for showing information about the workspace"
---

<p>dune-show – Command group for showing information about the workspace</p> <h2>SYNOPSIS</h2>
<pre><code>dune show COMMAND …</code></pre><h2>COMMANDS</h2>
<dl> 
<dt><b>aliases</b> [<i>OPTION</i>]… [<i>DIR</i>]…</dt> 
<dd>Print aliases in a given directory. Works similarly to ls.</dd> 
<dt><b>contexts</b> [<i>OPTION</i>]…</dt> 
<dd>List the build contexts available in the workspace.</dd> 
<dt><b>depexts</b> [<i>OPTION</i>]…</dt> 
<dd>Print the list of all the available depexts</dd> 
<dt><b>env</b> [<i>OPTION</i>]… [<i>PATH</i>]</dt> 
<dd>Print the environment of a directory.</dd> 
<dt><b>external-lib-deps</b> [<i>OPTION</i>]…</dt> 
<dd>Print out external libraries needed to build the project. It's an approximated set of libraries.</dd> 
<dt><b>installed-libraries</b> [<i>OPTION</i>]…</dt> 
<dd>Print out libraries installed on the system.</dd> 
<dt><b>location</b> [<i>OPTION</i>]… <i>PROG</i></dt> 
<dd>Print the path to the executable using the same resolution logic as [dune exec].</dd> 
<dt><b>opam-files</b> [<i>OPTION</i>]…</dt> 
<dd>Print information about the opam files that have been discovered.</dd> 
<dt><b>package-entries</b> [<i>OPTION</i>]…</dt> 
<dd>prints information about the entries per package.</dd> 
<dt><b>pkg</b> <i>COMMAND</i> …</dt> 
<dd>Subcommands related to package management</dd> 
<dt><b>pp</b> [<i>OPTION</i>]… <i>FILE</i></dt> 
<dd>Build a given FILE and print the preprocessed output.</dd> 
<dt><b>rules</b> [<i>OPTION</i>]… [<i>TARGET</i>]…</dt> 
<dd>Dump rules.</dd> 
<dt><b>targets</b> [<i>OPTION</i>]… [<i>DIR</i>]…</dt> 
<dd>Print targets in a given directory. Works similarly to ls.</dd> 
<dt><b>tests</b> [<i>OPTION</i>]…</dt> 
<dd>Print out the tests defined in the project. The output format of this command is experimental and is subject to change without warning</dd> 
<dt><b>workspace</b> [<i>OPTION</i>]… [<i>DIRS</i>]…</dt> 
<dd>Print a description of the workspace's structure. If some directories DIRS are provided, then only those directories of the workspace are considered.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>dune show</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dune(1)</p>
