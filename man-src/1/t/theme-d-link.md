---
title: "theme-d-link(1)"
name: "theme-d-link"
section: "1"
letter: "t"
url: "/docs/linux/man/1-theme-d-link/"
description: "theme-d-link – the Theme-D linker"
---

<p>theme-d-link – the Theme-D linker</p> <h2>SYNOPSIS</h2>
<pre><code>theme-d-link [ OPTION ] ... FILE</code></pre><h2>DESCRIPTION</h2>
<p>Link the Theme-D pseudocode file <i>FILE</i> and Theme-D libraries it uses into Guile bytecode. The default bytecode filename is obtained by appending <i>.go</i> to the basename of <i>FILE</i>. Command <b>theme-d-link</b> creates an intermediate file either in Guile Tree-IL or Scheme and uses Guile to compile it into bytecode. The default suffix of the intermediate file is either <i>.tree-il</i> or <i>.scm</i>.</p>
<p>By default, the output file and the intermediate file are placed into the directory where the command <b>theme-d-link</b> is invoked.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--output</b>=<i>OUTPUTFILE</i></dt> 
<dd>Specify the compilation output file.</dd> 
<dt><b>-m</b>, <b>--module-path</b>=<i>PATH</i></dt> 
<dd>Specify the search path for Theme-D modules. The path should be a list of directories separated with :'s. You can prefix or suffix the list with a colon in order to include the default Theme-D library path in the search path.</dd> 
<dt><b>-l</b>, <b>--message-level</b>=<i>LEVEL</i></dt> 
<dd>Specify the message level of the compiler. The level has to be an integer number from 0 to 3. Value 0 means no output and value 3 the most verbose output.</dd> 
<dt><b>-n</b>, <b>--intermediate-file</b>=<i>INTFILE</i></dt> 
<dd>Specify the intermediate filename.</dd> 
<dt><b>-i</b>, <b>--intermediate-language</b>=<i>LANGUAGE</i></dt> 
<dd>Specify the intermediate language. Value <i>LANGUAGE</i> has to be either <i>tree-il</i>, <i>tree-il-3.0</i>, <i>tree-il-2.2</i>, <i>scheme</i>, or <i>scheme-no-opt</i>. When value <i>tree-il</i> is used the Tree-IL version for which Theme-D has been configured is used.</dd> 
<dt><b>-x </b><i>MODULE</i></dt> 
<dd>Link (load) module <i>MODULE</i> into the target program. The syntax of <i>MODULE</i> is <i>(sym1</i>...<i>symn)</i> in double quotes.</dd> 
<dt><b>--no-final-compilation</b></dt> 
<dd>Do not compile the intermediate file with <b>guild</b> <b>compile</b>.</dd> 
<dt><b>--no-strip</b></dt> 
<dd>Do not strip away unused code.</dd> 
<dt><b>--no-factorization</b></dt> 
<dd>Do not factorize the type expressions out of procedure implementations.</dd> 
<dt><b>--no-weak-assertions</b></dt> 
<dd>Do not check ordinary assertions. Strong assertions are always checked.</dd> 
<dt><b>--backtrace</b></dt> 
<dd>Print backtrace on compilation error.</dd> 
<dt><b>--pretty-print</b></dt> 
<dd>Pretty print the pseudocode output.</dd> 
<dt><b>--no-verbose-errors</b></dt> 
<dd>Less information in the error messages.</dd> 
<dt><b>--verbose-typechecks</b></dt> 
<dd>More information for runtime type errors.</dd> 
<dt><b>--keep-intermediate</b></dt> 
<dd>Keep the intermediate Tree-IL or Scheme file. By default the intermediate file is deleted.</dd> 
<dt><b>--link-to-cache</b></dt> 
<dd>Link the target bytecode file into the guile cache.</dd> 
<dt><b>--runtime-pretty-backtrace</b></dt> 
<dd>Generate code to support runtime pretty printed backtraces.</dd> 
<dt><b>--no-unlinked-procedure-names</b></dt> 
<dd>Do not generate code for reporting unlinked procedure names.</dd> 
<dt><b>--module-debug-output</b></dt> 
<dd>Print debug messages when a module body linkage is started and ended.</dd> 
<dt><b>--show-inst-number</b></dt> 
<dd>Show the numbers for instantiated expressions.</dd> 
<dt><b>--check-all-primitives</b></dt> 
<dd>Check that primitive procedure result values match the result types for all primitives, including those defined with <b>unchecked-prim-proc</b>.</dd> 
<dt><b>--duplicates</b>=<i>symbols</i></dt> 
<dd>Set the values passed to <b>default-duplicate-binding-handler</b> in the target program. If there are several symbols enclose them in quotes.</dd> 
<dt><b>--split</b></dt> 
<dd>Split the linker output.</dd> 
<dt><b>--split-dir</b>=<i>dir</i></dt> 
<dd>Set the directory where to put the split linker output.</dd> 
<dt><b>--split-basename=<i>name</i></b></dt> 
<dd>Split the basename for split linker output files.</dd> 
<dt><b>--guile-opt-level=<i>level</i></b></dt> 
<dd>Set the optimization level for final guile compilation. The default is 1.</dd> 
<dt><b>--extra-guild-options=<i>options</i></b></dt> 
<dd>Set extra guild options for the final compilation. If there are several options enclose the in quotes.</dd> 
<dt><b>--no-inline-constructors</b></dt> 
<dd>Do not inline constructors in the linked code.</dd> 
<dt><b>--no-optimization</b></dt> 
<dd>Use the nonoptimized Guile backend. This option has no effect if the Tree-IL backend is used.</dd> 
<dt><b>--no-pair-class-optimization</b></dt> 
<dd>Do not optimize pair class typechecking.</dd> 
<dt><b>--no-proc-arg-opt</b></dt> 
<dd>Do not optimize procedure arguments by inlining.</dd> 
<dt><b>--unit-type=<i>name</i></b></dt> 
<dd>Specify the source file unit type explicitly. The unit type has to be one of <i>proper-program</i>, <i>script</i>, <i>body</i>,<i> or</i> <i>interface</i>.</dd> 
<dt><b>--module</b></dt> 
<dd>Link the file modularly to a Guile bytecode module.</dd> 
<dt><b>--plugin</b></dt> 
<dd>Link the file modularly to a Theme-D plugin. This option implies <b>--module</b>. The file has to be a Theme-D module body.</dd> 
<dt><b>--allow-dupl-foreign-classes</b></dt> 
<dd>Do not give an error if the same foreign class is used to implement several Theme-D foreign class definitions.</dd> 
<dt><b>--guile-target-path=<i>DIRS</i></b></dt> 
<dd>Set the Guile library path for final compilation. The argument <i>DIRS</i> has to be a colon-separated list of directories. You can prefix or suffix the list with a colon in order to include the default path in the search path.</dd> 
<dt><b>--empty-guile-target-path</b></dt> 
<dd>Set <b>GUILE_LOAD_COMPILED_PATH</b> to an empty string. Normally the value of <b>GUILE_LOAD_COMPILED_PATH</b> is not modified if no Guile target path is given.</dd> 
<dt><b>-M</b>, <b>--full-module-path</b>=<i>DIRS</i></dt> 
<dd>This option is equivalent to <b>-m</b> <i>DIRS</i> <b>--guile-target-path</b>=<i>DIRS</i>.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the Theme-D version number and exit.</dd>
</dl> <h2>TARGET PLATFORMS</h2>
<p>The following intermediate languages are available:</p>
<dl> 
<dt><i>tree-il</i></dt> 
<dd>Guile Tree-IL 3.0.</dd> 
<dt><i>scheme</i></dt> 
<dd>Guile Scheme 3.0.</dd> 
<dt><i>scheme0</i></dt> 
<dd>Guile Scheme 3.0 without optimizations.</dd>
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
<p><b>theme-d-compile</b>(1), <b>run-theme-d-program</b>(1), <b>setup-theme-d-test-env</b>(1), <i>/usr/share/doc/theme-d-doc/theme-d-user-guide.pdf.gz</i></p>
