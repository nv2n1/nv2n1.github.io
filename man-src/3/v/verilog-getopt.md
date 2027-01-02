---
title: "Verilog::Getopt(3)"
name: "verilog-getopt"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-getopt/"
description: "Verilog::Getopt – Get Verilog command line options"
---

<p>Verilog::Getopt – Get Verilog command line options</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Getopt;
  my $opt = new Verilog::Getopt;
  $opt-&gt;parameter (qw( +incdir+standard_include_directory ));
  @ARGV = $opt-&gt;parameter(@ARGV);
  ...
  print "Path to foo.v is ", $opt-&gt;file_path('foo.v');</code></pre><h2>DESCRIPTION</h2>
<p>Verilog::Getopt provides standardized handling of options similar to Verilog/VCS and cc/GCC.</p> <h2>OPTIONS</h2>
<p>The <b>new()</b> constructor accepts the following options:</p>
<dl> 
<dt>filename_expansion=&gt;1</dt> 
<dd>Enable converting filenames to relative filenames when possible. This option is needed when the -F option will be used. If flags are passed through Getopt which should otherwise not be expanded (e.g. &quot;--out myfile.v&quot;) having this option set may undesirably expand myfile.v to an absolute filename.</dd> 
<dt>gcc_style=&gt;0</dt> 
<dd>Disable parsing of GCC-like parameters.</dd> 
<dt>vcs_style=&gt;0</dt> 
<dd>Disable parsing of VCS-like parameters.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$opt = Verilog::Getopt-&gt;new ( <i>opts</i> )</dt> 
<dd>Create a new Getopt. See OPTIONS above.</dd> 
<dt>$self-&gt;file_path(<i>filename</i>, [<i>lookup_type</i>])</dt> 
<dd>Returns a new path to the filename, using the library directories and search paths to resolve the file. Optional lookup_type is 'module', 'include', or 'all', to use only module_dirs, incdirs, or both for the lookup.</dd> 
<dt>$self-&gt;<b>get_parameters()</b></dt> 
<dd>Returns a list of parameters that when passed through $self-&gt;<b>parameter()</b> should result in the same state. Often this is used to form command lines for downstream programs that also use Verilog::Getopt.</dd> 
<dt>$self-&gt;parameter(\@params)</dt> 
<dd>Parses any recognized parameters in the referenced array, removing the standard parameters from any previous <b>parameters()</b> call, and returning a array with all unparsed parameters. <p>The below list shows the VCS-like parameters that are supported, and the functions that are called:</p>  <pre>    +libext+I&lt;ext&gt;+I&lt;ext&gt;...    libext (I&lt;ext&gt;)
    +incdir+I&lt;dir&gt;              incdir (I&lt;dir&gt;)
    +define+I&lt;var&gt;=I&lt;value&gt;     define (I&lt;var&gt;,I&lt;value&gt;)
    +define+I&lt;var&gt;              define (I&lt;var&gt;,undef)
    +librescan          Ignored
    -F I&lt;file&gt;          Parse parameters in file relatively
    -f I&lt;file&gt;          Parse parameters in file
    -v I&lt;file&gt;          library (I&lt;file&gt;)
    -y I&lt;dir&gt;           module_dir (I&lt;dir&gt;)
    all others          Put in returned list
    </pre> <p>The below list shows the GCC-like parameters that are supported, and the functions that are called:</p>  <pre>    -DI&lt;var&gt;=I&lt;value&gt;           define (I&lt;var&gt;,I&lt;value&gt;)
    -DI&lt;var&gt;            define (I&lt;var&gt;,undef)
    -UI&lt;var&gt;            undefine (I&lt;var&gt;)
    -II&lt;dir&gt;            incdir (I&lt;dir&gt;)
    -F I&lt;file&gt;          Parse parameters in file relatively
    -f I&lt;file&gt;          Parse parameters in file
    all others          Put in returned list
    </pre> </dd> 
<dt>$self-&gt;write_parameters_file(<i>filename</i>)</dt> 
<dd>Write the output from get_parameters to the specified file.</dd>
</dl> <h2>ACCESSORS</h2>
<dl> 
<dt>$self-&gt;define($token, $value)</dt> 
<dd>This method is called when a define is recognized. The default behavior loads a hash that is used to fulfill define references. This function may also be called outside parsing to predefine values. <p>An optional third argument specifies parameters to the define, and a fourth argument if true indicates the define was set on the command line and should not be removed by `undefineall.</p> </dd> 
<dt>$self-&gt;define_names_sorted</dt> 
<dd>Return sorted list of all define names that currently exist.</dd> 
<dt>$self-&gt;defparams($token)</dt> 
<dd>This method returns the parameter list of the define. This will be defined, but false, if the define does not have arguments.</dd> 
<dt>$self-&gt;defvalue($token)</dt> 
<dd>This method returns the value of a given define, or prints a warning.</dd> 
<dt>$self-&gt;defvalue_nowarn($token)</dt> 
<dd>This method returns the value of a given define, or undef.</dd> 
<dt>$self-&gt;<b>depend_files()</b></dt> 
<dd>Returns reference to list of filenames referenced with file_path, useful for creating dependency lists. With argument, adds that file. With list reference argument, sets the list to the argument.</dd> 
<dt>$self-&gt;file_abs($filename)</dt> 
<dd>Using the incdir and libext lists, convert the specified module or filename (&quot;foo&quot;) to a absolute filename (&quot;include/dir/foo.v&quot;).</dd> 
<dt>$self-&gt;file_skip_special($filename)</dt> 
<dd>Return true if the filename is one that generally should be ignored when recursing directories, such as for example, &quot;.&quot;, &quot;CVS&quot;, and &quot;.svn&quot;.</dd> 
<dt>$self-&gt;file_substitute($filename)</dt> 
<dd>Removes existing environment variables from the provided filename. Any undefined variables are not substituted nor cause errors.</dd> 
<dt>$self-&gt;incdir</dt> 
<dd>Returns reference to list of include directories. With argument, adds that directory.</dd> 
<dt>$self-&gt;includes</dt> 
<dd>Returns reference to hash of files that included some file, and for each hash value a list of files included. Only relevant after Verilog::Netlist processing. With two arguments, adds an include for the given referencing filename to the given include filename.</dd> 
<dt>$self-&gt;libext</dt> 
<dd>Returns reference to list of library extensions. With argument, adds that extension.</dd> 
<dt>$self-&gt;libext_matches(<i>filename</i>)</dt> 
<dd>Returns true if the passed filename matches the libext.</dd> 
<dt>$self-&gt;library</dt> 
<dd>Returns reference to list of libraries. With argument, adds that library.</dd> 
<dt>$self-&gt;module_dir</dt> 
<dd>Returns reference to list of module directories. With argument, adds that directory.</dd> 
<dt>$self-&gt;remove_defines($token)</dt> 
<dd>Return string with any definitions in the token removed.</dd> 
<dt>$self-&gt;undef($token)</dt> 
<dd>Deletes a hash element that is used to fulfill define references. This function may also be called outside parsing to erase a predefined value.</dd> 
<dt>$self-&gt;undefineall</dt> 
<dd>Deletes all non-command line definitions, for implementing `undefineall.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Language</p>
