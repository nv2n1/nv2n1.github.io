---
title: "FFI::Platypus::Buffer(3)"
name: "ffi-platypus-buffer"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-buffer/"
description: "FFI::Platypus::Buffer – Convert scalars to C buffers"
---

<p>FFI::Platypus::Buffer – Convert scalars to C buffers</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Platypus::Buffer;
 my($pointer, $size) = scalar_to_buffer $scalar;
 my $scalar2 = buffer_to_scalar $pointer, $size;</code></pre><h2>DESCRIPTION</h2>
<p>A common pattern in C is to pass a &quot;buffer&quot; or region of memory into a function with a pair of arguments, an opaque pointer and the size of the memory region. In Perl the equivalent structure is a scalar containing a string of bytes. This module provides portable functions for converting a Perl string or scalar into a buffer and back.</p>
<p>These functions are implemented using pack and unpack and so they should be relatively fast.</p>
<p>Both functions are exported by default, but you can explicitly export one or neither if you so choose.</p>
<p>A better way to do this might be with custom types see FFI::Platypus::API and FFI::Platypus::Type. These functions were taken from the now obsolete FFI::Util module, as they may be useful in some cases.</p>
<p><b>Caution</b>: This module provides great power in the way that you interact with C code, but with that power comes great responsibility. Since you are dealing with blocks of memory you need to take care to understand the underlying ownership model of these pointers.</p> <h2>FUNCTIONS</h2> <h3>scalar_to_buffer</h3>
<pre> my($pointer, $size) = scalar_to_buffer $scalar;
</pre>
<p>Convert a string scalar into a buffer. Returned in order are a pointer to the start of the string scalar's memory region and the size of the region.</p>
<p>You should NEVER try to free $pointer.</p>
<p>When you pass this pointer and size into a C function, it has direct access to the data stored in your scalar, so it is important that you not resize or free the scalar while it is in use by the C code. Typically if you are passing a buffer into a C function which reads or writes to the buffer, but does not keep the pointer for later use you are okay. If the buffer is in use long term by the C code, then you should consider copying the buffer instead. For example:</p>

<pre> use FFI::Platypus::Buffer qw( scalar_to_buffer );
 use FFI::Platypus::Memory qw( malloc memcpy free )
 
 my($ptr, $size) = scalar_to_buffer $string;
 c_function_that_does_not_keep_ptr( $ptr, $size); # okay
 
 my($ptr, $size) = scalar_to_buffer $string;
 my $ptr_copy = malloc($size);
 memcpy($ptr_copy, $ptr, $size);
 c_function_that_DOES_keep_ptr( $ptr_copy, $size); # also okay
 
 ...
 
 # later when you know that the c code is no longer using the pointer
 # Since you allocated the copy, you are responsible for free'ing it.
 free($ptr_copy);
</pre> <h3>scalar_to_pointer</h3>
<pre> my $pointer = scalar_to_pointer $scalar;
</pre>
<p>Get the pointer to the scalar. (Similar to &quot;scalar_to_buffer&quot; above, but the size of the scalar is not computed or returned).</p>
<p>Not exported by default, but may be exported on request.</p> <h3>buffer_to_scalar</h3>
<pre> my $scalar = buffer_to_scalar $pointer, $size;
</pre>
<p>Convert the buffer region defined by the pointer and size into a string scalar.</p>
<p>Because of the way memory management works in Perl, the buffer is copied from the buffer into the scalar. If this pointer was returned from C land, then you should only free it if you allocated it.</p> <h3>grow</h3>
<pre> grow $scalar, $size, \%options;
</pre>
<p>Ensure that the scalar can contain at least $size bytes. The following are recognized:</p>
<dl> 
<dt>clear =&gt; <i>boolean</i></dt> 
<dd>If true, $scalar is cleared prior to being enlarged. This avoids copying the existing contents to the reallocated memory if they are not needed.  <pre>  For example, after
 
   $scalar = &quot;my string&quot;;
   grow $scalar, 100, { clear =&gt; 0 };
    </pre> <p>&quot;$scalar == &quot;my string&quot;&quot;, while after</p>  <pre>   $scalar = &quot;my string&quot;;
   grow $scalar, 100;
    </pre> <p>&quot;length($scalar) == 0&quot;</p> <p>It defaults to &quot;true&quot;.</p> </dd> 
<dt>set_length =&gt; <i>boolean</i></dt> 
<dd>If true, the length of the <i>string</i> in the $scalar is set to $size. (See the discussion in &quot;set_used_length&quot;.) This is useful if a foreign function writes exactly $size bytes to $scalar, as it avoids a subsequent call to &quot;set_used_length&quot;. Contrast this  <pre>  grow my $scalar, 100;
  read_exactly_100_bytes_into_scalar( scalar_to_pointer($scalar) );
  @chars = unpack( 'c*', $scalar );
    </pre> <p>with this:</p>  <pre>  grow my $scalar, 100, { set_length =&gt; 0 };
  read_exactly_100_bytes_into_scalar( scalar_to_pointer($scalar) );
  set_used_length( $scalar, 100 );
  @chars = unpack( 'c*', $scalar );
    </pre> <p>It defaults to &quot;true&quot;.</p> </dd>
</dl>
<p>Any pointers obtained with &quot;scalar_to_pointer&quot; or &quot;scalar_to_buffer&quot; are no longer valid after growing the scalar.</p>
<p>Not exported by default, but may be exported on request.</p> <h3>set_used_length</h3>
<pre> set_used_length $scalar, $length;
</pre>
<p>Update Perl's notion of the length of the string in the scalar. A string scalar keeps track of two lengths: the number of available bytes and the number of used bytes. When a string scalar is used as a buffer by a foreign function, it is necessary to indicate to Perl how many bytes were actually written to it so that Perl's string functions (such as &quot;substr&quot; or &quot;unpack&quot;) will work correctly.</p>
<p>If $length is larger than what the scalar can hold, it is set to the maximum possible size.</p>
<p>In the following example, the foreign routine &quot;read_doubles&quot; may fill the buffer with up to a set number of doubles, returning the number actually written.</p>

<pre>  my $sizeof_double = $ffi-&gt;sizeof( 'double' );
  my $max_doubles = 100;
  my $max_length = $max_doubles * $sizeof_double;
 
  my $buffer;                   # length($buffer) == 0
  grow $buffer, $max_length;    # length($buffer) is still  0
  my $pointer = scalar_to_pointer($buffer);
 
  my $num_read = read_doubles( $pointer, $max_doubles );
                                # length($buffer) is still == 0
 
  set_used_length $buffer, $num_read * $sizeof_double;
                                # length($buffer) is finally != 0
 
  # unpack the native doubles into a Perl array
  my @doubles = unpack( 'd*', $buffer );  # @doubles == $num_read
</pre>
<p>Not exported by default, but may be exported on request.</p> <h3>window</h3>
<pre> window $scalar, $pointer;
 window $scalar, $pointer, $size;
 window $scalar, $pointer, $size, $utf8;
</pre>
<p>This makes the scalar a read-only window into the arbitrary region of memory defined by $pointer, pointing to the start of the region and $size, the size of the region. If $size is omitted then it will assume a C style string and use the C &quot;strlen&quot; function to determine the size (the terminating '\0' will not be included).</p>
<p>This can be useful if you have a C function that returns a buffer pair (pointer, size), and want to access it from Perl without having to copy the data. This can also be useful when interfacing with programming languages that store strings as a address/length pair instead of a pointer to null-terminated sequence of bytes.</p>
<p>You can specify $utf8 to set the UTF-8 flag on the scalar. Note that the behavior of setting the UTF-8 flag on a buffer that does not contain UTF-8 as understood by the version of Perl that you are running is undefined.</p>
<p><i>Hint</i>: If you have a buffer that needs to be free'd by C once the scalar falls out of scope you can use Variable::Magic to apply magic to the scalar and free the pointer once it falls out of scope.</p>

<pre> use FFI::Platypus::Buffer qw( scalar_to_pointer );
 use FFI::Platypus::Memory qw( strdup free );
 use Variable::Magic qw( wizard cast );
 
 my $free_when_out_of_scope = wizard(
   free =&gt; sub {
     my $ptr = scalar_to_pointer ${$_[0]};
     free $ptr;
   }
 );
 
 my $ptr = strdup &quot;Hello Perl&quot;;
 my $scalar;
 window $scalar, $ptr, 10;
 cast $scalar, $free_when_out_of_scope;
 undef $ptr;  # don't need to track the pointer anymore.
 
 # we can now use scalar as a regular read-only Perl variable
 print $scalar, &quot;\n&quot;;  # prints &quot;Hello Perl&quot; without the \0
 
 # this will free the C pointer
 undef $scalar;
</pre>
<p><i>Hint</i>: Returning a scalar string from a Perl function actually copies the value. If you want to return a string without copying then you need to return a reference.</p>

<pre> sub c_string
 {
   my $ptr = strdup &quot;Hello Perl&quot;;
   my $scalar;
   window $scalar, $ptr, 10;
   cast $scalar, $free_when_out_of_scope;
   \$scalar;
 }
 
 my $ref = c_string();
 print $$ref, &quot;\n&quot;;  # prints &quot;Hello Perl&quot; without the \0
</pre>
<p>Not exported by default, but may be exported on request.</p> <h2>SEE ALSO</h2>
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
