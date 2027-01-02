---
title: "dune-config(5)"
name: "dune-config"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dune-config/"
description: "dune-config – configuring the dune build system"
---

<p>dune-config – configuring the dune build system</p> <h2>SYNOPSIS</h2>
<pre><code>~/.config/dune/config</code></pre><h2>DESCRIPTION</h2>
<p>Unless <b>--no-config</b> or <b>-p</b> is passed, Dune will read a configuration file from the user home directory. This file is used to control various aspects of the behavior of Dune.</p>
<p>The configuration file is normally <b>~/.config/dune/config</b> on Unix systems and <b>Local Settings/dune/config</b> in the User home directory on Windows. However, it is possible to specify an alternative configuration file with the <b>--config-file</b> option.</p>
<p>The first line of the file must be of the form (lang dune X.Y) where X.Y is the version of the dune language used in the file.</p>
<p>The rest of the file must be written in S-expression syntax and be composed of a list of stanzas. The following sections describe the stanzas available.</p> <h2>CACHING</h2>
<p>Syntax: <b>(cache ENABLED)</b></p>
<p> <br/> This stanza determines whether dune's build caching is enabled. See https://dune.readthedocs.io/en/stable/caching.html for details. Valid values for <b> ENABLED</b> are <b> enabled</b> or <b> disabled</b>.</p> <h2>DISPLAY MODES</h2>
<p>Syntax: <b>(display MODE)</b></p>
<p>This stanza controls how Dune reports what it is doing to the user. This parameter can also be set from the command line via <b>--display MODE</b>. The following display modes are available:</p>
<dl> 
<dt><b>progress</b></dt> 
<dd>This is the default, Dune shows and update a status line as build goals are being completed.</dd> 
<dt><b>quiet</b></dt> 
<dd>Only display errors.</dd> 
<dt><b>short</b></dt> 
<dd>Print one line per command being executed, with the binary name on the left and the reason it is being executed for on the right.</dd> 
<dt><b>verbose</b></dt> 
<dd>Print the full command lines of programs being executed by Dune, with some colors to help differentiate programs.</dd>
</dl>
<p>Note that when the selected display mode is <b>progress</b> and the output is not a terminal then the <b>quiet</b> mode is selected instead. This rule doesn't apply when running Dune inside Emacs. Dune detects whether it is executed from inside Emacs or not by looking at the environment variable <b>INSIDE_EMACS</b> that is set by Emacs. If you want the same behavior with another editor, you can set this variable. If your editor already sets another variable, please open a ticket on the ocaml/dune GitHub project so that we can add support for it.</p> <h2>JOBS</h2>
<p>Syntax: <b>(jobs NUMBER)</b></p>
<p>Set the maximum number of jobs Dune might run in parallel. This can also be set from the command line via <b>-j NUMBER</b>.</p>
<p>The default for this value is the number of processors.</p> <h2>SANDBOXING</h2>
<p>Syntax: <b>(sandboxing_preference MODE ...)</b></p>
<p>Controls the sandboxing mode preference order used by dune. Dune will use the earliest item from this list that's allowed by the action dependency specification, or fall back on the hard-coded default. See <b>man dune-build</b> for the description of individual modes.</p> <h2>BUGS</h2>
<p>Check bug reports at https://github.com/ocaml/dune/issues</p>
