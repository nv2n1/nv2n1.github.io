---
title: "FFI::Platypus::API(3)"
name: "ffi-platypus-api"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-api/"
description: "FFI::Platypus::API – Platypus arguments and return value API for custom types"
---

<p>FFI::Platypus::API – Platypus arguments and return value API for custom types</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> package FFI::Platypus::Type::MyCustomType;
 
 use FFI::Platypus::API;
 
 sub ffi_custom_type_api_1
 {
   {
     native_type =&gt; 'uint32',
     perl_to_native =&gt; sub {
       my($value, $i) = @_;
       # Translates ($value) passed in from Perl
       # into ($value+1, $value+2)
       arguments_set_uint32($i, $value+1);
       arguments_set_uint32($i+1, $value+2);
     },
     argument_count =&gt; 2,
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE</b>: I added this interface early on to FFI::Platypus, but haven't used it much, generally finding function wrappers to be a more powerful (although possibly not as fast) interface. It has thus not been tested as much as the rest of Platypus. If you feel the need to use this interface please coordinate with the Platypus developers.</p>
<p>The custom types API for FFI::Platypus allows you to set multiple C arguments from a single Perl argument as a common type. This is sometimes useful for pointer / size pairs which are a common pattern in C, but are usually represented by a single value (a string scalar) in Perl.</p>
<p>The custom type API is somewhat experimental, and you should expect some changes as needs arise (I won't break compatibility lightly, however).</p> <h2>FUNCTIONS</h2>
<p>These functions are only valid within a custom type callback.</p> <h3>arguments_count</h3>
<pre> my $count = argument_count;
</pre>
<p>Returns the total number of native arguments.</p> <h3>arguments_get_sint8</h3>
<pre> my $sint8 = arguments_get_sint8 $i;
</pre>
<p>Get the 8 bit signed integer argument from position <i>$i</i><i></i>.</p> <h3>arguments_set_sint8</h3>
<pre> arguments_set_sint8 $i, $sint8;
</pre>
<p>Set the 8 bit signed integer argument at position <i>$i</i><i></i> to <i></i><i>$sint8</i><i></i>.</p> <h3>arguments_get_uint8</h3>
<pre> my $uint8 = arguments_get_uint8 $i;
</pre>
<p>Get the 8 bit unsigned integer argument from position <i>$i</i><i></i>.</p> <h3>arguments_set_uint8</h3>
<pre> arguments_set_uint8 $i, $uint8;
</pre>
<p>Set the 8 bit unsigned integer argument at position <i>$i</i><i></i> to <i></i><i>$uint8</i><i></i>.</p> <h3>arguments_get_sint16</h3>
<pre> my $sint16 = arguments_get_sint16 $i;
</pre>
<p>Get the 16 bit signed integer argument from position <i>$i</i><i></i>.</p> <h3>arguments_set_sint16</h3>
<pre> arguments_set_sint16 $i, $sint16;
</pre>
<p>Set the 16 bit signed integer argument at position <i>$i</i><i></i> to <i></i><i>$sint16</i><i></i>.</p> <h3>arguments_get_uint16</h3>
<pre> my $uint16 = arguments_get_uint16 $i;
</pre>
<p>Get the 16 bit unsigned integer argument from position <i>$i</i><i></i>.</p> <h3>arguments_set_uint16</h3>
<pre> arguments_set_uint16 $i, $uint16;
</pre>
<p>Set the 16 bit unsigned integer argument at position <i>$i</i><i></i> to <i></i><i>$uint16</i><i></i>.</p> <h3>arguments_get_sint32</h3>
<pre> my $sint32 = arguments_get_sint32 $i;
</pre>
<p>Get the 32 bit signed integer argument from position <i>$i</i><i></i>.</p> <h3>arguments_set_sint32</h3>
<pre> arguments_set_sint32 $i, $sint32;
</pre>
<p>Set the 32 bit signed integer argument at position <i>$i</i><i></i> to <i></i><i>$sint32</i><i></i>.</p> <h3>arguments_get_uint32</h3>
<pre> my $uint32 = arguments_get_uint32 $i;
</pre>
<p>Get the 32 bit unsigned integer argument from position <i>$i</i><i></i>.</p> <h3>arguments_set_uint32</h3>
<pre> arguments_set_uint32 $i, $uint32;
</pre>
<p>Set the 32 bit unsigned integer argument at position <i>$i</i><i></i> to <i></i><i>$uint32</i><i></i>.</p> <h3>arguments_get_sint64</h3>
<pre> my $sint64 = arguments_get_sint64 $i;
</pre>
<p>Get the 64 bit signed integer argument from position <i>$i</i><i></i>.</p> <h3>arguments_set_sint64</h3>
<pre> arguments_set_sint64 $i, $sint64;
</pre>
<p>Set the 64 bit signed integer argument at position <i>$i</i><i></i> to <i></i><i>$sint64</i><i></i>.</p> <h3>arguments_get_uint64</h3>
<pre> my $uint64 = arguments_get_uint64 $i;
</pre>
<p>Get the 64 bit unsigned integer argument from position <i>$i</i><i></i>.</p> <h3>arguments_set_uint64</h3>
<pre> arguments_set_uint64 $i, $uint64;
</pre>
<p>Set the 64 bit unsigned integer argument at position <i>$i</i><i></i> to <i></i><i>$uint64</i><i></i>.</p> <h3>arguments_get_float</h3>
<pre> my $float = arguments_get_float $i;
</pre>
<p>Get the floating point argument from position <i>$i</i><i></i>.</p> <h3>arguments_set_float</h3>
<pre> arguments_set_float $i, $float;
</pre>
<p>Set the floating point argument at position <i>$i</i><i></i> to <i></i><i>$float</i><i></i></p> <h3>arguments_get_double</h3>
<pre> my $double = arguments_get_double $i;
</pre>
<p>Get the double precision floating point argument from position <i>$i</i><i></i>.</p> <h3>arguments_set_double</h3>
<pre> arguments_set_double $i, $double;
</pre>
<p>Set the double precision floating point argument at position <i>$i</i><i></i> to <i></i><i>$double</i><i></i></p> <h3>arguments_get_pointer</h3>
<pre> my $pointer = arguments_get_pointer $i;
</pre>
<p>Get the pointer argument from position <i>$i</i><i></i>.</p> <h3>arguments_set_pointer</h3>
<pre> arguments_set_pointer $i, $pointer;
</pre>
<p>Set the pointer argument at position <i>$i</i><i></i> to <i></i><i>$pointer</i><i></i>.</p> <h3>arguments_get_string</h3>
<pre> my $string = arguments_get_string $i;
</pre>
<p>Get the string argument from position <i>$i</i><i></i>.</p> <h3>arguments_set_string</h3>
<pre> arguments_set_string $i, $string;
</pre>
<p>Set the string argument at position <i>$i</i><i></i> to <i></i><i>$string</i><i></i>.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 

</dl>
<p>Examples of use:</p>
<dl> 
<dt>FFI::Platypus::Type::PointerSizeBuffer</dt> 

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
