---
title: "FFI::Platypus::Type::StringArray(3)"
name: "ffi-platypus-type-stringarray"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-type-stringarray/"
description: "FFI::Platypus::Type::StringArray – Platypus custom type for arrays of strings"
---

<p>FFI::Platypus::Type::StringArray – Platypus custom type for arrays of strings</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<p>In your C code:</p><pre><code> void
 takes_string_array(const char **array)
 {
   ...
 }
 
 void
 takes_fixed_string_array(const char *array[5])
 {
   ...
 }</code></pre><p>In your FFI::Platypus code:</p><pre><code> use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 $ffi-&gt;load_custom_type('::StringArray' =&gt; 'string_array');
 $ffi-&gt;load_custom_type('::StringArray' =&gt; 'string_5' =&gt; 5);
 
 $ffi-&gt;attach(takes_string_array =&gt; ['string_array'] =&gt; 'void');
 $ffi-&gt;attach(takes_fixed_string_array =&gt; ['string_5'] =&gt; 'void');
 
 my @list = qw( foo bar baz );
 
 takes_string_array(\@list);
 takes_fixed_string_array([qw( s1 s2 s3 s4 s5 )]);</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE</b>: The primary motivation for this custom type was originally to fill the void left by the fact that FFI::Platypus did not support arrays of strings by itself. Since 0.62 this support has been added, and that is probably what you want to use, but the semantics and feature set are slightly different, so there are cases where you might want to use this custom type.</p>
<p>This module provides a FFI::Platypus custom type for arrays of strings. The array is always NULL terminated. Return types are supported!</p>
<p>This custom type takes two optional arguments. The first is the size of arrays and the second is a default value to fill in any values that aren't provided when the function is called. If not default is provided then &quot;NULL&quot; will be passed in for those values.</p> <h2>SUPPORT</h2>
<p>If something does not work the way you think it should, or if you have a feature request, please open an issue on this project's GitHub Issue tracker:</p>
<p>&lt;https://github.com/plicease/FFI-Platypus-Type-StringArray/issues&gt;</p> <h2>CONTRIBUTING</h2>
<p>If you have implemented a new feature or fixed a bug then you may make a pull request on this project's GitHub repository:</p>
<p>&lt;https://github.com/plicease/FFI-Platypus-Type-StringArray/pulls&gt;</p>
<p>This project's GitHub issue tracker listed above is not Write-Only. If you want to contribute then feel free to browse through the existing issues and see if there is something you feel you might be good at and take a whack at the problem. I frequently open issues myself that I hope will be accomplished by someone in the future but do not have time to immediately implement myself.</p>
<p>Another good area to help out in is documentation. I try to make sure that there is good document coverage, that is there should be documentation describing all the public features and warnings about common pitfalls, but an outsider's or alternate view point on such things would be welcome; if you see something confusing or lacks sufficient detail I encourage documentation only pull requests to improve things.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
 
<dt>FFI::Platypus::Type::StringPointer</dt> 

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
