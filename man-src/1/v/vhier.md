---
title: "vhier(1)"
name: "vhier"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vhier/"
description: "vhier – Return all files in a verilog hierarchy using Verilog::Netlist"
---

<p>vhier – Return all files in a verilog hierarchy using Verilog::Netlist</p> <h2>SYNOPSIS</h2>
<pre><code>  vhier --help
  vhier [verilog_options] [-o filename] [verilog_files.v...]</code></pre><h2>DESCRIPTION</h2>
<p>Vhier reads the Verilog files passed on the command line and outputs a tree of all of the filenames, modules, and cells referenced by that file.</p> <h2>VERILOG ARGUMENTS</h2>
<p>The following arguments are compatible with GCC, VCS and most Verilog programs.</p>
<dl> 
<dt>+define+<i>var</i>+<i>value</i> =item -D<i>var</i>=<i>value</i></dt> 
<dd>Defines the given preprocessor symbol.</dd> 
<dt>-F <i>file</i></dt> 
<dd>Read the specified file, and act as if all text inside it was specified as command line parameters. Any relative paths are relative to the directory containing the specified file.</dd> 
<dt>-f <i>file</i></dt> 
<dd>Read the specified file, and act as if all text inside it was specified as command line parameters. Any relative paths are relative to the current directory.</dd> 
<dt>+incdir+<i>dir</i> =item -I<i>dir</i></dt> 
<dd>Add the directory to the list of directories that should be searched for include directories or libraries.</dd> 
<dt>+libext+<i>ext</i>+<i>ext</i>...</dt> 
<dd>Specify the extensions that should be used for finding modules. If for example module <i>x</i> is referenced, look in <i>x</i>.<i>ext</i>.</dd> 
<dt>-sv</dt> 
<dd>Specifies SystemVerilog language features should be enabled; equivalent to &quot;--language 1800-2023&quot;. This option is selected by default, it exists for compatibility with other simulators.</dd> 
<dt>-y <i>dir</i></dt> 
<dd>Add the directory to the list of directories that should be searched for include directories or libraries.</dd>
</dl> <h2>VHIER ARGUMENTS</h2>
<dl> 
<dt>--help</dt> 
<dd>Displays this message and program version and exits.</dd> 
<dt>--o <i>file</i></dt> 
<dd>Use the given filename for output instead of stdout.</dd> 
<dt>--cells</dt> 
<dd>Show the module name of all cells in top-down order.</dd> 
<dt>--forest</dt> 
<dd>Show &quot;ASCII-art&quot; hierarchy tree of all cells (like ps --forest)</dd> 
<dt>--input-files</dt> 
<dd>Show all input filenames. Copying all of these files should result in only those files needed to represent the entire design.</dd> 
<dt>--includes</dt> 
<dd>Show each source filename that includes another filename. The included filename will be as specified in the original source filename, so it may be necessary to resolve it into an absolute path for further processing.</dd> 
<dt>--instance</dt> 
<dd>With --cells or --forest, show module instance names.</dd> 
<dt>--language &lt;1364-1995|1364-2001|1364-2005|1800-2005|1800-2009|1800-2012|1800-2017|1800-2023&gt;</dt> 
<dd>Set the language standard for the files. This determines which tokens are signals versus keywords, such as the ever-common &quot;do&quot; (data-out signal, versus a do-while loop keyword).</dd> 
<dt>--resolve-files</dt> 
<dd>Show resolved filenames passed on the command line. This will convert raw module and filenames without paths to include the library search path directory. Output filenames will be in the same order as passed on the command line. Unlike --input-files or --module-files, hierarchy is not traversed.</dd> 
<dt>--module-files</dt> 
<dd>Show all module filenames in top-down order. Child modules will always appear as low as possible, so that reversing the list will allow bottom-up processing of modules. Unlike input-files, header files are not included.</dd> 
<dt>--modules</dt> 
<dd>Show all module names.</dd> 
<dt>--no-missing</dt> 
<dd>Do not complain about references to missing modules.</dd> 
<dt>--missing-modules</dt> 
<dd>With --nomissing, show all modules that are not found.</dd> 
<dt>--skiplist <i>file</i></dt> 
<dd>Given file contains a list of regular expressions, one per line. If a module name in the design hierarchy matches one of these expressions, skip showing that module and any sub-hierarchy.</dd> 
<dt>--synthesis</dt> 
<dd>Define SYNTHESIS, and ignore text between &quot;ambit&quot;, &quot;pragma&quot;, &quot;synopsys&quot; or &quot;synthesis&quot; translate_off and translate_on meta comments. Note using metacomments is discouraged as they have led to silicon bugs (versus ifdef SYNTHESIS); see &lt;https://www.veripool.org/papers/TenIPEdits_SNUGBos07_paper.pdf&gt;.</dd> 
<dt>--top-module <i>module</i></dt> 
<dd>Start the report at the specified module name, ignoring all modules that are not the one specified with --top-module or below, and report an error if the --top-module specified does not exist. Without this option vhier will report all modules, starting at the module(s) that have no children below them. <p>Note this option will not change the result of the --input-files list, as the files needed to parse any design are independent of which modules are used.</p> </dd> 
<dt>--version</dt> 
<dd>Displays program version and exits.</dd> 
<dt>--xml</dt> 
<dd>Create output in XML format.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2005-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Getopt, Verilog::Preproc, Verilog::Netlist</p>
