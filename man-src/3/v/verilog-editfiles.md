---
title: "Verilog::EditFiles(3)"
name: "verilog-editfiles"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-editfiles/"
description: "Verilog::EditFiles – Split Verilog modules into separate files."
---

<p>Verilog::EditFiles – Split Verilog modules into separate files.</p> <h2>SYNOPSIS</h2>
<p>See splitmodule command.</p><pre><code>   use Verilog::EditFiles;
   my $split = Verilog::EditFiles-&gt;new
       (outdir =&gt; "processed_rtl",
        translate_synthesis =&gt; 0,
        lint_header =&gt; undef,
        celldefine =&gt; 1,
        );
   $split-&gt;read_and_split(glob("inbound_rtl/*.v"));
   $split-&gt;write_files();
   $split-&gt;edit_file(filename=&gt;"foo", cb =&gt; sub { return $_[0]; });</code></pre><h2>DESCRIPTION</h2>
<p>Verilog::EditFiles provides a easy way to split library Verilog files that contain multiple modules into many files with one module per file.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>new (...)</dt> 
<dd>Create a new Verilog::EditFiles object. Named parameters may be specified:</dd>
</dl> <dl> 
<dt>celldefine</dt> 
<dd>If true, add &quot;`celldefine&quot; before every module statement.</dd> 
<dt>lint_command</dt> 
<dd>For the write_lint method, the name of the linter to use. Defaults to &quot;vlint --brief&quot;.</dd> 
<dt>lint_header</dt> 
<dd>If defined, add the provided text before every module statement. Generally used to insert lint off pragmas.</dd> 
<dt>outdir</dt> 
<dd>Name of the directory to write the output modules to. Defaults to &quot;.&quot;.</dd> 
<dt>program</dt> 
<dd>Name of the program to add to comments. Defaults to &quot;Verilog::EditFiles&quot;.</dd> 
<dt>timescale_header</dt> 
<dd>If defined, add the provided text before every module statement. Generally set to the next needed to #include a timescale file. Use with timescale_removal.</dd> 
<dt>timescale_removal</dt> 
<dd>If set, remove any `timescales.</dd> 
<dt>translate_synthesis</dt> 
<dd>If 1, replace any synopsys translate on/offs with &quot;`ifdef SYNTHESIS&quot; and &quot;`endif&quot;s. If set to a string, use that string instead of &quot;SYNTHESIS&quot;.</dd> 
<dt>v_suffix</dt> 
<dd>The suffix to add to convert a module name into a filename. Defaults to &quot;.v&quot;.</dd> 
<dt>verbose</dt> 
<dd>If true, print what files are being read and written.</dd>
</dl> 
<dl> 
<dt>$self-&gt;read_and_split([filenames])</dt> 
<dd>Read from the specified filenames. <p>If there is no module statement in the file, assume it is a include file, and when write_files is called, place all of the file contents into the output. If there is a module statement, when write_files is called place all following output into a file named based on the module, with .v added.</p> </dd> 
<dt>$self-&gt;<b>write_files()</b></dt> 
<dd>Write all of the files created by read_and_split to the outdir.</dd> 
<dt>$self-&gt;write_lint([filename=&gt;...])</dt> 
<dd>Create a shell script that will lint every file created by write_files. If a &quot;filename&quot; parameter is not provided, &quot;0LINT.sh&quot; will be written in the default outdir.</dd> 
<dt>$self-&gt;edit_file(filename=&gt;..., cb=&gt;sub{...})</dt> 
<dd>Read a file, edit it with the provided callback, and save it if it has changed. The &quot;filename&quot; parameter is the filename to read. The &quot;write_filename&quot; parameter is the filename to write, defaulting to the same name as the filename to read. The &quot;cb&quot; parameter is a reference to a callback which takes the string of file contents and returns the string to write back. Often the callback will simply perform a search and replace.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2006-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl</p>
