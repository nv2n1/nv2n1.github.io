---
title: "FFI::Build::Platform(3)"
name: "ffi-build-platform"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-build-platform/"
description: "FFI::Build::Platform – Platform specific configuration."
---

<p>FFI::Build::Platform – Platform specific configuration.</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Build::Platform;</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to abstract out the platform specific parts of the FFI::Build system. You shouldn't need to use it directly in most cases, unless you are working on FFI::Build itself.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $platform = FFI::Build::Platform-&gt;new;
</pre>
<p>Create a new instance of FFI::Build::Platform.</p> <h3>default</h3>
<pre> my $platform = FFI::Build::Platform-&gt;default;
</pre>
<p>Returns the default instance of FFI::Build::Platform.</p> <h2>METHODS</h2>
<p>All of these methods may be called either as instance or classes methods. If called as a class method, the default instance will be used.</p> <h3>osname</h3>
<pre> my $osname = $platform-&gt;osname;
</pre>
<p>The &quot;os name&quot; as understood by Perl. This is the same as $^O.</p> <h3>object_suffix</h3>
<pre> my $suffix = $platform-&gt;object_suffix;
</pre>
<p>The object suffix for the platform. On UNIX this is usually &quot;.o&quot;. On Windows this is usually &quot;.obj&quot;.</p> <h3>library_suffix</h3>
<pre> my(@suffix) = $platform-&gt;library_suffix;
 my $suffix  = $platform-&gt;library_suffix;
</pre>
<p>The library suffix for the platform. On Linux and some other UNIX this is often &quot;.so&quot;. On OS X, this is &quot;.dylib&quot; and &quot;.bundle&quot;. On Windows this is &quot;.dll&quot;.</p> <h3>library_prefix</h3>
<pre> my $prefix = $platform-&gt;library_prefix;
</pre>
<p>The library prefix for the platform. On Unix this is usually &quot;lib&quot;, as in &quot;libfoo&quot;.</p> <h3>cc</h3>
<pre> my @cc = @{ $platform-&gt;cc };
</pre>
<p>The C compiler</p> <h3>cpp</h3>
<pre> my @cpp = @{ $platform-&gt;cpp };
</pre>
<p>The C pre-processor</p> <h3>cxx</h3>
<pre> my @cxx = @{ $platform-&gt;cxx };
</pre>
<p>The C++ compiler that naturally goes with the C compiler.</p> <h3>cxxld</h3>
<pre> my @cxxld = @{ $platform-&gt;cxxld };
</pre>
<p>The C++ linker that naturally goes with the C compiler.</p> <h3>for</h3>
<pre> my @for = @{ $platform-&gt;for };
</pre>
<p>The Fortran compiler that naturally goes with the C compiler.</p> <h3>ld</h3>
<pre> my $ld = $platform-&gt;ld;
</pre>
<p>The C linker</p> <h3>shellwords</h3>
<pre> my @words = $platform-&gt;shellwords(@strings);
</pre>
<p>This is a wrapper around Text::ParseWords's &quot;shellwords&quot; with some platform workarounds applied.</p> <h3>ccflags</h3>
<pre> my @ccflags = @{ $platform-&gt;cflags};
</pre>
<p>The compiler flags, including those needed to compile object files that can be linked into a dynamic library. On Linux, for example, this is usually includes &quot;-fPIC&quot;.</p> <h3>ldflags</h3>
<pre> my @ldflags = @{ $platform-&gt;ldflags };
</pre>
<p>The linker flags needed to link object files into a dynamic library. This is NOT the &quot;libs&quot; style library flags that specify the location and name of a library to link against, this is instead the flags that tell the linker to generate a dynamic library. On Linux, for example, this is usually &quot;-shared&quot;.</p> <h3>cc_mm_works</h3>
<pre> my $bool = $platform-&gt;cc_mm_works;
</pre>
<p>Returns the flags that can be passed into the C compiler to compute dependencies.</p> <h3>flag_object_output</h3>
<pre> my @flags = $platform-&gt;flag_object_output($object_filename);
</pre>
<p>Returns the flags that the compiler recognizes as being used to write out to a specific object filename.</p> <h3>flag_library_output</h3>
<pre> my @flags = $platform-&gt;flag_library_output($library_filename);
</pre>
<p>Returns the flags that the compiler recognizes as being used to write out to a specific library filename.</p> <h3>flag_exe_output</h3>
<pre> my @flags = $platform-&gt;flag_exe_output($library_filename);
</pre>
<p>Returns the flags that the compiler recognizes as being used to write out to a specific exe filename.</p> <h3>flag_export</h3>
<pre> my @flags = $platform-&gt;flag_export(@symbols);
</pre>
<p>Returns the flags that the linker recognizes for exporting functions.</p> <h3>which</h3>
<pre> my $path = $platform-&gt;which($command);
</pre>
<p>Returns the full path of the given command, if it is available, otherwise &quot;undef&quot; is returned.</p> <h3>run</h3>
<pre> $platform-&gt;run(@command);
</pre> <h3>diag</h3>
<p>Diagnostic for the platform as a string. This is for human consumption only, and the format may and will change over time so do not attempt to use is programmatically.</p> <h2>AUTHOR</h2>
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
