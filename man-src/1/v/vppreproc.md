---
title: "vppreproc(1)"
name: "vppreproc"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vppreproc/"
description: "vppreproc – Preprocess Verilog code using verilog-perl"
---

<p>vppreproc – Preprocess Verilog code using verilog-perl</p> <h2>SYNOPSIS</h2>
<pre><code>  vppreproc --help
  vppreproc [verilog_options] [-o filename] [verilog_files.v...]</code></pre><h2>DESCRIPTION</h2>
<p>Vppreproc reads the Verilog files passed on the command line and outputs preprocessed output to standard out or the filename passed with <b>-o</b>.</p>
<p>Note vppreproc was named vppp until release 3.100, so if you're looking for vppp, this is the right replacement. The vppp name conflicted with another non-Verilog related tool.</p> <h2>VERILOG ARGUMENTS</h2>
<p>The following arguments are compatible with GCC, VCS and most Verilog programs.</p>
<dl> 
<dt>+define+<i>var</i>+<i>value</i> =item -D<i>var</i>=<i>value</i></dt> 
<dd>Defines the given preprocessor symbol.</dd> 
<dt>-f <i>file</i></dt> 
<dd>Read the specified file, and act as if all text inside it was specified as command line parameters.</dd> 
<dt>-f <i>file</i></dt> 
<dd>Read the specified file, and act as if all text inside it was specified as command line parameters. Any relative paths are relative to the current directory.</dd> 
<dt>+incdir+<i>dir</i> =item -I<i>dir</i></dt> 
<dd>Add the directory to the list of directories that should be searched for include directories or libraries.</dd> 
<dt>+libext+<i>ext</i>+<i>ext</i>...</dt> 
<dd>Specify the extensions that should be used for finding modules. If for example module <i>x</i> is referenced, look in <i>x</i>.<i>ext</i>.</dd> 
<dt>-y <i>dir</i></dt> 
<dd>Add the directory to the list of directories that should be searched for include directories or libraries.</dd>
</dl> <h2>VPPREPROC ARGUMENTS</h2>
<dl> 
<dt>--help</dt> 
<dd>Displays this message and program version and exits.</dd> 
<dt>--o <i>file</i></dt> 
<dd>Use the given filename for output instead of stdout.</dd> 
<dt>--dump-defines</dt> 
<dd>Suppress normal output, and instead print a list of all defines existing at the end of processing the input file.</dd> 
<dt>--noblank</dt> 
<dd>Removes empty lines from the output. Should be used with --noline, as if correct line numbers are needed, blank lines must be preserved for proper accounting by the program reading the output of vppreproc.</dd> 
<dt>--nocomment</dt> 
<dd>Remove comments.</dd> 
<dt>--noline</dt> 
<dd>Remove `line directives.</dd> 
<dt>-P</dt> 
<dd>Same as --noline --noblank, similar to &quot;GCC -P&quot; behavior.</dd> 
<dt>--pedantic</dt> 
<dd>Rigorously obey the Verilog spec. This disables the `error feature, and may disable other features that are not specified in the approved language reference manual. Defaults false.</dd> 
<dt>--simple</dt> 
<dd>Requests simple output, an alias for --noline, --nocomment and --noblank.</dd> 
<dt>--synthesis</dt> 
<dd>Define SYNTHESIS, and ignore text between &quot;ambit&quot;, &quot;pragma&quot;, &quot;synopsys&quot; or &quot;synthesis&quot; translate_off and translate_on meta comments. Note using metacomments is discouraged as they have led to silicon bugs (versus ifdef SYNTHESIS); see &lt;https://www.veripool.org/papers/TenIPEdits_SNUGBos07_paper.pdf&gt;.</dd> 
<dt>--version</dt> 
<dd>Displays program version and exits.</dd>
</dl> <h2>LANGUAGE EXTENSIONS</h2>
<p>Vppreproc supports the preprocessing constructs defined in the Verilog 2001 and SystemVerilog 2005 standards.</p>
<p>The following additional constructs may be added to your Verilog code.</p>
<dl> 
<dt>`__FILE__</dt> 
<dd>The __FILE__ define expands to the current filename as a string, like C++'s __FILE__. This was incorporated into to the 1800-2009 standard (but supported by Verilog-Perl since 2004!)</dd> 
<dt>`__LINE__</dt> 
<dd>The __LINE__ define expands to the current filename as a string, like C++'s __LINE__. This was incorporated into to the 1800-2009 standard (but supported by Verilog-Perl since 2004!)</dd> 
<dt>`error <i>string</i></dt> 
<dd>This will report an error when encountered, like C++'s #error.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Getopt, Verilog::Preproc</p>
