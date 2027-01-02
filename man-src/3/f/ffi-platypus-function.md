---
title: "FFI::Platypus::Function(3)"
name: "ffi-platypus-function"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-function/"
description: "FFI::Platypus::Function – An FFI function object"
---

<p>FFI::Platypus::Function – An FFI function object</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Platypus 2.00;
 
 # call directly
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 my $f = $ffi-&gt;function(puts =&gt; ['string'] =&gt; 'int');
 $f-&gt;call("hello there");
 
 # attach as xsub and call (faster for repeated calls)
 $f-&gt;attach('puts');
 puts('hello there');</code></pre><h2>DESCRIPTION</h2>
<p>This class represents an unattached platypus function. For more context and better examples see FFI::Platypus.</p> <h2>METHODS</h2> <h3>attach</h3>
<pre> $f-&gt;attach($name);
 $f-&gt;attach($name, $prototype);
</pre>
<p>Attaches the function as an xsub (similar to calling attach directly from an FFI::Platypus instance). You may optionally include a prototype.</p> <h3>call</h3>
<pre> my $ret = $f-&gt;call(@arguments);
 my $ret = $f-&gt;(@arguments);
</pre>
<p>Calls the function and returns the result. You can also use the function object <b>like</b> a code reference.</p> <h3>sub_ref</h3>
<pre> my $code = $f-&gt;sub_ref;
</pre>
<p>Returns an anonymous code reference. This will usually be faster than using the &quot;call&quot; method above.</p> <h2>AUTHOR</h2>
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
