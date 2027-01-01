---
title: "Type::Tiny::Manual(3)"
name: "type-tiny-manual"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual/"
description: "Type::Tiny::Manual – an overview of Type::Tiny"
---

<p>Type::Tiny::Manual – an overview of Type::Tiny</p> <h2>SYNOPSIS</h2>
<p>Type::Tiny is a small Perl &lt;http://www.perl.org/&gt; class for writing type constraints, inspired by Moose's type constraint API and MooseX::Types. It has only one non-core dependency (and even that is simply a module that was previously distributed as part of Type::Tiny but has since been spun off), and can be used with Moose, Mouse, or Moo (or none of the above).</p><p>Type::Tiny is used by over 1000 Perl distributions on the CPAN (Comprehensive Perl Archive Network) and can be considered a stable and mature framework for efficiently and reliably enforcing data types.</p><p>Type::Tiny is bundled with Type::Library a framework for organizing type constraints into collections. Also bundled is Types::Standard, a Moose-inspired library of useful type constraints. Type::Params is also provided, to allow very fast checking and coercion of function and method parameters.</p><p>The following example gives you an idea of some of the features of these modules. If you don't understand it all, that's fine; that's what the rest of the manual is for. Although the example uses Moo, the "use Moo" could be changed to "use Moose" or "use Mouse" and it would still work.</p><pre><code>  use v5.36;
  
  package Horse {
    use Moo;
    use Types::Standard qw( Str Int Enum ArrayRef InstanceOf );
    use Type::Params qw( signature_for );
    use namespace::autoclean;
    
    has name =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Str,
      required =&gt; 1,
    );
    
    has gender =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Enum[qw( f m )],
    );
    
    has age =&gt; (
      is       =&gt; 'rw',
      isa      =&gt; Int-&gt;where( '$_ &gt;= 0' ),
    );
    
    has children =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; ArrayRef[ InstanceOf['Horse'] ],
      default  =&gt; sub { return [] },
    );
    
    signature_for add_child =&gt; (
      method     =&gt; Object,
      positional =&gt; [ InstanceOf['Horse'] ],
    );
    
    sub add_child ( $self, $child ) {
      push $self-&gt;children-&gt;@*, $child;
      return $self;
    }
  }
  
  package main;
  
  my $boldruler = Horse-&gt;new(
    name    =&gt; "Bold Ruler",
    gender  =&gt; 'm',
    age     =&gt; 16,
  );
  
  my $secretariat = Horse-&gt;new(
    name    =&gt; "Secretariat",
    gender  =&gt; 'm',
    age     =&gt; 0,
  );
  
  $boldruler-&gt;add_child( $secretariat );
  
  use Types::Standard qw( is_Object assert_Object );
  
  # is_Object will return a boolean
  #
  if ( is_Object $boldruler ) {
    say $boldruler-&gt;name;
  }
  
  # assert_Object will return $secretariat or die
  #
  say assert_Object( $secretariat )-&gt;name;</code></pre><h2>MANUAL</h2>
<p>Even if you are using Type::Tiny with other object-oriented programming toolkits (such as Moose or Mouse), you should start with the Moo sections of the manual. Most of the information is directly transferrable and the Moose and Mouse sections of the manual list the minor differences between using Type::Tiny with Moo and with them.</p>
<p>In general, this manual assumes you use Perl 5.36 or above and may use examples that do not work on older versions of Perl. Type::Tiny does work on earlier versions of Perl, but not all the examples and features in the manual will run without adjustment. (For instance, you may need to replace &quot;state&quot; variables with lexical variables, avoid the &quot;package NAME { BLOCK }&quot; syntax, unpack @_ instead of using subroutine signatures, etc.)</p>
<ul> <li>Type::Tiny::Manual::Installation <p>How to install Type::Tiny. If Type::Tiny is already installed, you can skip this.</p> </li> <li>Type::Tiny::Manual::UsingWithMoo <p>Basic use of Type::Tiny with Moo, including attribute type constraints, parameterized type constraints, coercions, and method parameter checking.</p> </li> <li>Type::Tiny::Manual::UsingWithMoo2 <p>Advanced use of Type::Tiny with Moo, including unions and intersections, &quot;stringifies_to&quot;, &quot;numifies_to&quot;, &quot;with_attribute_values&quot;, and &quot;where&quot;.</p> </li> <li>Type::Tiny::Manual::UsingWithMoo3 <p>There's more than one way to do it! Alternative ways of using Type::Tiny, including type registries, exported functions, and &quot;dwim_type&quot;.</p> </li> <li>Type::Tiny::Manual::Libraries <p>Defining your own type libraries, including extending existing libraries, defining new types, adding coercions, defining parameterizable types, and the declarative style.</p> </li> <li>Type::Tiny::Manual::UsingWithMoose <p>How to use Type::Tiny with Moose, including the advantages of Type::Tiny over built-in type constraints, and Moose-specific features.</p> </li> <li>Type::Tiny::Manual::UsingWithMouse <p>How to use Type::Tiny with Mouse, including the advantages of Type::Tiny over built-in type constraints, and Mouse-specific features.</p> </li> <li>Type::Tiny::Manual::UsingWithMite <p>How to use Type::Tiny with Mite, including how to write an entire Perl project using clean Moose-like code and no non-core dependencies. (Not even dependencies on Mite or Type::Tiny!)</p> </li> <li>Type::Tiny::Manual::UsingWithClassTiny <p>Including how to Type::Tiny in your object's &quot;BUILD&quot; method, and third-party shims between Type::Tiny and Class::Tiny.</p> </li> <li>Type::Tiny::Manual::UsingWithOther <p>Using Type::Tiny with Class::InsideOut, Params::Check, and Object::Accessor.</p> </li> <li>Type::Tiny::Manual::UsingWithTestMore <p>Type::Tiny for test suites.</p> </li> <li>Type::Tiny::Manual::Params <p>Advanced information on Type::Params, and using Type::Tiny with other signature modules like Function::Parameters and Kavorka.</p> </li> <li>Type::Tiny::Manual::NonOO <p>Type::Tiny in non-object-oriented code.</p> </li> <li>Type::Tiny::Manual::Optimization <p>Squeeze the most out of your CPU.</p> </li> <li>Type::Tiny::Manual::Coercions <p>Advanced information on coercions.</p> </li> <li>Type::Tiny::Manual::AllTypes <p>An alphabetical list of all type constraints bundled with Type::Tiny.</p> </li> <li>Type::Tiny::Manual::Policies <p>Policies related to Type::Tiny development.</p> </li> <li>Type::Tiny::Manual::Contributing <p>Contributing to Type::Tiny development.</p> </li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>The Type::Tiny homepage &lt;https://typetiny.toby.ink/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
