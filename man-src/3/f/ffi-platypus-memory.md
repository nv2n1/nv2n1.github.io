---
title: "FFI::Platypus::Memory(3)"
name: "ffi-platypus-memory"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-memory/"
description: "FFI::Platypus::Memory – Memory functions for FFI"
---

<p>FFI::Platypus::Memory – Memory functions for FFI</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Platypus::Memory;
 
 # allocate 64 bytes of memory using the
 # libc malloc function.
 my $pointer = malloc 64;
 
 # use that memory wisely
 ...
 
 # free the memory when you are done.
 free $pointer;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an interface to common memory functions provided by the standard C library. They may be useful when constructing interfaces to C libraries with FFI. It works mostly with the &quot;opaque&quot; type and it is worth reviewing the section on opaque pointers in FFI::Platypus::Type.</p>
<p>Allocating memory and forgetting to free it is a common source of memory leaks in C and when using this module. Very recent Perls have a &quot;defer&quot; keyword that lets you automatically call functions like &quot;free&quot; when a block ends. This can be especially handy when you have multiple code paths or possible exceptions to keep track of.</p>

<pre> use feature 'defer';
 use FFI::Platypus::Memory qw( malloc free );
 sub run {
   my $ptr = malloc 66;
   defer { free $ptr };
   my $data = do_something($ptr);
   # do not need to remember to place free $ptr here, as it will
   # run through defer.
   return $data;
 }
</pre>
<p>If you are not lucky enough to have the &quot;defer&quot; feature in your version of Perl you may be able to use Feature::Compat::Defer, which will use the feature if available, and provides its own mostly compatible version if not.</p> <h2>FUNCTIONS</h2> <h3>calloc</h3>
<pre> my $pointer = calloc $count, $size;
</pre>
<p>The &quot;calloc&quot; function contiguously allocates enough space for <i>$count</i><i></i> objects that are <i></i><i>$size</i><i></i> bytes of memory each.</p> <h3>free</h3>
<pre> free $pointer;
</pre>
<p>The &quot;free&quot; function frees the memory allocated by &quot;malloc&quot;, &quot;calloc&quot;, &quot;realloc&quot; or &quot;strdup&quot;. It is important to only free memory that you yourself have allocated. A good way to crash your program is to try and free a pointer that some C library has returned to you.</p> <h3>malloc</h3>
<pre> my $pointer = malloc $size;
</pre>
<p>The &quot;malloc&quot; function allocates <i>$size</i><i></i> bytes of memory.</p> <h3>memcpy</h3>
<pre> memcpy $dst_pointer, $src_pointer, $size;
</pre>
<p>The &quot;memcpy&quot; function copies <i>$size</i><i></i> bytes from <i></i><i>$src_pointer</i><i></i> to <i></i><i>$dst_pointer</i><i></i>. It also returns <i></i><i>$dst_pointer</i><i></i>.</p> <h3>memset</h3>
<pre> memset $buffer, $value, $length;
</pre>
<p>The &quot;memset&quot; function writes <i>$length</i><i></i> bytes of <i></i><i>$value</i><i></i> to the address specified by <i></i><i>$buffer</i><i></i>.</p> <h3>realloc</h3>
<pre> my $new_pointer = realloc $old_pointer, $size;
</pre>
<p>The &quot;realloc&quot; function reallocates enough memory to fit <i>$size</i><i></i> bytes. It copies the existing data and frees <i></i><i>$old_pointer</i><i></i>.</p>
<p>If you pass &quot;undef&quot; in as <i>$old_pointer</i><i></i>, then it behaves exactly like &quot;malloc&quot;:</p>

<pre> my $pointer = realloc undef, 64; # same as malloc 64
</pre> <h3>strcpy</h3>
<pre> strcpy $opaque, $string;
</pre>
<p>Copies the string to the memory location pointed to by $opaque.</p> <h3>strdup</h3>
<pre> my $pointer = strdup $string;
</pre>
<p>The &quot;strdup&quot; function allocates enough memory to contain <i>$string</i><i></i> and then copies it to that newly allocated memory. This version of &quot;strdup&quot; returns an opaque pointer type, not a string type. This may seem a little strange, but returning a string type would not be very useful in Perl.</p> <h3>strndup</h3>
<pre> my $pointer = strndup $string, $max;
</pre>
<p>The same as &quot;strdup&quot; above, except at most $max characters will be copied in the new string.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
<dd>Main Platypus documentation.</dd>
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
