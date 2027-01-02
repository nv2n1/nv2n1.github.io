---
title: "FFI::Build::MM(3)"
name: "ffi-build-mm"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-build-mm/"
description: "FFI::Build::MM – FFI::Build installer code for ExtUtils::MakeMaker"
---

<p>FFI::Build::MM – FFI::Build installer code for ExtUtils::MakeMaker</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<p>In your Makefile.PL:</p><pre><code> use ExtUtils::MakeMaker;
 use FFI::Build::MM;
 
 my $fbmm = FFI::Build::MM-&gt;new;
 
 WriteMakefile($fbmm-&gt;mm_args(
   ABSTRACT     =&gt; 'My FFI extension',
   DISTNAME     =&gt; 'Foo-Bar-Baz-FFI',
   NAME         =&gt; 'Foo::Bar::Baz::FFI',
   VERSION_FROM =&gt; 'lib/Foo/Bar/Baz/FFI.pm',
   ...
 ));
 
 sub MY::postamble {
   $fbmm-&gt;mm_postamble;
 }</code></pre><p>Then put the C, C++ or Fortran files in "./ffi" for your runtime library and "./t/ffi" for your test time library.</p><h2>DESCRIPTION</h2>
<p>This module provides a thin layer between FFI::Build and ExtUtils::MakeMaker. Its interface is influenced by the design of Alien::Build::MM. The idea is that for your distribution you throw some C, C++ or Fortran source files into a directory called &quot;ffi&quot; and these files will be compiled and linked into a library that can be used by your module. There is a control file &quot;ffi/*.fbx&quot; which can be used to control the compiler and linker options. (options passed directly into FFI::Build). The interface for this file is still under development.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $fbmm = FFI::Build::MM-&gt;new;
</pre>
<p>Create a new instance of FFI::Build::MM.</p> <h2>METHODS</h2> <h3>mm_args</h3>
<pre> my %new_args = $fbmm-&gt;mm_args(%old_args);
</pre>
<p>This method does two things:</p>
<dl> 
<dt>reads the arguments to determine sensible defaults (library name, install location, etc).</dt> 
 
<dt>adjusts the arguments as necessary and returns an updated set of arguments.</dt> 

</dl> <h3>mm_postamble</h3>
<pre> my $postamble = $fbmm-&gt;mm_postamble;
</pre>
<p>This returns the Makefile postamble used by ExtUtils::MakeMaker. The synopsis above for how to invoke it properly. It adds the following Make targets:</p>
<dl> 
<dt>fbx_build / ffi</dt> 
<dd>build the main runtime library in &quot;./ffi&quot;.</dd> 
<dt>fbx_test / ffi-test</dt> 
<dd>Build the test library in &quot;./t/ffi&quot;.</dd> 
<dt>fbx_clean / ffi-clean</dt> 
<dd>Clean any runtime or test libraries already built.</dd>
</dl>
<p>Normally you do not need to build these targets manually, they will be built automatically at the appropriate stage.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Bakkiaraj Murugesan (bakkiaraj)</p>
<p>Dylan Cali (calid)</p>
<p>pipcet</p>
<p>Zaki Mughal (zmughal)</p>
<p>Fitz Elliott (felliott)</p>
<p>Vickenty Fesunov (vyf)</p>
<p>Gregor Herrmann (gregoa)</p>
<p>Shlomi Fish (shlomif)</p>
<p>Damyan Ivanov</p>
<p>Ilya Pavlov (Ilya33)</p>
<p>Petr Písař (ppisar)</p>
<p>Mohammad S Anwar (MANWAR)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>Meredith (merrilymeredith, MHOWARD)</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Eric Brine (IKEGAMI)</p>
<p>szTheory</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Pete Houston (openstrike, HOUSTON)</p>
<p>Lukas Mai (MAUKE)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
