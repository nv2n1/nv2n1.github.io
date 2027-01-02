---
title: "run-theme-d-program-m(1)"
name: "run-theme-d-program-m"
section: "1"
letter: "r"
url: "/docs/linux/man/1-run-theme-d-program-m/"
description: "run-theme-d-program-m – run a modularly linked Theme-D program"
---

<p>run-theme-d-program-m – run a modularly linked Theme-D program</p> <h2>SYNOPSIS</h2>
<pre><code>run-theme-d-program-m [ METAARG ] ... PROGRAMFILE [ PROGRAMARG ] ...</code></pre><h2>DESCRIPTION</h2>
<p>Command <b>run-theme-d-program-m</b> runs Theme-D program <i>PROGRAMFILE</i> linked modulary into Guile bytecode. The <i>METAARG</i> arguments are handled by the <b>run-theme-d-program-m</b> script itself and the <i>PROGRAMARG</i> arguments are passed to the Theme-D program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g <i>PATH</i></b></dt> 
<dd>Set the target library path.</dd> 
<dt><b>--no-verbose-errors</b></dt> 
<dd>No verbose information about errors (exceptions).</dd> 
<dt><b>--backtrace</b></dt> 
<dd>Display backtrace on runtime error.</dd> 
<dt><b>--pretty-backtrace</b></dt> 
<dd>Display pretty printed backtrace on error. This options works only if you have linked your Theme-D program with option <b>--runtime-pretty-backtrace</b>.</dd> 
<dt><b>--version</b></dt> 
<dd>Display backtrace on runtime error.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>THEME_D_CONFIG_FILE</b></dt> 
<dd>If this variable is defined its value is used as the Theme-D configuration file instead of the default configuration file.</dd> 
<dt><b>THEME_D_CUSTOM_CODE</b></dt> 
<dd>List of Guile bytecode files to be loaded before the Theme-D program is run. The filenames shall be separated with colons.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/theme-d-config</i></dt> 
<dd>The Theme-D configuration file.</dd> 
<dt><i>~/.theme-d-config</i></dt> 
<dd>The Theme-D configuration file. This file should be normally present only if you use Theme-D in local mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>run-theme-d-program</b>(1), <b>theme-d-compile</b>(1), <b>theme-d-link</b>(1), <b>setup-theme-d-test-env</b>(1), <i>/usr/share/doc/theme-d-doc/theme-d-user-guide.pdf.gz</i></p>
