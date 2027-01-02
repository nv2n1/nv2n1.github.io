---
title: "dune(1)"
name: "dune"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune/"
description: "dune – composable build system for OCaml"
---

<p>dune – composable build system for OCaml</p> <h2>SYNOPSIS</h2>
<p>dune build [--watch]</p><p>dune runtest [--watch]</p><p>dune exec NAME</p><p>dune utop [DIR]</p><p>dune install</p><p>dune init project NAME [PATH] [--libs=l1,l2 --ppx=p1,p2 --inline-tests]</p><h2>DESCRIPTION</h2>
<p>Dune is a build system designed for OCaml projects only. It focuses on providing the user with a consistent experience and takes care of most of the low-level details of OCaml compilation. All you have to do is provide a description of your project and Dune will do the rest.</p>
<p>The scheme it implements is inspired from the one used inside Jane Street and adapted to the open source world. It has matured over a long time and is used daily by hundreds of developers, which means that it is highly tested and productive.</p> <h2>COMMAND ALIASES</h2>
<dl> 
<dt><b>printenv</b> [<i>OPTION</i>]… [<i>PATH</i>]</dt> 
<dd>An alias for <b>env</b>.</dd> 
<dt><b>promote</b> [<b>--build-info</b>] [<b>--file</b>] [<i>OPTION</i>]… [<i>FILE</i>]…</dt> 
<dd>An alias for <b>promotion apply</b>.</dd> 
<dt><b>test</b> [<i>OPTION</i>]… [<i>TEST</i>]…</dt> 
<dd>An alias for <b>runtest</b>.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>build</b> [<i>OPTION</i>]… [<i>TARGET</i>]…</dt> 
<dd>Build the given targets, or the default ones if none are given.</dd> 
<dt><b>cache</b> <i>COMMAND</i> …</dt> 
<dd>Manage Dune's shared cache of build artifacts.</dd> 
<dt><b>clean</b> [<i>OPTION</i>]… [<i>PATH</i>]…</dt> 
<dd>Clean the project.</dd> 
<dt><b>describe</b> [<i>COMMAND</i>] …</dt> 
<dd>Describe the workspace.</dd> 
<dt><b>diagnostics</b> [<i>OPTION</i>]…</dt> 
<dd>Fetch and return errors from the current build.</dd> 
<dt><b>exec</b> [<i>OPTION</i>]… <i>PROG</i> [<i>ARGS</i>]…</dt> 
<dd>Execute a command in a similar environment as if installation was performed.</dd> 
<dt><b>external-lib-deps</b> [<i>OPTION</i>]… [<i>TARGET</i>]…</dt> 
<dd>Moved to dune describe external-lib-deps.</dd> 
<dt><b>fmt</b> [<i>OPTION</i>]…</dt> 
<dd>Format source code.</dd> 
<dt><b>format-dune-file</b> [<i>OPTION</i>]… [<i>FILE</i>]</dt> 
<dd>Format dune files.</dd> 
<dt><b>help</b> [<b>--build-info</b>] [<b>--man-format</b>=<i>FMT</i>] [<i>OPTION</i>]… [<i>TOPIC</i>]</dt> 
<dd>Additional Dune help.</dd> 
<dt><b>init</b> <i>COMMAND</i> …</dt> 
<dd>Command group for initializing Dune components.</dd> 
<dt><b>install</b> [<i>OPTION</i>]… [<i>PACKAGE</i>]…</dt> 
<dd>Install packages defined in the workspace.</dd> 
<dt><b>installed-libraries</b> [<i>OPTION</i>]…</dt> 
<dd>Print out libraries installed on the system.</dd> 
<dt><b>internal</b> <i>COMMAND</i> …</dt> 
 
<dt><b>monitor</b> [<i>OPTION</i>]…</dt> 
<dd>Connect to a Dune RPC server and monitor it.</dd> 
<dt><b>ocaml</b> <i>COMMAND</i> …</dt> 
<dd>Command group related to OCaml.</dd> 
<dt><b>ocaml-merlin</b> [<i>OPTION</i>]…</dt> 
<dd>Start a merlin configuration server.</dd> 
<dt><b>package</b> <i>COMMAND</i> …</dt> 
<dd>Experimental package management</dd> 
<dt><b>pkg</b> <i>COMMAND</i> …</dt> 
<dd>Experimental package management</dd> 
<dt><b>promotion</b> <i>COMMAND</i> …</dt> 
<dd>Control how changes are propagated back to source code.</dd> 
<dt><b>rocq</b> <i>COMMAND</i> …</dt> 
<dd>Command group related to Rocq.</dd> 
<dt><b>rpc</b> <i>COMMAND</i> …</dt> 
<dd>Dune's RPC mechanism. Experimental.</dd> 
<dt><b>rules</b> [<i>OPTION</i>]… [<i>TARGET</i>]…</dt> 
<dd>Dump rules.</dd> 
<dt><b>runtest</b> [<i>OPTION</i>]… [<i>TEST</i>]…</dt> 
<dd>Run tests.</dd> 
<dt><b>show</b> <i>COMMAND</i> …</dt> 
<dd>Command group for showing information about the workspace</dd> 
<dt><b>shutdown</b> [<i>OPTION</i>]…</dt> 
<dd>Cancel and shutdown any builds in the current workspace.</dd> 
<dt><b>subst</b> [<b>--build-info</b>] [<i>OPTION</i>]…</dt> 
<dd>Substitute watermarks in source files.</dd> 
<dt><b>tools</b> <i>COMMAND</i> …</dt> 
<dd>Command group for wrapped tools.</dd> 
<dt><b>top</b> [<i>OPTION</i>]… [<i>DIR</i>]</dt> 
<dd>Print a list of toplevel directives for including directories and loading cma files.</dd> 
<dt><b>trace</b> <i>COMMAND</i> …</dt> 
<dd>Commands to view dune's event trace</dd> 
<dt><b>uninstall</b> [<i>OPTION</i>]… [<i>PACKAGE</i>]…</dt> 
<dd>Uninstall packages defined in the workspace.</dd> 
<dt><b>upgrade</b> [<i>OPTION</i>]…</dt> 
<dd>Upgrade projects across major Dune versions.</dd> 
<dt><b>utop</b> [<i>OPTION</i>]… [<i>DIR</i>] [<i>ARGS</i>]…</dt> 
<dd>Load library in utop.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>These options are common to all commands.</p>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>MORE HELP</h2>
<p>Use `<b>dune</b> <i>COMMAND</i> --help' for help on a single command.</p> <h2>EXIT STATUS</h2>
<p><b>dune</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>These environment variables affect the execution of <b>dune</b>:</p>
<dl> 
<dt><b>CLICOLOR</b></dt> 
<dd>If different than <b>0</b>, ANSI colors are supported and should be used when the program isn't piped. If equal to <b>0</b>, don't output ANSI color escape codes</dd> 
<dt><b>CLICOLOR_FORCE</b></dt> 
<dd>If different than <b>0</b>, ANSI colors should be enabled no matter what.</dd> 
<dt><b>DUNE_CACHE_ROOT</b></dt> 
<dd>If set, determines the location of all the different caches used by dune.</dd>
</dl> <h2>BUGS</h2>
<p>Check bug reports at https://github.com/ocaml/dune/issues</p> <h2>EXAMPLES</h2>
<dl> 
<dt>1.</dt> 
<dd>Initialise a new project named `foo':</dd>
</dl>

<pre>      dune init project foo</pre>
<dl> 
<dt>2.</dt> 
<dd>Build all targets in the current source tree:</dd>
</dl>

<pre>      dune build</pre>
<dl> 
<dt>3.</dt> 
<dd>Run the executable named `bar':</dd>
</dl>

<pre>      dune exec bar</pre>
<dl> 
<dt>4.</dt> 
<dd>Run all tests in the current source tree:</dd>
</dl>

<pre>      dune runtest</pre>
<dl> 
<dt>5.</dt> 
<dd>Install all components defined in the project:</dd>
</dl>

<pre>      dune install</pre>
<dl> 
<dt>6.</dt> 
<dd>Remove all build artefacts:</dd>
</dl>

<pre>      dune clean</pre>
