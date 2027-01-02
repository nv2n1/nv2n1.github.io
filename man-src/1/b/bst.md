---
title: "bst(1)"
name: "bst"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst/"
description: "bst – Build and manipulate BuildStream projects"
---

<p>bst – Build and manipulate BuildStream projects</p> <h2>SYNOPSIS</h2>
<pre><code>bst [OPTIONS] COMMAND [ARGS]...</code></pre><h2>DESCRIPTION</h2>
<p>Build and manipulate BuildStream projects</p>
<p> <br/> Most of the main options override options in the <br/> user preferences configuration file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
 
<dt><b>-c,</b> --config FILE</dt> 
<dd>Configuration file to use</dd> 
<dt><b>-C,</b> --directory DIRECTORY</dt> 
<dd>Project directory (default: current directory)</dd> 
<dt><b>--on-error</b> [continue|quit|terminate]</dt> 
<dd>What to do when an error is encountered</dd> 
<dt><b>--fetchers</b> INTEGER</dt> 
<dd>Maximum simultaneous download tasks</dd> 
<dt><b>--builders</b> INTEGER</dt> 
<dd>Maximum simultaneous build tasks</dd> 
<dt><b>--pushers</b> INTEGER</dt> 
<dd>Maximum simultaneous upload tasks</dd> 
<dt><b>--max-jobs</b> INTEGER</dt> 
<dd>Number of parallel jobs allowed for a given build task</dd> 
<dt><b>--network-retries</b> INTEGER</dt> 
<dd>Maximum retries for network tasks</dd> 
<dt><b>--no-interactive</b></dt> 
<dd>Force non interactive mode, otherwise this is automatically decided</dd> 
<dt><b>--verbose</b> / --no-verbose</dt> 
<dd>Be extra verbose</dd> 
<dt><b>--debug</b> / --no-debug</dt> 
<dd>Print debugging output</dd> 
<dt><b>--error-lines</b> INTEGER</dt> 
<dd>Maximum number of lines to show from a task log</dd> 
<dt><b>--message-lines</b> INTEGER</dt> 
<dd>Maximum number of lines to show in a detailed message</dd> 
<dt><b>--log-file</b> FILENAME</dt> 
<dd>A file to store the main log (allows storing the main log while in interactive mode)</dd> 
<dt><b>--colors</b> / --no-colors</dt> 
<dd>Force enable/disable ANSI color codes in output</dd> 
<dt><b>--strict</b> / --no-strict</dt> 
<dd>Elements must be rebuilt when their dependencies have changed</dd> 
<dt><b>-o,</b> --option OPTION VALUE</dt> 
<dd>Specify a project option</dd> 
<dt><b>--default-mirror</b> TEXT</dt> 
<dd>The mirror to fetch from first, before attempting other mirrors</dd> 
<dt><b>--pull-buildtrees</b></dt> 
<dd>Include an element's build tree when pulling remote element artifacts</dd> 
<dt><b>--cache-buildtrees</b> [always|auto|never]</dt> 
<dd>Cache artifact build tree content on creation</dd>
</dl> <h2>COMMANDS</h2>
<p><b>help</b> <br/> Print usage information <br/> See <b>bst-help(1)</b> for full documentation on the <b>help</b> command.</p>
<p><b>init</b> <br/> Initialize a new BuildStream project <br/> See <b>bst-init(1)</b> for full documentation on the <b>init</b> command.</p>
<p><b>build</b> <br/> Build elements in a pipeline <br/> See <b>bst-build(1)</b> for full documentation on the <b>build</b> command.</p>
<p><b>show</b> <br/> Show elements in the pipeline <br/> See <b>bst-show(1)</b> for full documentation on the <b>show</b> command.</p>
<p><b>shell</b> <br/> Shell into an element's sandbox environment <br/> See <b>bst-shell(1)</b> for full documentation on the <b>shell</b> command.</p>
<p><b>source</b> <br/> Manipulate sources for an element <br/> See <b>bst-source(1)</b> for full documentation on the <b>source</b> command.</p>
<p><b>workspace</b> <br/> Manipulate developer workspaces <br/> See <b>bst-workspace(1)</b> for full documentation on the <b>workspace</b> command.</p>
<p><b>artifact</b> <br/> Manipulate cached artifacts. <br/> See <b>bst-artifact(1)</b> for full documentation on the <b>artifact</b> command.</p>
