---
title: "Type::Tiny::Manual::NonOO(3)"
name: "type-tiny-manual-nonoo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-nonoo/"
description: "Type::Tiny::Manual::NonOO – Type::Tiny in non-object-oriented code"
---

<p>Type::Tiny::Manual::NonOO – Type::Tiny in non-object-oriented code</p> <h2>MANUAL</h2>
<p>Although Type::Tiny was designed with object-oriented programming in mind, especially Moose-style classes and roles, it can be used in procedural and imperative programming.</p>
<p>If you have read Type::Tiny::Manual::UsingWithMoo, you should understand how Type::Params can be used to validate method parameters. This same technique can be applied to regular subs too. More information about checking parameters can be found in Type::Tiny::Manual::Params.</p>
<p>The &quot;is_*&quot; and &quot;assert_*&quot; functions exported by type libraries may be useful in non-OO code too. See Type::Tiny::Manual::UsingWithMoo3.</p> <h3>Type::Tiny and Smart Match</h3>
<p>Perl 5.10 introduced the smart match operator &quot;~~&quot;, which has since been deprecated because though the general idea is fairly sound, the details were a bit messy.</p>
<p>Nevertheless, Type::Tiny has support for smart match and I'm documenting it here because there's nowhere better to put it.</p>
<p>The following can be used as to check if a value passes a type constraint:</p>

<pre>  $value ~~ SomeType
</pre>
<p>Where it gets weird is if $value is an object and overloads &quot;~~&quot;. Which overload of &quot;~~&quot; wins? I don't know.</p>
<p>Better to use:</p>

<pre>  SomeType-&gt;check( $value )   # more reliable, probably faster
  is_SomeType($value)         # more reliable, definitely faster
</pre>
<p>It's also possible to do:</p>

<pre>  $value ~~ SomeType-&gt;coercion
</pre>
<p>This checks to see if $value matches any type that can be coerced to <b>SomeType</b>.</p>
<p>But better to use:</p>

<pre>  SomeType-&gt;coercion-&gt;has_coercion_for_value( $value )
</pre> <h3>&quot;given&quot; and &quot;when&quot;</h3>
<p>Related to the smart match operator is the &quot;given&quot;/&quot;when&quot; syntax.</p>
<p>This will not do what you want it to do:</p>

<pre>  use Types::Standard qw( Str Int );
  
  given ( $value ) {
    when ( Int ) { ... }
    when ( Str ) { ... }
  }
</pre>
<p>This will do what you wanted:</p>

<pre>  use Types::Standard qw( is_Str is_Int );
  
  given ( $value ) {
    when ( \&amp;is_Int ) { ... }
    when ( \&amp;is_Str ) { ... }
  }
</pre>
<p>Sorry, that's just how Perl be.</p>
<p>Better though:</p>

<pre>  use Types::Standard qw( Str Int );
  use Type::Utils qw( match_on_type );
  
  match_on_type $value =&gt; (
    Str, sub { ... },
    Int, sub { ... },
  );
</pre>
<p>If this is part of a loop or other frequently called bit of code, you can compile the checks once and use them many times:</p>

<pre>  use Types::Standard qw( Str Int );
  use Type::Utils qw( compile_match_on_type );
  
  my $dispatch_table = compile_match_on_type(
    Str, sub { ... },
    Int, sub { ... },
  );
  
  $dispatch_table-&gt;($_) for @lots_of_values;
</pre>
<p>As with most things in Type::Tiny, those coderefs can be replaced by strings of Perl code.</p> <h2>NEXT STEPS</h2>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::Optimization <p>Squeeze the most out of your CPU.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
