---
title: "Type::Tiny::Manual::UsingWithMouse(3)"
name: "type-tiny-manual-usingwithmouse"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-usingwithmouse/"
description: "Type::Tiny::Manual::UsingWithMouse – how to use Type::Tiny with Mouse"
---

<p>Type::Tiny::Manual::UsingWithMouse – how to use Type::Tiny with Mouse</p> <h2>MANUAL</h2>
<p>First read Type::Tiny::Manual::UsingWithMoo, Type::Tiny::Manual::UsingWithMoo2, and Type::Tiny::Manual::UsingWithMoo3. Everything in those parts of the manual should work exactly the same in Mouse.</p>
<p>This part of the manual will focus on Mouse-specifics.</p>
<p>Overall, Type::Tiny is less well-tested with Mouse than it is with Moose and Moo, but there are still a good number of test cases for using Type::Tiny with Mouse, and there are no known major issues with Type::Tiny's Mouse support.</p> <h3>Why Use Type::Tiny At All?</h3>
<p>Mouse does have a built-in type constraint system which is fairly convenient to use, but there are several reasons you should consider using Type::Tiny instead.</p>
<ul> <li>Type::Tiny provides helpful methods like &quot;where&quot; and &quot;plus_coercions&quot; that allow type constraints and coercions to be easily tweaked on a per-attribute basis. <p>Something like this is much harder to do with plain Mouse types:</p>  <pre>  has name =&gt; (
    is      =&gt; &quot;ro&quot;,
    isa     =&gt; Str-&gt;plus_coercions(
      ArrayRef[Str], sub { join &quot; &quot;, @$_ },
    ),
    coerce  =&gt; 1,
  );
    </pre> <p>Mouse tends to encourage defining coercions globally, so if you wanted one <b>Str</b> attribute to be able to coerce from <b>ArrayRef[Str]</b>, then <i>all</i> <b>Str</b> attributes would coerce from <b>ArrayRef[Str]</b>, and they'd all do that coercion in the same way. (Even if it might make sense to join by a space in some places, a comma in others, and a line break in others!)</p> </li> <li>Type::Tiny provides automatic deep coercions, so if type <b>Xyz</b> has a coercion, the following should &quot;just work&quot;:  <pre>  has xyzlist =&gt; ( is =&gt; 'ro', isa =&gt; ArrayRef[Xyz], coerce =&gt; 1 );
    </pre> </li> <li>Type::Tiny offers a wider selection of built-in types.</li> <li>By using Type::Tiny, you can use the same type constraints and coercions for attributes and method parameters, in Mouse and non-Mouse code.</li>
</ul> <h3>Type::Utils</h3>
<p>If you've used Mouse::Util::TypeConstraints, you may be accustomed to using a DSL for declaring type constraints:</p>

<pre>  use Mouse::Util::TypeConstraints;
  
  subtype 'Natural',
    as 'Int',
    where { $_ &gt; 0 };
</pre>
<p>There's a module called Type::Utils that provides a very similar DSL for declaring types in Type::Library-based type libraries.</p>

<pre>  package My::Types {
    use Type::Library -base;
    use Type::Utils;
    use Types::Standard qw( Int );
    
    declare 'Natural',
      as Int,
      where { $_ &gt; 0 };
  }
</pre>
<p>Personally I prefer the more object-oriented way to declare types though.</p>
<p>In Mouse you might also declare types like this within classes and roles too. Unlike Mouse, Type::Tiny doesn't keep types in a single global flat namespace, so this doesn't work quite the same with Type::Utils. It still creates the type, but it doesn't store it in any type library; the type is returned.</p>

<pre>  package My::Class {
    use Mouse;
    use Type::Utils;
    use Types::Standard qw( Int );
    
    my $Natural =          # store type in a variable
      declare 'Natural',
      as Int,
      where { $_ &gt; 0 };
    
    has number =&gt; ( is =&gt; 'ro', isa =&gt; $Natural );
  }
</pre>
<p>But really, isn't the object-oriented way cleaner?</p>

<pre>  package My::Class {
    use Mouse;
    use Types::Standard qw( Int );
    
    has number =&gt; (
      is   =&gt; 'ro',
      isa  =&gt; Int-&gt;where('$_ &gt; 0'),
    );
  }
</pre> <h3>Type::Tiny and MouseX::Types</h3>
<p>Types::Standard should be a drop-in replacement for MooseX::Types. And Types::Common::Numeric and Types::Common::String should easily replace MouseX::Types::Common::Numeric and MouseX::Types::Common::String.</p>
<p>That said, if you do with to use a mixture of Type::Tiny and MouseX::Types, they should fit together pretty seamlessly.</p>

<pre>  use Types::Standard qw( ArrayRef );
  use MouseX::Types::Mouse qw( Int );
  
  # this should just work
  my $list_of_nums = ArrayRef[Int];
  
  # and this
  my $list_or_num = ArrayRef | Int;
</pre> <h3>&quot;-mouse&quot; Import Parameter</h3>
<p>If you have read this far in the manual, you will know that this is the usual way to import type constraints:</p>

<pre>  use Types::Standard qw( Int );
</pre>
<p>And the &quot;Int&quot; which is imported is a function that takes no arguments and returns the <b>Int</b> type constraint, which is a blessed object in the Type::Tiny class.</p>
<p>Type::Tiny mocks the Mouse::Meta::TypeConstraint API so well that most Mouse and MouseX code will not be able to tell the difference.</p>
<p>But what if you need a real Mouse::Meta::TypeConstraint object?</p>

<pre>  use Types::Standard -mouse, qw( Int );
</pre>
<p>Now the &quot;Int&quot; function imported will return a genuine native Mouse type constraint.</p>
<p>This flag is mostly a throwback from when Type::Tiny native objects <i>didn't</i> directly work in Mouse. In 99.9% of cases, there is no reason to use it and plenty of reasons not to. (Mouse native type constraints don't offer helpful methods like &quot;plus_coercions&quot; and &quot;where&quot;.)</p> <h3>&quot;mouse_type&quot; Method</h3>
<p>Another quick way to get a native Mouse type constraint object from a Type::Tiny object is to call the &quot;mouse_type&quot; method:</p>

<pre>  use Types::Standard qw( Int );
  
  my $tiny_type   = Int;
  my $mouse_type  = $tiny_type-&gt;mouse_type;
</pre>
<p>Internally, this is what the &quot;-mouse&quot; flag makes imported functions do.</p> <h3>Type::Tiny Performance</h3>
<p>Type::Tiny should run pretty much as fast as Mouse types do. This is because, when possible, it will use Mouse's XS implementations of type checks to do the heavy lifting.</p>
<p>There are a few type constraints where Type::Tiny prefers to do things without Mouse's help though, for consistency and correctness. For example, the Mouse XS implementation of <b>Bool</b> is... strange... it accepts blessed objects that overload &quot;bool&quot;, but only if they return false. If they return true, it's a type constraint error.</p>
<p>Using Type::Tiny instead of Mouse's type constraints shouldn't make a significant difference to the performance of your code.</p> <h2>NEXT STEPS</h2>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::UsingWithMite <p>How to use Type::Tiny with Mite, including how to write an entire Perl project using clean Moose-like code and no non-core dependencies. (Not even dependencies on Mite or Type::Tiny!)</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
