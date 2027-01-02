---
title: "theme-d-compile(1)"
name: "theme-d-compile"
section: "1"
letter: "t"
url: "/docs/linux/man/1-theme-d-compile/"
description: "theme-d-compile – the Theme-D compiler"
---

<p>theme-d-compile – the Theme-D compiler</p> <h2>SYNOPSIS</h2>
<pre><code>theme-d-compile [ OPTION ] ... FILE</code></pre><h2>DESCRIPTION</h2>
<p>Compile the Theme-D source file <i>FILE</i> to Theme-D pseudocode. The default output file name is obtained by replacing the suffix of the source file as follows:</p>
<p>thp =&gt; tcp</p>
<p>ths =&gt; tcs</p>
<p>thi =&gt; tci</p>
<p>thb =&gt; tcb</p>
<p>By default, the output file is placed into the directory where the command <b>theme-d-compile</b> is invoked.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--output</b>=<i>OUTPUTFILE</i></dt> 
<dd>Specify the compilation output file.</dd> 
<dt><b>-m</b>, <b>--module-path</b>=<i>PATH</i></dt> 
<dd>Specify the search path for Theme-D modules. The path should be a list of directories separated with :'s. You can prefix the list with a colon in order to include the default Theme-D library path in the search path.</dd> 
<dt><b>-u</b>, <b>--unit-type</b>=<i>TYPE</i></dt> 
<dd>Specify the type of the unit to be compiled. The unit type has to be one of <i>proper-program,</i> <i>script,</i> <i>interface</i>, or <i>body.</i></dd> 
<dt><b>-l</b>, <b>--message-level</b>=<i>LEVEL</i></dt> 
<dd>Specify the message level of the compiler. The level has to be an integer number from 0 to 3. Value 0 means no output and value 3 the most verbose output.</dd> 
<dt><b>--expand-only</b></dt> 
<dd>Do only macro expansion on the source.</dd> 
<dt><b>--no-expansion</b></dt> 
<dd>Compile the source without macro expansion.</dd> 
<dt><b>--backtrace</b></dt> 
<dd>Print backtrace on compilation error.</dd> 
<dt><b>--pretty-print</b></dt> 
<dd>Pretty print the pseudocode output.</dd> 
<dt><b>--no-verbose-errors</b></dt> 
<dd>Less information in the error messages.</dd> 
<dt><b>--show-modules</b></dt> 
<dd>Show information about loading modules.</dd> 
<dt><b>--macro-error-trace</b></dt> 
<dd>Display error trace for macro errors.</dd> 
<dt><b>--version</b></dt> 
<dd>Display Theme-D version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>THEME_D_CONFIG_FILE</b></dt> 
<dd>If this variable is defined its value is used as the Theme-D configuration file instead of the default configuration file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/theme-d-config</i></dt> 
<dd>The Theme-D configuration file.</dd> 
<dt><i>~/.theme-d-config</i></dt> 
<dd>The Theme-D configuration file. This file should be normally present only if you use Theme-D in local mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>theme-d-link</b>(1), <b>run-theme-d-program</b>(1), <b>setup-theme-d-test-env</b>(1), <i>/usr/share/doc/theme-d-doc/theme-d-user-guide.pdf.gz</i></p>
