---
title: "FFI::Platypus::Closure(3)"
name: "ffi-platypus-closure"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-closure/"
description: "FFI::Platypus::Closure – Platypus closure object"
---

<p>FFI::Platypus::Closure – Platypus closure object</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<p>create closure with OO interface</p><pre><code> use FFI::Platypus::Closure;
 my $closure = FFI::Platypus::Closure-&gt;new(sub { print "hello world\n" });</code></pre><p>create closure from Platypus object</p><pre><code> use FFI::Platypus 2.00;
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 my $closure = $ffi-&gt;closure(sub { print "hello world\n" });</code></pre><p>use closure</p><pre><code> $ffi-&gt;function(foo =&gt; ['()-&gt;void'] =&gt; 'void')-&gt;call($closure);</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a Perl code reference that can be called from compiled code. When you create a closure object, you can pass it into any function that expects a function pointer. Care needs to be taken with closures because compiled languages typically have a different way of handling lifetimes of objects. You have to make sure that if the compiled code is going to call a closure that the closure object is still in scope somewhere, or has been made sticky, otherwise you may get a segment violation or other mysterious crash.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $closure = FFI::Platypus::Closure-&gt;new($coderef);
</pre>
<p>Create a new closure object; $coderef must be a subroutine code reference.</p> <h2>METHODS</h2> <h3>call</h3>
<pre> $closure-&gt;call(@arguments);
 $closure-&gt;(@arguments);
</pre>
<p>Call the closure from Perl space. May also be invoked by treating the closure object as a code reference.</p> <h3>sticky</h3>
<pre> $closure-&gt;sticky;
</pre>
<p>Mark the closure sticky, meaning that it won't be free'd even if all the reference of the object fall out of scope.</p> <h3>unstick</h3>
<pre> $closure-&gt;unstick;
</pre>
<p>Unmark the closure as sticky.</p> <h2>AUTHOR</h2>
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
