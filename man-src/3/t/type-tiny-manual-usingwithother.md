---
title: "Type::Tiny::Manual::UsingWithOther(3)"
name: "type-tiny-manual-usingwithother"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-usingwithother/"
description: "Type::Tiny::Manual::UsingWithOther – using Type::Tiny with Class::InsideOut, Params::Check, and Object::Accessor."
---

<p>Type::Tiny::Manual::UsingWithOther – using Type::Tiny with Class::InsideOut, Params::Check, and Object::Accessor.</p> <h2>MANUAL</h2>
<p>The antlers crew aren't the only object-oriented programming toolkits in Perl town. Although Type::Tiny might have been built with Moose, Mouse, and Moo in mind, it can be used with other toolkits.</p>
<p>These toolkits are... well... hmm... okay... they exist.</p>
<p>If you are starting a new project, there's very little reason not to use Class::Tiny, Moo, or Moose. So you're probably okay to skip this part of the fine manual and go straight to Type::Tiny::Manual::UsingWithTestMore.</p> <h3>Class::InsideOut</h3>
<p>You want Class::InsideOut 1.13 or above, which has support for blessed and overloaded objects (including Type::Tiny type constraints) for the &quot;get_hook&quot; and &quot;set_hook&quot; options.</p>

<pre>  package Person {
    use Class::InsideOut qw( public );
    use Types::Standard qw( Str Int );
    use Types::Common::Numeric qw( PositiveInt );
    use Type::Params qw( signature_for );
    
    # Type checks are really easy.
    # Just supply the type as a set hook.
    public name =&gt; my %_name, {
      set_hook =&gt; Str,
    };
    
    # Define a type that silently coerces negative values
    # to positive. It's silly, but it works as an example!
    my $Years = PositiveInt-&gt;plus_coercions(Int, q{ abs($_) });
    
    # Coercions are more annoying, but possible.
    public age =&gt; my %_age, {
      set_hook =&gt; sub { $_ = $Years-&gt;assert_coerce($_) },
    };
    
    # Parameter checking for methods is as expected.
    signature_for get_older =&gt; ( method =&gt; 1, positional =&gt; [ $Years ] );
    
    sub get_older ( $self, $years ) {
      $self-&gt;_set_age( $self-&gt;age + $years );
    }
  }
</pre> <h3>Params::Check and Object::Accessor</h3>
<p>The Params::Check allow() function, the &quot;allow&quot; option for the Params::Check check() function, and the input validation mechanism for Object::Accessor all work in the same way, which is basically a limited pure-Perl implementation of the smart match operator. While this doesn't directly support Type::Tiny constraints, it does support coderefs. You can use Type::Tiny's &quot;compiled_check&quot; method to obtain a suitable coderef.</p>
<p>Param::Check example:</p>

<pre>  my $tmpl = {
    name =&gt; { allow =&gt; Str-&gt;compiled_check },
    age  =&gt; { allow =&gt; Int-&gt;compiled_check },
  };
  check($tmpl, { name =&gt; &quot;Bob&quot;, age =&gt; 32 })
    or die Params::Check::last_error();
</pre>
<p>Object::Accessor example:</p>

<pre>  my $obj = Object::Accessor-&gt;new;
  $obj-&gt;mk_accessors(
    { name =&gt; Str-&gt;compiled_check },
    { age  =&gt; Int-&gt;compiled_check },
  );
</pre>
<p><i>Caveat:</i> Object::Accessor doesn't die when a value fails to meet its type constraint; instead it outputs a warning to STDERR. This behaviour can be changed by setting &quot;$Object::Accessor::FATAL = 1&quot;.</p> <h3>Class::Struct</h3>
<p>This is proof-of-concept of how Type::Tiny can be used to constrain attributes for Class::Struct. It's probably not a good idea to use this in production as it slows down &quot;UNIVERSAL::isa&quot; globally.</p>

<pre>  use Types::Standard -types;
  use Class::Struct;
  {
    my %MAP;
    my $orig_isa = \&amp;UNIVERSAL::isa;
    *UNIVERSAL::isa = sub {
      return $MAP{$1}-&gt;check($_[0])
        if $_[1] =~ /^CLASSSTRUCT::TYPETINY::(.+)$/ &amp;&amp; exists $MAP{$1};
      goto $orig;
    };
    my $orig_dn = \&amp;Type::Tiny::display_name;
    *Type::Tiny::display_name = sub {
      if (caller(1) eq 'Class::Struct') {
        $MAP{$_[0]{uniq}} = $_[0];
        return &quot;CLASSSTRUCT::TYPETINY::&quot;.$_[0]{uniq};
      }
      goto $orig_dn;
    };
  }
  struct Person =&gt; [ name =&gt; Str, age =&gt; Int ];
  my $bob = Person-&gt;new(
    name =&gt; &quot;Bob&quot;,
    age  =&gt; 21,
  );
  $bob-&gt;name(&quot;Robert&quot;);   # okay
  $bob-&gt;name([]);         # dies
</pre> <h3>Class::Plain</h3>
<p>There is not currently a high level of integration, but here's a quick example of type checking attributes in the constructor.</p>
<p>If any of your accessors are &quot;:rw&quot; then you would also need to add type checks to those.</p>

<pre>  use Class::Plain;
  
  class Point {
    use Types::Common -types, -sigs;
    
    field x :reader;
    field y :reader;
    
    signature_for new =&gt; (
      method =&gt; !!1,
      bless  =&gt; !!0,
      named  =&gt; [
        x =&gt; Int,
        y =&gt; Int,
      ],
    );
    
    method as_arrayref () {
      return [ $self-&gt;x, $self-&gt;y ];
    }
  }
</pre>
<p>The following signature may also be of interest:</p>

<pre>  signature_for new =&gt; (
    method   =&gt; !!1,
    multiple =&gt; [
      {
        named =&gt; [
          x =&gt; Int,
          y =&gt; Int,
        ],
        bless =&gt; !!0,
      },
      {
        positional =&gt; [ Int, Int ],
        goto_next  =&gt; sub {
          my ( $class, $x, $y ) = @_;
          return ( $class, { x =&gt; $x, y =&gt; $y } ),
        },
      },
    ],
  );
</pre>
<p>This would allow your class to be instantiated using any of the following:</p>

<pre>  my $point11 = Point-&gt;new( { x =&gt; 1, y =&gt; 1 } );
  my $point22 = Point-&gt;new(   x =&gt; 2, y =&gt; 2   );
  my $point33 = Point-&gt;new( 3, 3 );
</pre> <h2>NEXT STEPS</h2>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::UsingWithTestMore <p>Type::Tiny for test suites.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
