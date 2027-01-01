---
title: "Types::Standard::CycleTuple(3)"
name: "types-standard-cycletuple"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-standard-cycletuple/"
description: "Types::Standard::CycleTuple – exporter utility for the CycleTuple type constraint"
---

<p>Types::Standard::CycleTuple – exporter utility for the CycleTuple type constraint</p> <h2>SYNOPSIS</h2>
<pre><code>  use Types::Standard -types;
  
  # Normal way to validate a list of pairs of integers.
  #
  CycleTuple-&gt;of( Int, Int )-&gt;assert_valid( [ 7, 49, 8, 64 ] );
  
  use Types::Standard::CycleTuple IntPairs =&gt; { of =&gt; [ Int, Int ] },
  
  # Exported shortcut
  #
  assert_IntPairs [ 7, 49, 8, 64 ];</code></pre><h2>STATUS</h2>
<p>This module is not covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>This is mostly internal code, but can also act as an exporter utility.</p> <h3>Exports</h3>
<p>Types::Standard::CycleTuple can be used experimentally as an exporter.</p>

<pre>  use Types::Standard 'Int';
  use Types::Standard::CycleTuple IntPairs =&gt; { of =&gt; [ Int, Int ] };
</pre>
<p>This will export the following functions into your namespace:</p>
<dl> 
<dt>&quot;IntPairs&quot;</dt> 
 
<dt>is_IntPairs( $value )</dt> 
 
<dt>assert_IntPairs( $value )</dt> 
 
<dt>to_IntPairs( $value )</dt> 

</dl>
<p>Multiple types can be exported at once:</p>

<pre>  use Types::Standard -types;
  use Types::Standard::CycleTuple (
    IntIntPairs   =&gt; { of =&gt; [ Int, Int ] },
    StrIntPairs   =&gt; { of =&gt; [ Str, Int ] },
  );
  
  assert_StrIntPairs [ one =&gt; 1, two =&gt; 2 ];   # should not die
</pre>
<p>It's possible to further constrain the cycletuple using &quot;where&quot;:</p>

<pre>  use Types::Standard::CycleTuple MyThing =&gt; { of =&gt; [ ... ], where =&gt; sub { ... } };
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Types::Standard.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
