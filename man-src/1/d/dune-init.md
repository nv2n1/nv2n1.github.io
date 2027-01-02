---
title: "dune-init(1)"
name: "dune-init"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dune-init/"
description: "dune-init – Command group for initializing Dune components."
---

<p>dune-init – Command group for initializing Dune components.</p> <h2>SYNOPSIS</h2>
<p>dune init project NAME [PATH] [OPTION]...</p><p>dune init executable NAME [PATH] [OPTION]...</p><p>dune init library NAME [PATH] [OPTION]...</p><p>dune init test NAME [PATH] [OPTION]...</p><p>dune init start-file [PATH]</p><h2>DESCRIPTION</h2>
<p><b>dune init COMPONENT NAME [PATH] [OPTION]...</b> initializes a new dune configuration for a component of the kind specified by the subcommand <b>COMPONENT</b>, named <b>NAME</b>, with fields determined by the supplied <b>OPTION</b>s.</p>
<p>Run a subcommand with <b> --help</b> for for details on it's supported arguments</p>
<p>If the optional <b>PATH</b> is provided, it must be a path to a directory, and the component will be created there. Otherwise, it is created in a child of the current working directory, called <b> NAME</b>. To initialize a component in the current working directory, use `.` as the <b>PATH</b>.</p>
<p>Any prefix of a <b>COMMAND</b>'s name can be supplied in place of full name (as illustrated in the synopsis).</p>
<p>For more details, see https://dune.readthedocs.io/en/stable/usage.html#initializing-components</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>executable</b> [<i>OPTION</i>]… <i>NAME</i> [<i>PATH</i>]</dt> 
<dd>A binary executable.</dd> 
<dt><b>library</b> [<i>OPTION</i>]… <i>NAME</i> [<i>PATH</i>]</dt> 
<dd>An OCaml library.</dd> 
<dt><b>project</b> [<i>OPTION</i>]… <i>NAME</i> [<i>PATH</i>]</dt> 
<dd>A project is a predefined composition of components arranged in a standard directory structure. The kind of project initialized is determined by the value of the <b>--kind</b> flag and defaults to an executable project, composed of a library, an executable, and a test component.</dd> 
<dt><b>start-file</b> [<i>OPTION</i>]… [<i>PATH</i>]</dt> 
<dd>Write the standard start/dune file.</dd> 
<dt><b>test</b> [<i>OPTION</i>]… <i>NAME</i> [<i>PATH</i>]</dt> 
<dd>A test harness. (For inline tests, use the <b>--inline-tests</b> flag along with the other component kinds.)</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>--help</b>[=<i>FMT</i>] (default=<b>auto</b>)</dt> 
<dd>Show this help in format <i>FMT</i>. The value <i>FMT</i> must be one of <b>auto</b>, <b>pager</b>, <b>groff</b> or <b>plain</b>. With <b>auto</b>, the format is <b>pager</b> or <b>plain</b> whenever the <b>TERM</b> env var is <b>dumb</b> or undefined.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>dune init</b> exits with:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>1</dt> 
<dd>if an error happened.</dd> 
<dt>130</dt> 
<dd>if it was interrupted by a signal.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>1.</dt> 
<dd>Generate a project skeleton for an executable named `myproj' in a new directory named `myproj', depending on the bos library and using inline tests along with ppx_inline_test:</dd>
</dl>

<pre>      dune init project myproj --libs bos --ppx ppx_inline_test --inline-tests</pre>
<dl> 
<dt>2.</dt> 
<dd>Configure an executable component named `myexe' in a dune file in the current directory:</dd>
</dl>

<pre>      dune init executable myexe</pre>
<dl> 
<dt>3.</dt> 
<dd>Configure a library component named `mylib' in a dune file in the ./src directory depending on the core and cmdliner libraries, the ppx_let and ppx_inline_test preprocessors, and declared as using inline tests:</dd>
</dl>

<pre>      dune init library mylib src --libs core,cmdliner --ppx ppx_let,ppx_inline_test --inline-tests</pre>
<dl> 
<dt>4.</dt> 
<dd>Configure a test component named `mytest' in a dune file in the ./test directory that depends on `mylib':</dd>
</dl>

<pre>      dune init test mytest test --libs mylib</pre>
<dl> 
<dt>5.</dt> 
<dd>Write the standard `start/dune` helper file:</dd>
</dl>

<pre>      dune init start-file</pre> <h2>SEE ALSO</h2>
<p>dune(1)</p>
