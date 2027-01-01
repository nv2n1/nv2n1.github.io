---
title: "Type::Tiny::Manual::UsingWithMoo3(3)"
name: "type-tiny-manual-usingwithmoo3"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-usingwithmoo3/"
description: "Type::Tiny::Manual::UsingWithMoo3 – alternative use of Type::Tiny with Moo"
---

<p>Type::Tiny::Manual::UsingWithMoo3 – alternative use of Type::Tiny with Moo</p> <h2>MANUAL</h2> <h3>Type Registries</h3>
<p>In all the examples so far, we have imported a collection of type constraints into each class:</p>

<pre>  package Horse {
    use Moo;
    use Types::Standard qw( Str ArrayRef HashRef Int Any InstanceOf );
    use Types::Common::Numeric qw( PositiveInt );
    use Types::Common::String qw( NonEmptyStr );
    
    has name    =&gt; ( is =&gt; 'ro', isa =&gt; Str );
    has father  =&gt; ( is =&gt; 'ro', isa =&gt; InstanceOf[&quot;Horse&quot;] );
    ...;
  }
</pre>
<p>This creates a bunch of subs in the Horse namespace, one for each type. We've used namespace::autoclean to clean these up later.</p>
<p>But it is also possible to avoid pulling all these into the Horse namespace. Instead we'll use a type registry:</p>

<pre>  package Horse {
    use Moo;
    use Type::Registry qw( t );
    
    t-&gt;add_types('-Standard');
    t-&gt;add_types('-Common::String');
    t-&gt;add_types('-Common::Numeric');
    
    t-&gt;alias_type('InstanceOf[&quot;Horse&quot;]' =&gt; 'Horsey');
    
    has name     =&gt; ( is =&gt; 'ro', isa =&gt; t('Str') );
    has father   =&gt; ( is =&gt; 'ro', isa =&gt; t('Horsey') );
    has mother   =&gt; ( is =&gt; 'ro', isa =&gt; t('Horsey') );
    has children =&gt; ( is =&gt; 'ro', isa =&gt; t('ArrayRef[Horsey]') );
    ...;
  }
</pre>
<p>You don't even need to import the t() function. Types::Registry can be used in an entirely object-oriented way.</p>

<pre>  package Horse {
    use Moo;
    use Type::Registry;
    
    my $reg = Type::Registry-&gt;for_me;
    
    $reg-&gt;add_types('-Standard');
    $reg-&gt;add_types('-Common::String');
    $reg-&gt;add_types('-Common::Numeric');
    
    $reg-&gt;alias_type('InstanceOf[&quot;Horse&quot;]' =&gt; 'Horsey');
    
    has name =&gt; ( is =&gt; 'ro', isa =&gt; $reg-&gt;lookup('Str') );
    ...;
  }
</pre>
<p>You could create two registries with entirely different definitions for the same named type.</p>

<pre>  my $dracula = Aristocrat-&gt;new(name =&gt; 'Dracula');
  
  package AristocracyTracker {
    use Type::Registry;
    
    my $reg1 = Type::Registry-&gt;new;
    $reg1-&gt;add_types('-Common::Numeric');
    $reg1-&gt;alias_type('PositiveInt' =&gt; 'Count');
    
    my $reg2 = Type::Registry-&gt;new;
    $reg2-&gt;add_types('-Standard');
    $reg2-&gt;alias_type('InstanceOf[&quot;Aristocrat&quot;]' =&gt; 'Count');
    
    $reg1-&gt;lookup(&quot;Count&quot;)-&gt;assert_valid(&quot;1&quot;);
    $reg2-&gt;lookup(&quot;Count&quot;)-&gt;assert_valid($dracula);
  }
</pre>
<p>Type::Registry uses &quot;AUTOLOAD&quot;, so things like this work:</p>

<pre>  $reg-&gt;ArrayRef-&gt;of( $reg-&gt;Int );
</pre>
<p>Although you can create as many registries as you like, Type::Registry will create a default registry for each package.</p>

<pre>  # Create a new empty registry.
  # 
  my $reg = Type::Registry-&gt;new;
  
  # Get the default registry for my package.
  # It will be pre-populated with any types we imported using `use`.
  #
  my $reg = Type::Registry-&gt;for_me;
  
  # Get the default registry for some other package.
  #
  my $reg = Type::Registry-&gt;for_class(&quot;Horse&quot;);
</pre>
<p>Type registries are a convenient place to store a bunch of types without polluting your namespace. They are not the same as type libraries though. Types::Standard, Types::Common::String, and Types::Common::Numeric are type libraries; packages that export types for others to use. We will look at how to make one of those later.</p>
<p>For now, here's the best way to think of the difference:</p>
<ul> <li>Type registry <p>Curate a collection of types for me to use here in this class. This collection is an implementation detail.</p> </li> <li>Type library <p>Export a collection of types to be used across multiple classes. This collection is part of your API.</p> </li>
</ul> <h3>Importing Functions</h3>
<p>We've seen how, for instance, Types::Standard exports a sub called &quot;Int&quot; that returns the <b>Int</b> type object.</p>

<pre>  use Types::Standard qw( Int );
  
  my $type = Int;
  $type-&gt;check($value) or die $type-&gt;get_message($value);
</pre>
<p>Type libraries are also capable of exporting other convenience functions.</p>
<p><i>&quot;is_*&quot;</i><i></i></p>
<p>This is a shortcut for checking a value meets a type constraint:</p>

<pre>  use Types::Standard qw( is_Int );
  
  if ( is_Int $value ) {
    ...;
  }
</pre>
<p>Calling is_Int($value) will often be marginally faster than calling &quot;Int-&gt;check($value)&quot; because it avoids a method call. (Method calls in Perl end up slower than normal function calls.)</p>
<p>Using things like &quot;is_ArrayRef&quot; in your code might be preferable to &quot;ref($value) eq &quot;ARRAY&quot;&quot; because it's neater, leads to more consistent type checking, and might even be faster. (Type::Tiny can be pretty fast; it is sometimes able to export these functions as XS subs.)</p>
<p>If checking type constraints like &quot;is_ArrayRef&quot; or &quot;is_InstanceOf&quot;, there's no way to give a parameter. &quot;is_ArrayRef[Int]($value)&quot; doesn't work, and neither does &quot;is_ArrayRef(Int, $value)&quot; nor &quot;is_ArrayRef($value, Int)&quot;. For some types like &quot;is_InstanceOf&quot;, this makes them fairly useless; without being able to give a class name, it just acts the same as &quot;is_Object&quot;. See &quot;Exporting Parameterized Types&quot; for a solution. Also, check out isa.</p>
<p>There also exists a generic &quot;is&quot; function.</p>

<pre>  use Types::Standard qw( ArrayRef Int );
  use Type::Utils qw( is );
  
  if ( is ArrayRef[Int], \@numbers ) {
    ...;
  }
</pre>
<p><i>&quot;assert_*&quot;</i><i></i></p>
<p>While is_Int($value) returns a boolean, assert_Int($value) will throw an error if the value does not meet the constraint, and return the value otherwise. So you can do:</p>

<pre>  my $sum = assert_Int($x) + assert_Int($y);
</pre>
<p>And you will get the sum of integers $x and $y, and an explosion if either of them is not an integer!</p>
<p>Assert is useful for quick parameter checks if you are avoiding Type::Params for some strange reason:</p>

<pre>  sub add_numbers {
    my $x = assert_Num(shift);
    my $y = assert_Num(shift);
    return $x + $y;
  }
</pre>
<p>You can also use a generic &quot;assert&quot; function.</p>

<pre>  use Type::Utils qw( assert );
  
  sub add_numbers {
    my $x = assert Num, shift;
    my $y = assert Num, shift;
    return $x + $y;
  }
</pre>
<p><i>&quot;to_*&quot;</i><i></i></p>
<p>This is a shortcut for coercion:</p>

<pre>  my $truthy = to_Bool($value);
</pre>
<p>It trusts that the coercion has worked okay. You can combine it with an assertion if you want to make sure.</p>

<pre>  my $truthy = assert_Bool(to_Bool($value));
</pre>
<p><i>Shortcuts for exporting functions</i></p>
<p>This is a little verbose:</p>

<pre>  use Types::Standard qw( Bool is_Bool assert_Bool to_Bool );
</pre>
<p>Isn't this a little bit nicer?</p>

<pre>  use Types::Standard qw( +Bool );
</pre>
<p>The plus sign tells a type library to export not only the type itself, but all of the convenience functions too.</p>
<p>You can also use:</p>

<pre>  use Types::Standard -types;   # export Int, Bool, etc
  use Types::Standard -is;      # export is_Int, is_Bool, etc
  use Types::Standard -assert;  # export assert_Int, assert_Bool, etc
  use Types::Standard -to;      # export to_Bool, etc
  use Types::Standard -all;     # just export everything!!!
</pre>
<p>So if you imagine the functions exported by Types::Standard are like this:</p>

<pre>  qw(
    Str             is_Str          assert_Str
    Num             is_Num          assert_Num
    Int             is_Int          assert_Int
    Bool            is_Bool         assert_Bool     to_Bool
    ArrayRef        is_ArrayRef     assert_ArrayRef
  );
  # ... and more
</pre>
<p>Then &quot;+&quot; exports a horizontal group of those, and &quot;-&quot; exports a vertical group.</p> <h3>Exporting Parameterized Types</h3>
<p>It's possible to export parameterizable types like <b>ArrayRef</b>, but it is also possible to export <i>parameterized</i> types.</p>

<pre>  use Types::Standard qw( ArrayRef Int );
  use Types::Standard (
    '+ArrayRef' =&gt; { of =&gt; Int, -as =&gt; 'IntList' },
  );
  
  has numbers =&gt; (is =&gt; 'ro', isa =&gt; IntList);
</pre>
<p>Using is_IntList($value) should be significantly faster than &quot;ArrayRef-&gt;of(Int)-&gt;check($value)&quot;.</p>
<p>This trick only works for parameterized types that have a single parameter, like <b>ArrayRef</b>, <b>HashRef</b>, <b>InstanceOf</b>, etc. (Sorry, &quot;Dict&quot; and &quot;Tuple&quot;!)</p>
<p>Since Type::Tiny 2.8.0 there has been experimental support for a different way of exporting parameterized versions of certain parameterizable type constraints.</p>

<pre>  use Types::Standard -types;
  use Types::Standard::ArrayRef (
    IntList         =&gt; { of =&gt; Int },
    StrList         =&gt; { of =&gt; Str },
    NonEmptyStrList =&gt; { of =&gt; Str-&gt;where( sub { length($_) &gt; 0 } ) },
    StrNonEmptyList =&gt; { of =&gt; Str, where =&gt; sub { @$_ &gt; 0 } },
    NEStrNEList     =&gt; {
      of    =&gt; Str-&gt;where( sub { length($_) &gt; 0 } ),
      where =&gt; sub { @$_ &gt; 0 },
    },
  );
  
  assert_IntList [ 1.. 5 ];                      # doesn't die
  
  is_NonEmptyStrList [ &quot;foo&quot;, &quot;bar&quot; ];           # ==&gt; true
  is_NonEmptyStrList [ &quot;foo&quot;, &quot;&quot; ];              # ==&gt; false
  is_NonEmptyStrList [];                         # ==&gt; true
  
  is_StrNonEmptyList [ &quot;foo&quot;, &quot;bar&quot; ];           # ==&gt; true
  is_StrNonEmptyList [ &quot;foo&quot;, &quot;&quot; ];              # ==&gt; true
  is_StrNonEmptyList [];                         # ==&gt; false
  
  is_NEStrNEList [ &quot;foo&quot;, &quot;bar&quot; ];               # ==&gt; true
  is_NEStrNEList [ &quot;foo&quot;, &quot;&quot; ];                  # ==&gt; false
  is_NEStrNEList [];                             # ==&gt; false
</pre>
<p>And of course &quot;where&quot; also accepts a string of Perl code.</p> <h3>Lexical imports</h3>
<p>Type::Tiny 2.0 combined with Perl 5.37.2+ allows lexically scoped imports. So:</p>

<pre>  my $is_ok = do {
    use Types::Standard -lexical, qw( Str ArrayRef );
    ArrayRef-&gt;of( Str )-&gt;check( \@things );
  };
  
  # The Str and ArrayRef types aren't defined here.
</pre> <h3>Do What I Mean!</h3>
<pre>  use Type::Utils qw( dwim_type );
  
  my $type = dwim_type(&quot;ArrayRef[Int]&quot;);
</pre>
<p>&quot;dwim_type&quot; will look up a type constraint from a string and attempt to guess what you meant.</p>
<p>If it's a type constraint that you seem to have imported with &quot;use&quot;, then it should find it. Otherwise, if you're using Moose or Mouse, it'll try asking those. Or if it's in Types::Standard, it'll look there. And if it still has no idea, then it will assume dwim_type(&quot;Foo&quot;) means dwim_type(&quot;InstanceOf['Foo']&quot;).</p>
<p>It just does a big old bunch of guessing.</p>
<p>The &quot;is&quot; function will use &quot;dwim_type&quot; if you pass it a string as a type.</p>

<pre>  use Type::Utils qw( is );
  
  if ( is &quot;ArrayRef[Int]&quot;, \@numbers ) {
    ...;
  }
</pre> <h3>Types::Common</h3>
<p>Notice that in a lot of examples we're importing one or two functions each from a few different modules:</p>

<pre>  use Types::Common::Numeric qw( PositiveInt );
  use Types::Common::String qw( NonEmptyStr );
  use Types::Standard qw( ArrayRef Slurpy );
  use Type::Params qw( signature_for );
</pre>
<p>A module called Types::Common exists which acts as a single place you can use for importing most of Type::Tiny's commonly used types and functions.</p>

<pre>  use Types::Common qw(
    PositiveInt NonEmptyStr ArrayRef Slurpy
    signature_for
  );
</pre>
<p>Types::Common provides:</p>
<ul> <li>All the types from Types::Standard.</li> <li>All the types from Types::Common::Numeric and Types::Common::String.</li> <li>All the types from Types::TypeTiny.</li> <li>The &quot;-sigs&quot; tag from Type::Params.</li> <li>The t() function from Type::Registry.</li>
</ul> <h2>NEXT STEPS</h2>
<p>You now know pretty much everything there is to know about how to use type libraries.</p>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::Libraries <p>Defining your own type libraries, including extending existing libraries, defining new types, adding coercions, defining parameterizable types, and the declarative style.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
