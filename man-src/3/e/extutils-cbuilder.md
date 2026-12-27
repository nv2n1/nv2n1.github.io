---
title: "ExtUtils::CBuilder(3)"
name: "extutils-cbuilder"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-cbuilder/"
description: "ExtUtils::CBuilder – Compile and link C code for Perl modules"
---

<p>ExtUtils::CBuilder – Compile and link C code for Perl modules</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::CBuilder;
  my $b = ExtUtils::CBuilder-&gt;new(%options);
  $obj_file = $b-&gt;compile(source =&gt; 'MyModule.c');
  $lib_file = $b-&gt;link(objects =&gt; $obj_file);</code></pre><h2>DESCRIPTION</h2>
<p>This module can build the C portions of Perl modules by invoking the appropriate compilers and linkers in a cross-platform manner. It was motivated by the &quot;Module::Build&quot; project, but may be useful for other purposes as well. However, it is <i>not</i> intended as a general cross-platform interface to all your C building needs. That would have been a much more ambitious goal!</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Returns a new &quot;ExtUtils::CBuilder&quot; object. A &quot;config&quot; parameter lets you override &quot;Config.pm&quot; settings for all operations performed by the object, as in the following example:  <pre>  # Use a different compiler than Config.pm says
  my $b = ExtUtils::CBuilder-&gt;new( config =&gt;
                                   { ld =&gt; 'gcc' } );
    </pre> <p>A &quot;quiet&quot; parameter tells &quot;CBuilder&quot; to not print its system() commands before executing them:</p>  <pre>  # Be quieter than normal
  my $b = ExtUtils::CBuilder-&gt;new( quiet =&gt; 1 );
    </pre> </dd> 
<dt>have_compiler</dt> 
<dd>Returns true if the current system has a working C compiler and linker, false otherwise. To determine this, we actually compile and link a sample C library. The sample will be compiled in the system tempdir or, if that fails for some reason, in the current directory.</dd> 
<dt>have_cplusplus</dt> 
<dd>Just like have_compiler but for C++ instead of C.</dd> 
<dt>compile</dt> 
<dd>Compiles a C source file and produces an object file. The name of the object file is returned. The source file is specified in a &quot;source&quot; parameter, which is required; the other parameters listed below are optional.</dd>
</dl> <dl> 
<dt>&quot;object_file&quot;</dt> 
<dd>Specifies the name of the output file to create. Otherwise the object_file() method will be consulted, passing it the name of the &quot;source&quot; file.</dd> 
<dt>&quot;include_dirs&quot;</dt> 
<dd>Specifies any additional directories in which to search for header files. May be given as a string indicating a single directory, or as a list reference indicating multiple directories.</dd> 
<dt>&quot;extra_compiler_flags&quot;</dt> 
<dd>Specifies any additional arguments to pass to the compiler. Should be given as a list reference containing the arguments individually, or if this is not possible, as a string containing all the arguments together.</dd> 
<dt>&quot;C++&quot;</dt> 
<dd>Specifies that the source file is a C++ source file and sets appropriate compiler flags</dd>
</dl> <p>The operation of this method is also affected by the &quot;archlibexp&quot;, &quot;cccdlflags&quot;, &quot;ccflags&quot;, &quot;optimize&quot;, and &quot;cc&quot; entries in &quot;Config.pm&quot;.</p> <dl> 
<dt>link</dt> 
<dd>Invokes the linker to produce a library file from object files. In scalar context, the name of the library file is returned. In list context, the library file and any temporary files created are returned. A required &quot;objects&quot; parameter contains the name of the object files to process, either in a string (for one object file) or list reference (for one or more files). The following parameters are optional:</dd>
</dl> <dl> 
<dt>lib_file</dt> 
<dd>Specifies the name of the output library file to create. Otherwise the lib_file() method will be consulted, passing it the name of the first entry in &quot;objects&quot;.</dd> 
<dt>module_name</dt> 
<dd>Specifies the name of the Perl module that will be created by linking. On platforms that need to do prelinking (Win32, OS/2, etc.) this is a required parameter.</dd> 
<dt>extra_linker_flags</dt> 
<dd>Any additional flags you wish to pass to the linker.</dd>
</dl> <p>On platforms where need_prelink() returns true, prelink() will be called automatically.</p>
<p>The operation of this method is also affected by the &quot;lddlflags&quot;, &quot;shrpenv&quot;, and &quot;ld&quot; entries in &quot;Config.pm&quot;.</p> <dl> 
<dt>link_executable</dt> 
<dd>Invokes the linker to produce an executable file from object files. In scalar context, the name of the executable file is returned. In list context, the executable file and any temporary files created are returned. A required &quot;objects&quot; parameter contains the name of the object files to process, either in a string (for one object file) or list reference (for one or more files). The optional parameters are the same as &quot;link&quot; with exception for</dd>
</dl> <dl> 
<dt>exe_file</dt> 
<dd>Specifies the name of the output executable file to create. Otherwise the exe_file() method will be consulted, passing it the name of the first entry in &quot;objects&quot;.</dd>
</dl> 
<dl> 
<dt>object_file</dt> 
<dd> <pre> my $object_file = $b-&gt;object_file($source_file);
    </pre> <p>Converts the name of a C source file to the most natural name of an output object file to create from it. For instance, on Unix the source file <i>foo.c</i> would result in the object file <i>foo.o</i>.</p> </dd> 
<dt>lib_file</dt> 
<dd> <pre> my $lib_file = $b-&gt;lib_file($object_file);
    </pre> <p>Converts the name of an object file to the most natural name of a output library file to create from it. For instance, on Mac OS X the object file <i>foo.o</i> would result in the library file <i>foo.bundle</i>.</p> </dd> 
<dt>exe_file</dt> 
<dd> <pre> my $exe_file = $b-&gt;exe_file($object_file);
    </pre> <p>Converts the name of an object file to the most natural name of an executable file to create from it. For instance, on Mac OS X the object file <i>foo.o</i> would result in the executable file <i>foo</i>, and on Windows it would result in <i>foo.exe</i>.</p> </dd> 
<dt>prelink</dt> 
<dd>On certain platforms like Win32, OS/2, VMS, and AIX, it is necessary to perform some actions before invoking the linker. The &quot;ExtUtils::Mksymlists&quot; module does this, writing files used by the linker during the creation of shared libraries for dynamic extensions. The names of any files written will be returned as a list. <p>Several parameters correspond to ExtUtils::Mksymlists::Mksymlists() options, as follows:</p>  <pre>    Mksymlists()   prelink()          type
   -------------|-------------------|-------------------
    NAME        |  dl_name          | string (required)
    DLBASE      |  dl_base          | string
    FILE        |  dl_file          | string
    DL_VARS     |  dl_vars          | array reference
    DL_FUNCS    |  dl_funcs         | hash reference
    FUNCLIST    |  dl_func_list     | array reference
    IMPORTS     |  dl_imports       | hash reference
    VERSION     |  dl_version       | string
    </pre> <p>Please see the documentation for &quot;ExtUtils::Mksymlists&quot; for the details of what these parameters do.</p> </dd> 
<dt>need_prelink</dt> 
<dd>Returns true on platforms where prelink() should be called during linking, and false otherwise.</dd> 
<dt>extra_link_args_after_prelink</dt> 
<dd>Returns list of extra arguments to give to the link command; the arguments are the same as for <b>prelink()</b>, with addition of array reference to the results of <b>prelink()</b>; this reference is indexed by key &quot;prelink_res&quot;.</dd>
</dl> <h2>TO DO</h2>
<p>Currently this has only been tested on Unix and doesn't contain any of the Windows-specific code from the &quot;Module::Build&quot; project. I'll do that next.</p> <h2>HISTORY</h2>
<p>This module is an outgrowth of the &quot;Module::Build&quot; project, to which there have been many contributors. Notably, Randy W. Sims submitted lots of code to support 3 compilers on Windows and helped with various other platform-specific issues. Ilya Zakharevich has contributed fixes for OS/2; John E. Malmberg and Peter Prymmer have done likewise for VMS.</p> <h2>SUPPORT</h2>
<p>ExtUtils::CBuilder is maintained as part of the Perl 5 core. Please submit any bug reports via the <i>perlbug</i> tool included with Perl 5. Bug reports will be included in the Perl 5 ticket system at &lt;https://rt.perl.org&gt;.</p>
<p>The Perl 5 source code is available at &lt;https://perl5.git.perl.org/perl.git&gt; and ExtUtils-CBuilder may be found in the <i>dist/ExtUtils-CBuilder</i> directory of the repository.</p> <h2>AUTHOR</h2>
<p>Ken Williams, kwilliams@cpan.org</p>
<p>Additional contributions by The Perl 5 Porters.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2005 Ken Williams. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Module::Build</b>(3)</p>
