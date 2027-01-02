---
title: "FFI::Build(3)"
name: "ffi-build"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-build/"
description: "FFI::Build – Build shared libraries for use with FFI"
---

<p>FFI::Build – Build shared libraries for use with FFI</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Platypus 2.00;
 use FFI::Build;
 
 my $build = FFI::Build-&gt;new(
   'frooble',
   source =&gt; 'ffi/*.c',
 );
 
 # $lib is an instance of FFI::Build::File::Library
 my $lib = $build-&gt;build;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 # The filename will be platform dependant, but something like libfrooble.so or frooble.dll
 $ffi-&gt;lib($lib-&gt;path);
 
 ... # use $ffi to attach functions in ffi/*.c</code></pre><h2>DESCRIPTION</h2>
<p>Using libffi based FFI::Platypus is a great alternative to XS for writing library bindings for Perl. Sometimes, however, you need to bundle a little C code with your FFI module, but this has never been that easy to use. Module::Build::FFI was an early attempt to address this use case, but it uses the now out of fashion Module::Build.</p>
<p>This module itself doesn't directly integrate with CPAN installers like ExtUtils::MakeMaker or Module::Build, but there is a light weight layer FFI::Build::MM that will allow you to easily use this module with ExtUtils::MakeMaker. If you are using Dist::Zilla as your dist builder, then there is also Dist::Zilla::Plugin::FFI::Build, which will help with the connections.</p>
<p>There is some functional overlap with ExtUtils::CBuilder, which was in fact used by Module::Build::FFI. For this iteration I have decided not to use that module because although it will generate dynamic libraries that can sometimes be used by FFI::Platypus, it is really designed for building XS modules, and trying to coerce it into a more general solution has proved difficult in the past.</p>
<p>Supported languages out of the box are C, C++ and Fortran. Rust is supported via a language plugin, see FFI::Platypus::Lang::Rust.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $build = FFI::Build-&gt;new($name, %options);
</pre>
<p>Create an instance of this class. The $name argument is used when computing the file name for the library. The actual name will be something like &quot;lib$name.so&quot; or &quot;$name.dll&quot;. The following options are supported:</p>
<dl> 
<dt>alien</dt> 
<dd>List of Aliens to compile/link against. FFI::Build will work with any Alien::Base based alien, or modules that provide a compatible API.</dd> 
<dt>buildname</dt> 
<dd>Directory name that will be used for building intermediate files, such as object files. This is &quot;_build&quot; by default.</dd> 
<dt>cflags</dt> 
<dd>Extra compiler flags to use. Things like &quot;-I/foo/include&quot; or &quot;-DFOO=1&quot;.</dd> 
<dt>dir</dt> 
<dd>The directory where the library will be written. This is &quot;.&quot; by default.</dd> 
<dt>export</dt> 
<dd>Functions that should be exported (Windows + Visual C++ only)</dd> 
<dt>file</dt> 
<dd>An instance of FFI::Build::File::Library to which the library will be written. Normally not needed.</dd> 
<dt>libs</dt> 
<dd>Extra library flags to use. Things like &quot;-L/foo/lib -lfoo&quot;.</dd> 
<dt>platform</dt> 
<dd>An instance of FFI::Build::Platform. Usually you want to omit this and use the default instance.</dd> 
<dt>source</dt> 
<dd>List of source files. You can use wildcards supported by &quot;bsd_glob&quot; from File::Glob.</dd> 
<dt>verbose</dt> 
<dd>By default this class does not print out the actual compiler and linker commands used in building the library unless there is a failure. You can alter this behavior with this option. Set to one of these values:</dd>
</dl> <dl> 
<dt>zero (0)</dt> 
<dd>Default, quiet unless there is a failure.</dd> 
<dt>one (1)</dt> 
<dd>Output the operation (compile, link, etc) and the file, but nothing else</dd> 
<dt>two (2)</dt> 
<dd>Output the complete commands run verbatim.</dd>
</dl> <p>If the environment variable &quot;V&quot; is set to a true value then the verbosity will be set to 2 regardless of what is passed in.</p> <h2>METHODS</h2> <h3>dir</h3>
<pre> my $dir = $build-&gt;dir;
</pre>
<p>Returns the directory where the library will be written.</p> <h3>buildname</h3>
<pre> my $builddir = $build-&gt;builddir;
</pre>
<p>Returns the build name. This is used in computing a directory to save intermediate files like objects. For example, if you specify a file like &quot;ffi/foo.c&quot;, then the object file will be stored in &quot;ffi/_build/foo.o&quot; by default. &quot;_build&quot; in this example (the default) is the build name.</p> <h3>export</h3>
<pre> my $exports = $build-&gt;export;
</pre>
<p>Returns a array reference of the exported functions (Windows + Visual C++ only)</p> <h3>file</h3>
<pre> my $file = $build-&gt;file;
</pre>
<p>Returns an instance of FFI::Build::File::Library corresponding to the library being built. This is also returned by the &quot;build&quot; method below.</p> <h3>platform</h3>
<pre> my $platform = $build-&gt;platform;
</pre>
<p>An instance of FFI::Build::Platform, which contains information about the platform on which you are building. The default is usually reasonable.</p> <h3>verbose</h3>
<pre> my $verbose = $build-&gt;verbose;
</pre>
<p>Returns the verbose flag.</p> <h3>cflags</h3>
<pre> my @cflags = @{ $build-&gt;cflags };
</pre>
<p>Returns the compiler flags.</p> <h3>cflags_I</h3>
<pre> my @cflags_I = @{ $build-&gt;cflags_I };
</pre>
<p>Returns the &quot;-I&quot; cflags.</p> <h3>libs</h3>
<pre> my @libs = @{ $build-&gt;libs };
</pre>
<p>Returns the library flags.</p> <h3>libs_L</h3>
<pre> my @libs = @{ $build-&gt;libs };
</pre>
<p>Returns the &quot;-L&quot; library flags.</p> <h3>alien</h3>
<pre> my @aliens = @{ $build-&gt;alien };
</pre>
<p>Returns a the list of aliens being used.</p> <h3>source</h3>
<pre> $build-&gt;source(@files);
</pre>
<p>Add the @files to the list of source files that will be used in building the library. The format is the same as with the &quot;source&quot; attribute above.</p> <h3>build</h3>
<pre> my $lib = $build-&gt;build;
</pre>
<p>This compiles the source files and links the library. Files that have already been compiled or linked may be reused without recompiling/linking if the timestamps are newer than the source files. An instance of FFI::Build::File::Library is returned which can be used to get the path to the library, which can be feed into FFI::Platypus or similar.</p> <h3>clean</h3>
<pre> $build-&gt;clean;
</pre>
<p>Removes the library and intermediate files.</p> <h2>AUTHOR</h2>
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
