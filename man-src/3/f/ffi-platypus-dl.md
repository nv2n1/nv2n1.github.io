---
title: "FFI::Platypus::DL(3)"
name: "ffi-platypus-dl"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-dl/"
description: "FFI::Platypus::DL – Slightly non-portable interface to libdl"
---

<p>FFI::Platypus::DL – Slightly non-portable interface to libdl</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Platypus 2.00;
 use FFI::Platypus::DL;
 
 my $handle = dlopen("./libfoo.so", RTLD_PLATYPUS_DEFAULT);
 my $address = dlsym($handle, "my_function_named_foo");
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 $ffi-&gt;function($address =&gt; [] =&gt; 'void')-&gt;call;
 dlclose($handle);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an interface to libdl, the dynamic loader on UNIX. The underlying interface has always been used by FFI::Platypus, but it wasn't a public interface until version 0.52. The name was changed with that version when it became a public interface, so be sure to specify that version if you are going to use it.</p>
<p>It is somewhat non-portable for these reasons:</p>
<dl> 
<dt>GNU extensions</dt> 
<dd>It provides some GNU extensions to platforms such as Linux that support them.</dd> 
<dt>Windows</dt> 
<dd>It provides an emulation layer on Windows. The emulation layer only supports &quot;RTLD_PLATYPUS_DEFAULT&quot; as a flag. The emulation layer emulates the convention described below of passing &quot;undef&quot; as the dynamic library name to mean, use the currently running executable. I've used it without any problems for years, but Windows is not my main development platform.</dd>
</dl> <h2>FUNCTIONS</h2> <h3>dlopen</h3>
<pre> my $handle = dlopen($filename, $flags);
</pre>
<p>This opens a dynamic library in the context of the dynamic loader. $filename is the full or relative path to a dynamic library (usually a &quot;.so&quot; on Linux and some other UNIXen, a &quot;.dll&quot; on Windows and a &quot;.dylib&quot; on OS X). $flags are flags that can be used to alter the behavior of the library and the symbols it contains. The return value is an opaque pointer or $handle which can be used to look up symbols with &quot;dlsym&quot;. The handle should be closed with &quot;dlclose&quot; when you are done with it.</p>
<p>By convention if you pass in &quot;undef&quot; for the filename, the currently loaded executable will be used instead of a separate dynamic library. This is the easiest and most portable way to find the address of symbols in the standard C library. This convention is baked into most UNIXen, but this capability is emulated in Windows which doesn't come with the capability out of the box.</p>
<p>If there is an error in opening the library then &quot;undef&quot; will be returned and the diagnostic for the failure can be retrieved with &quot;dlerror&quot; as described below.</p>
<p>Not all flags are supported on all platforms. You can test if a flag is available using can:</p>

<pre> if(FFI::Platypus::DL-&gt;can('RTLD_LAZY'))
 {
   ...
 }
</pre>
<p>Typically where flags are not mutually exclusive, they can be or'd together:</p>

<pre> my $handle = dlopen(&quot;libfoo.so&quot;, RTLD_LAZY | RTLD_GLOBAL);
</pre>
<p>Check your operating system documentation for detailed descriptions of these flags.</p>
<dl> 
<dt>RTLD_PLATYPUS_DEFAULT</dt> 
<dd>This is the FFI::Platypus default for &quot;dlopen&quot; (NOTE: NOT the libdl default). This is the only flag supported on Windows. For historical reasons, this is usually &quot;RTLD_LAZY&quot; on Unix and 0 on Windows.</dd> 
<dt>RTLD_LAZY</dt> 
<dd>Perform lazy binding.</dd> 
<dt>RTLD_NOW</dt> 
<dd>Resolve all symbols before returning from &quot;dlopen&quot;. Error if all symbols cannot resolve.</dd> 
<dt>RTLD_GLOBAL</dt> 
<dd>Symbols are shared.</dd> 
<dt>RTLD_LOCAL</dt> 
<dd>Symbols are NOT shared.</dd> 
<dt>RTLD_NODELETE</dt> 
<dd>glibc 2.2 extension.</dd> 
<dt>RTLD_NOLOAD</dt> 
<dd>glibc 2.2 extension.</dd> 
<dt>RTLD_DEEPBIND</dt> 
<dd>glibc 2.3.4 extension.</dd>
</dl> <h3>dlsym</h3>
<pre> my $opaque = dlsym($handle, $symbol);
</pre>
<p>This looks up the given $symbol in the library pointed to by $handle. If the symbol is found, the address for that symbol is returned as an opaque pointer. This pointer can be passed into the FFI::Platypus &quot;function&quot; and &quot;attach&quot; methods instead of a function name.</p>
<p>If the symbol cannot be found then &quot;undef&quot; will be returned and the diagnostic for the failure can be retrieved with &quot;dlerror&quot; as described below.</p> <h3>dlclose</h3>
<pre> my $status = dlclose($handle);
</pre>
<p>On success, &quot;dlclose&quot; returns 0; on error, it returns a nonzero value, and the diagnostic for the failure can be retrieved with &quot;dlerror&quot; as described below.</p> <h3>dlerror</h3>
<pre> my $error_string = dlerror;
</pre>
<p>Returns the human readable diagnostic for the reason for the failure for the most recent &quot;dl&quot; prefixed function call.</p> <h2>CAVEATS</h2>
<p>Some flags for &quot;dlopen&quot; are not portable. This module may not be supported platforms added to FFI::Platypus in the future. It does work as far as I know on all of the currently supported platforms.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 

</dl> <h2>AUTHOR</h2>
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
