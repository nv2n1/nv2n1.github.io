---
title: "Type::Tiny::Manual::UsingWithMoo2(3)"
name: "type-tiny-manual-usingwithmoo2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-usingwithmoo2/"
description: "Type::Tiny::Manual::UsingWithMoo2 – advanced use of Type::Tiny with Moo"
---

<p>Type::Tiny::Manual::UsingWithMoo2 – advanced use of Type::Tiny with Moo</p> <h2>MANUAL</h2> <h3>What is a Type?</h3>
<p>So far all the examples have shown you how to work with types, but we haven't looked at what a type actually <i>is</i>.</p>

<pre>  use Types::Standard qw( Int );
  my $type = Int;
</pre>
<p>&quot;Int&quot; in the above code is just a function called with zero arguments which returns a blessed Perl object. It is this object that defines what the <b>Int</b> type is and is responsible for checking values meet its definition.</p>

<pre>  use Types::Standard qw( HashRef Int );
  my $type = HashRef[Int];
</pre>
<p>The &quot;HashRef&quot; function, if called with no parameters returns the object defining the <b>HashRef</b> type, just like the &quot;Int&quot; function did before. But the difference here is that it's called with a parameter, an arrayref containing the <b>Int</b> type object. It uses this to make the <b>HashRef[Int]</b> type and returns that.</p>
<p>Like any object, you can call methods on it. The most important methods to know about are:</p>

<pre>  # check the value and return a boolean
  #
  $type-&gt;check($value);
  
  # return an error message about $value failing the type check
  # but don't actually check the value
  #
  $type-&gt;get_message($value);
  
  # coerce the value
  #
  my $coerced = $type-&gt;coerce($value);
</pre>
<p>We've already seen some other methods earlier in the tutorial.</p>

<pre>  # create a new type, same as the old type, but that has coercions
  #
  my $new_type = $type-&gt;plus_coercions( ... );
  
  # different syntax for parameterized types
  #
  my $href = HashRef;
  my $int = Int;
  my $href_of_int = $href-&gt;of($int);
</pre>
<p>So now you should understand this:</p>

<pre>  use Types::Standard qw( ArrayRef Dict Optional );
  use Types::Common::Numeric qw( PositiveInt );
  use Types::Common::String qw( NonEmptyStr );
  
  my $RaceInfo = Dict[
    year    =&gt; PositiveInt,
    race    =&gt; NonEmptyStr,
    jockey  =&gt; Optional[NonEmptyStr],
  ];
  
  has latest_event  =&gt; ( is =&gt; 'rw', isa =&gt; $RaceInfo );
  has wins          =&gt; ( is =&gt; 'rw', isa =&gt; ArrayRef[$RaceInfo] );
  has losses        =&gt; ( is =&gt; 'rw', isa =&gt; ArrayRef[$RaceInfo] );
</pre>
<p>This can help you avoid repetition if you have a complex parameterized type that you need to reuse a few times.</p> <h3>&quot;where&quot;</h3>
<p>One of the most useful methods you can call on a type object is &quot;where&quot;.</p>

<pre>  use Types::Standard qw( Int );
  
  has lucky_number =&gt; (
    is   =&gt; 'ro',
    isa  =&gt; Int-&gt;where(sub { $_ != 13 }),
  );
</pre>
<p>I think you already understand what it does. It creates a new type constraint on the fly, restricting the original type.</p>
<p>Like with coercions, these restrictions can be expressed as a coderef or as a string of Perl code, operating on the $_ variable. And like with coercions, using a string of code will result in better performance.</p>

<pre>  use Types::Standard qw( Int );
  
  has lucky_number =&gt; (
    is   =&gt; 'ro',
    isa  =&gt; Int-&gt;where(q{ $_ != 13 }),
  );
</pre>
<p>Let's coerce a hashref of strings from an even-sized arrayref of strings:</p>

<pre>  use Types::Standard qw( HashRef ArrayRef Str );
  
  has stringhash =&gt; (
    is   =&gt; 'ro',
    isa  =&gt; HashRef-&gt;of(Str)-&gt;plus_coercions(
      ArrayRef-&gt;of(Str)-&gt;where(q{ @$_ % 2 == 0 }), q{
        my %h = @$_;
        \%h;
      },
    ),
    coerce =&gt; 1,  # never forget!
  );
</pre>
<p>If you understand that, you really are in the advanced class. Congratulations!</p> <h3>Unions</h3>
<p>Sometimes you want to accept one thing or another thing. This is pretty easy with Type::Tiny.</p>

<pre>  use Types::Standard qw( HashRef ArrayRef Str );
  
  has strings =&gt; (
    is    =&gt; 'ro',
    isa   =&gt; ArrayRef[Str] | HashRef[Str],
  );
</pre>
<p>Type::Tiny overloads the bitwise or operator so stuff like this should &quot;just work&quot;.</p>
<p>That said, now any code that calls &quot;$self-&gt;strings&quot; will probably need to check if the value is an arrayref or a hashref before doing anything with it. So it may be simpler overall if you just choose one of the options and coerce the other one into it.</p> <h3>Intersections</h3>
<p>Similar to a union is an intersection.</p>

<pre>  package MyAPI::Client {
    use Moo;
    use Types::Standard qw( HasMethods InstanceOf );
  
    has ua =&gt; (
      is    =&gt; 'ro',
      isa   =&gt; (InstanceOf[&quot;MyUA&quot;]) &amp; (HasMethods[&quot;store_cookie&quot;]),
    );
  }
</pre>
<p>Here we are checking that the UA is an instance of the MyUA class and also offers the &quot;store_cookie&quot; method. Perhaps &quot;store_cookie&quot; isn't provided by the MyUA class itself, but several subclasses of MyUA provide it.</p>
<p>Intersections are not useful as often as unions are. This is because they often make no sense. &quot;(ArrayRef) &amp; (HashRef)&quot; would be a reference which was simultaneously pointing to an array and a hash, which is impossible.</p>
<p>Note that when using intersections, it is good practice to put parentheses around each type. This is to disambiguate the meaning of &quot;&amp;&quot; for Perl, because Perl uses it as the bitwise and operator but also as the sigil for subs.</p> <h3>Complements</h3>
<p>For any type <b>Foo</b> there is a complementary type <b>~Foo</b> (pronounced &quot;not Foo&quot;).</p>

<pre>  package My::Class {
    use Moo;
    use Types::Standard qw( ArrayRef CodeRef );
    
    has things =&gt; ( is =&gt; 'ro', isa =&gt; ArrayRef[~CodeRef] );
  }
</pre>
<p>&quot;things&quot; is now an arrayref of anything except coderefs.</p>
<p>If you need a number that is <i>not</i> an integer:</p>

<pre>  Num &amp; ~Int
</pre>
<p>Types::Standard includes two types which are complements of each other: <b>Undef</b> and <b>Defined</b>.</p>
<p><b>NegativeInt</b> might seem to be the complement of <b>PositiveOrZeroInt</b> but when you think about it, it is not. There are values that fall into neither category, such as non-integers, non-numeric strings, references, undef, etc.</p> <h3>&quot;stringifies_to&quot; and &quot;numifies_to&quot;</h3>
<p>The <b>Object</b> type constraint provides &quot;stringifies_to&quot; and &quot;numifies_to&quot; methods which are probably best explained by examples.</p>
<p>&quot;Object-&gt;numifies_to(Int)&quot; means any object where &quot;0 + $object&quot; is an integer.</p>
<p>&quot;Object-&gt;stringifies_to(StrMatch[$re])&quot; means any object where &quot;$object&quot; matches the regular expression.</p>
<p>&quot;Object-&gt;stringifies_to($re)&quot; also works as a shortcut.</p>
<p>&quot;Object-&gt;numifies_to($coderef)&quot; and &quot;Object-&gt;stringifies_to($coderef)&quot; also work, where the coderef checks $_ and returns a boolean.</p>
<p>Other types which are also logically objects, such as parameterized <b>HasMethods</b>, <b>InstanceOf</b>, and <b>ConsumerOf</b> should also provide &quot;stringifies_to&quot; and &quot;numifies_to&quot; methods.</p>
<p>&quot;stringifies_to&quot; and &quot;numifies_to&quot; work on unions if <i>all</i> of the type constraints in the union offer the method.</p>
<p>&quot;stringifies_to&quot; and &quot;numifies_to&quot; work on intersections if <i>at least one of</i> of the type constraints in the intersection offers the method.</p> <h3>&quot;with_attribute_values&quot;</h3>
<p>Another one that is probably best explained using an example:</p>

<pre>  package Horse {
    use Types::Standard qw( Enum Object );
    
    has gender  =&gt; (
      is  =&gt; 'ro',
      isa =&gt; Enum['m', 'f'],
    );
    has father  =&gt; (
      is  =&gt; 'ro',
      isa =&gt; Object-&gt;with_attribute_values(gender =&gt; Enum['m']),
    );
    has mother  =&gt; (
      is  =&gt; 'ro',
      isa =&gt; Object-&gt;with_attribute_values(gender =&gt; Enum['f']),
    );
  }
</pre>
<p>In this example when you set a horse's father, it will call &quot;$father-&gt;gender&quot; and check that it matches <b>Enum['m']</b>.</p>
<p>This method is in the same family as &quot;stringifies_as&quot; and &quot;numifies_as&quot;, so like those, it only applies to <b>Object</b> and similar type constraints, can work on unions/intersections under the same circumstances, and will also accept coderefs and regexps.</p>

<pre>  has father  =&gt; (
    is  =&gt; 'ro',
    isa =&gt; Object-&gt;with_attribute_values(gender =&gt; sub { $_ eq 'm' }),
  );
  has mother  =&gt; (
    is  =&gt; 'ro',
    isa =&gt; Object-&gt;with_attribute_values(gender =&gt; qr/^f/i),
  );
</pre>
<p>All of &quot;stringifies_as&quot;, &quot;numifies_as&quot;, and &quot;with_attributes_as&quot; are really just wrappers around &quot;where&quot;. The following two are roughly equivalent:</p>

<pre>  my $type1 = Object-&gt;with_attribute_values(foo =&gt; Int, bar =&gt; Num);
  
  my $type2 = Object-&gt;where(sub {
    Int-&gt;check( $_-&gt;foo ) and Num-&gt;check( $_-&gt;bar )
  });
</pre>
<p>The first will result in better performing code though.</p> <h3>Tied Variables</h3>
<p>It is possible to tie variables to a type constraint.</p>

<pre>  use Types::Standard qw(Int);
  
  tie my $n, Int, 4;
  
  print &quot;$n\n&quot;;   # says &quot;4&quot;
  $n = 5;         # ok
  $n = &quot;foo&quot;;     # dies
</pre>
<p>You can also tie arrays:</p>

<pre>  tie my @numbers, Int;
  push @numbers, 1 .. 10;
</pre>
<p>And hashes:</p>

<pre>  tie my %numbers, Int;
  $numbers{lucky}   = 7;
  $numbers{unlucky} = 13;
</pre>
<p>Earlier in the manual, it was mentioned that there is a problem with code like this:</p>

<pre>  push $horse-&gt;children-&gt;@*, $non_horse;
</pre>
<p>This can be solved using tied variables.</p>

<pre>  tie $horse-&gt;children-&gt;@*, InstanceOf[&quot;Horse&quot;];
</pre>
<p>Here is a longer example using builders and triggers.</p>

<pre>  package Horse {
    use Moo;
    use Types::Standard qw( Str Num ArrayRef InstanceOf );
    use Type::Params qw( signature_for );
    use namespace::autoclean;
    
    my $ThisClass = InstanceOf[ __PACKAGE__ ];
    
    has name       =&gt; ( is =&gt; 'ro',    isa =&gt; Str );
    has gender     =&gt; ( is =&gt; 'ro',    isa =&gt; Str );
    has age        =&gt; ( is =&gt; 'rw',    isa =&gt; Num );
    has children   =&gt; (
      is        =&gt; 'rw', 
      isa       =&gt; ArrayRef[$ThisClass],
      builder   =&gt; &quot;_build_children&quot;,
      trigger   =&gt; sub { shift-&gt;_trigger_children(@_) },
    );
    
    # tie a default arrayref 
    sub _build_children ( $self ) {
      tie my @kids, $ThisClass;
      \@kids;
    }
    
    # this method will tie an arrayref provided by the caller
    sub _trigger_children ( $self, $new ) {
      tie $new-&gt;@*, $ThisClass;
    }
    
    signature_for add_child =&gt; (
      method     =&gt; $ThisClass,
      positional =&gt; [ $ThisClass ],
    );
    
    sub add_child ( $self, $kid ) {
      push $self-&gt;children-&gt;@*, $kid;
      return $self;
    }
  }
</pre>
<p>Now it's pretty much impossible for the caller to make a mess by adding a non-horse as a child.</p>
<p>(Note there's a Types::Self module on CPAN that will define a <b>Self</b> type meaning <b>InstanceOf[ __PACKAGE__ ]</b> for you!)</p> <h2>NEXT STEPS</h2>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::UsingWithMoo3 <p>There's more than one way to do it! Alternative ways of using Type::Tiny, including type registries, exported functions, and &quot;dwim_type&quot;.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
