---
title: "Types::Standard::Map(3)"
name: "types-standard-map"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-standard-map/"
description: "Types::Standard::Map – exporter utility for the Map type constraint"
---

<p>Types::Standard::Map – exporter utility for the Map type constraint</p> <h2>SYNOPSIS</h2>
<pre><code>  use Types::Standard -types;
  
  # Normal way to validate map.
  #
  Map-&gt;of( Int, Str )-&gt;assert_valid( { 1 =&gt; "one" } );
  
  use Types::Standard::Map IntsToStrs =&gt; { keys =&gt; Int, values =&gt; Str },
  
  # Exported shortcut
  #
  assert_IntsToStrs { 1 =&gt; "one" };</code></pre><h2>STATUS</h2>
<p>This module is not covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>This is mostly internal code, but can also act as an exporter utility.</p> <h3>Exports</h3>
<p>Types::Standard::Map can be used experimentally as an exporter.</p>

<pre>  use Types::Standard 'Int';
  use Types::Standard::Map IntsToStrs =&gt; { keys =&gt; Int, values =&gt; Str },
</pre>
<p>This will export the following functions into your namespace:</p>
<dl> 
<dt>&quot;IntsToStrs&quot;</dt> 
 
<dt>is_IntsToStrs( $value )</dt> 
 
<dt>assert_IntsToStrs( $value )</dt> 
 
<dt>to_IntsToStrs( $value )</dt> 

</dl>
<p>Multiple types can be exported at once:</p>

<pre>  use Types::Standard -types;
  use Types::Standard::Map (
    IntsToStrs  =&gt; { keys =&gt; Int, values =&gt; Str },
    StrsToInts  =&gt; { keys =&gt; Str, values =&gt; Int },
  );
  
  assert_StrsToInts { two =&gt; 2 };   # should not die
</pre>
<p>It's possible to further constrain the hashref using &quot;where&quot;:</p>

<pre>  use Types::Standard::Dict MyThing =&gt; {
    keys   =&gt; Str-&gt;where( sub { ... } ),
    values =&gt; Int-&gt;where( sub { ... } ),
    where  =&gt; sub { ... },
  };
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Types::Standard.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
