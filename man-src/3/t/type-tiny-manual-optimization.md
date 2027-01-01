---
title: "Type::Tiny::Manual::Optimization(3)"
name: "type-tiny-manual-optimization"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-optimization/"
description: "Type::Tiny::Manual::Optimization – squeeze the most out of your CPU"
---

<p>Type::Tiny::Manual::Optimization – squeeze the most out of your CPU</p> <h2>MANUAL</h2>
<p>Type::Tiny is written with efficiency in mind, but there are techniques you can use to get the best performance out of it.</p> <h3>XS</h3>
<p>The simplest thing you can do to increase performance of many of the built-in type constraints is to install Type::Tiny::XS, a set of ultra-fast type constraint checks implemented in C.</p>
<p>Type::Tiny will attempt to load Type::Tiny::XS and use its type checks. If Type::Tiny::XS is not available, it will then try to use Mouse <i>if it is already loaded</i>, but Type::Tiny won't attempt to load Mouse for you.</p>
<p>Certain type constraints can also be accelerated if you have Ref::Util::XS installed.</p>
<p><i>Types that can be accelerated by Type::Tiny::XS</i></p>
<p>The following simple type constraints from Types::Standard will be accelerated by Type::Tiny::XS: <b>Any</b>, <b>ArrayRef</b>, <b>Bool</b>, <b>ClassName</b>, <b>CodeRef</b>, <b>Defined</b>, <b>FileHandle</b>, <b>GlobRef</b>, <b>HashRef</b>, <b>Int</b>, <b>Item</b>, <b>Object</b>, <b>Map</b>, <b>Ref</b>, <b>ScalarRef</b>, <b>Str</b>, <b>Tuple</b>, <b>Undef</b>, and <b>Value</b>. (Note that <b>Num</b> and <b>RegexpRef</b> are <i>not</i> on that list.)</p>
<p>The parameterized form of <b>Ref</b> cannot be accelerated.</p>
<p>The parameterized forms of <b>ArrayRef</b>, <b>HashRef</b>, and <b>Map</b> can be accelerated only if their parameters are.</p>
<p>The parameterized form of <b>Tuple</b> can be accelerated if its parameters are, it has no <b>Optional</b> components, and it does not use <b>Slurpy</b>.</p>
<p>Certain type constraints may benefit partially from Type::Tiny::XS. For example, <b>RoleName</b> inherits from <b>ClassName</b>, so part of the type check will be conducted by Type::Tiny::XS.</p>
<p>The parameterized <b>InstanceOf</b>, <b>HasMethods</b>, and <b>Enum</b> type constraints will be accelerated. So will Type::Tiny::Class, Type::Tiny::Duck, and Type::Tiny::Enum objects.</p>
<p>The <b>PositiveInt</b> and <b>PositiveOrZeroInt</b> type constraints from Types::Common::Numeric will be accelerated, as will the <b>NonEmptyStr</b> type constraint from Types::Common::String.</p>
<p>The <b>StringLike</b>, <b>CodeLike</b>, <b>HashLike</b>, and <b>ArrayLike</b> types from Types::TypeTiny will be accelerated, including the parameterized versions of <b>HashLike</b> and <b>ArrayLike</b>.</p>
<p>Type::Tiny::Union and Type::Tiny::Intersection will also be accelerated if their constituent type constraints are.</p>
<p><i>Types that can be accelerated by Mouse</i></p>
<p>The following simple type constraints from Types::Standard will be accelerated by Type::Tiny::XS: <b>Any</b>, <b>ArrayRef</b>, <b>Bool</b>, <b>ClassName</b>, <b>CodeRef</b>, <b>Defined</b>, <b>FileHandle</b>, <b>GlobRef</b>, <b>HashRef</b>, <b>Ref</b>, <b>ScalarRef</b>, <b>Str</b>, <b>Undef</b>, and <b>Value</b>. (Note that <b>Item</b>, <b>Num</b>, <b>Int</b>, <b>Object</b>, and <b>RegexpRef</b> are <i>not</i> on that list.)</p>
<p>The parameterized form of <b>Ref</b> cannot be accelerated.</p>
<p>The parameterized forms of <b>ArrayRef</b> and <b>HashRef</b> can be accelerated only if their parameters are.</p>
<p>Certain type constraints may benefit partially from Mouse. For example, <b>RoleName</b> inherits from <b>ClassName</b>, so part of the type check will be conducted by Mouse.</p>
<p>The parameterized <b>InstanceOf</b> and <b>HasMethods</b> type constraints will be accelerated. So will Type::Tiny::Class and Type::Tiny::Duck objects.</p> <h3>Inlining Type Constraints</h3>
<p>In the case of a type constraint like this:</p>

<pre>  my $type = Int-&gt;where( sub { $_ &gt;= 0 } );
</pre>
<p>Type::Tiny will need to call one sub to verify a value meets the <b>Int</b> type constraint, and your coderef to check that the value is above zero.</p>
<p>Sub calls in Perl are relatively expensive in terms of memory and CPU usage, so it would be good if it could be done all in one sub call.</p>
<p>The <b>Int</b> type constraint knows how to create a string of Perl code that checks an integer. It's something like the following. (It's actually more complicated, but this is close enough as an example.)</p>

<pre>  $_ =~ /^-?[0-9]+$/
</pre>
<p>If you provide your check as a string instead of a coderef, like this:</p>

<pre>  my $type = Int-&gt;where( q{ $_ &gt;= 0 } );
</pre>
<p>Then Type::Tiny will be able to combine them into one string:</p>

<pre>  ( $_ =~ /^-?[0-9]+$/ ) &amp;&amp; ( $_ &gt;= 0 )
</pre>
<p>So Type::Tiny will be able to check values in one sub call. Providing constraints as strings is a really simple and easy way of optimizing type checks.</p>
<p>But it can be made even more efficient. Type::Tiny needs to localize $_ and copy the value into it for the above check. If you're checking <b>ArrayRef[$type]</b> this will be done for each element of the array. Things could be made more efficient if Type::Tiny were able to directly check:</p>

<pre>  ( $arrayref-&gt;[$i] =~ /^-?[0-9]+$/ ) &amp;&amp; ( $arrayref-&gt;[$i] &gt;= 0 )
</pre>
<p>This can be done by providing an inlining sub. The sub is given a variable name and can use that in the string of code it generates.</p>

<pre>  my $type = Type::Tiny-&gt;new(
    parent  =&gt; Int,
    inlined =&gt; sub ( $self, $varname ) {
      return sprintf(
        '(%s) &amp;&amp; ( %s &gt;= 0 )',
        $self-&gt;parent-&gt;inline_check( $varname ),
        $varname,
      );
    }
  );
</pre>
<p>Because it's pretty common to want to call your parent's inline check and &quot;&amp;&amp;&quot; your own string with it, Type::Tiny provides a shortcut for this. Just return a list of strings to smush together with &quot;&amp;&amp;&quot;, and if the first one is &quot;undef&quot;, Type::Tiny will fill in the blank with the parent type check.</p>

<pre>  my $type = Type::Tiny-&gt;new(
    parent  =&gt; Int,
    inlined =&gt; sub ( $self, $varname ) {
      return ( undef, sprintf( '%s &gt;= 0', $varname ) );
    },
  );
</pre>
<p>There is one further optimization which can be applied to this particular case. You'll note that we're checking the string matches &quot;/^-?[0-9+]$/&quot; and then checking it's greater than or equal to zero. But a non-negative integer won't ever start with a minus sign, so we could inline the check to something like:</p>

<pre>  $_ =~ /^[0-9]+$/
</pre>
<p>While an inlined check <i>can</i> call its parent type check, it is not required to.</p>

<pre>  my $type = Type::Tiny-&gt;new(
    parent  =&gt; Int,
    inlined =&gt; sub ( $self, $varname ) {
      return sprintf( '%s =~ /^[0-9]+$/', $varname );
    }
  );
</pre>
<p>If you opt not to call the parent type check, then you need to ensure your own check is at least as rigorous.</p> <h3>Inlining Coercions</h3>
<p>Moo is the only object-oriented programming toolkit that fully supports coercions being inlined, but even for Moose and Mouse, providing coercions as strings can help Type::Tiny optimize its coercion features.</p>
<p>For Moo, if you want your coercion to be inlinable, all the types you're coercing from and to need to be inlinable, plus the coercion needs to be given as a string of Perl code.</p> <h3>Common Sense</h3>
<p>The <b>HashRef[ArrayRef]</b> type constraint can probably be checked faster than <b>HashRef[ArrayRef[Num]]</b>. If you find yourself using very complex and slow type constraints, you should consider switching to simpler and faster ones. (Though this means you have to place a little more trust in your caller to not supply you with bad data.)</p>
<p>(A counter-intuitive exception to this: even though <b>Int</b> is more restrictive than <b>Num</b>, in most circumstances <b>Int</b> checks will run faster.)</p> <h3>Devel::StrictMode</h3>
<p>One possibility is to use strict type checks when you're running your release tests, and faster, more permissive type checks at other times. Devel::StrictMode can make this easier.</p>
<p>This provides a &quot;STRICT&quot; constant that indicates whether your code is operating in &quot;strict mode&quot; based on certain environment variables.</p>
<p><i>Attributes</i></p>

<pre>  use Types::Standard qw( ArrayRef Num );
  use Devel::StrictMode qw( STRICT );
  
  has numbers =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; STRICT ? ArrayRef[Num] : ArrayRef,
    default =&gt; sub { [] },
  );
</pre>
<p>It is inadvisible to do this on attributes that have coercions because it can lead to inconsistent and unpredictable behaviour.</p>
<p><i>Type::Params</i></p>
<p>Very efficient way which avoids compiling the signature at all if &quot;STRICT&quot; is false:</p>

<pre>  use Types::Standard qw( Num Object );
  use Type::Params qw( signature );
  use Devel::StrictMode qw( STRICT );
  
  sub add_number {
    state $check;
    STRICT and $check //= signature(
      method     =&gt; 1,
      positional =&gt; [ Num ],
    );
   
    my ( $self, $num ) = STRICT ? &amp;$check : @_;
   
    push @{ $self-&gt;numbers }, $num;
    return $self;
  }
</pre>
<p>Again, you need to be careful to ensure consistent behaviour if you're using coercions, defaults, slurpies, etc.</p>
<p>Less efficient way, but more declarative and smart enough to just disable checks which are safe(ish) to disable, while coercions, defaults, and slurpies will continue to work:</p>

<pre> use Types::Standard qw( Num Object );
 use Type::Params qw( signature_for );
 use Devel::StrictMode qw( STRICT );
 
  signature_for add_number =&gt; (
    strictness =&gt; STRICT,
    method     =&gt; 1,
    positional =&gt; [ Num ],
  );
  
  sub add_number ( $self, $num ) {
    push @{ $self-&gt;numbers }, $num;
    return $self;
  }
</pre>
<p><i>Ad-Hoc Type Checks</i></p>

<pre>  ...;
  my $x = get_some_number();
  assert_Int $x if STRICT;
  return $x + 1;
  ...;
</pre> <h3>The Slash Operator</h3>
<p>Type::Tiny has some of the same logic as Devel::StrictMode built in. In particular, it overloads the slash (division) operator so that <b>TypeA/TypeB</b> evaluates to <b>TypeB</b> normally, but to <b>TypeA</b> in strict mode.</p>
<p>An example using this feature:</p>

<pre>  use Types::Standard -types;
  
  has numbers =&gt; (
    is      =&gt; 'ro',
    isa     =&gt; ArrayRef[ Num / Any ],
    default =&gt; sub { [] },
  );
</pre>
<p>In strict mode, this attribute would check that its value is an arrayref of numbers (which may be slow if it contains a lot of numbers). Normally though, it will just check that the value is an arrayref.</p> <h2>NEXT STEPS</h2>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::Coercions <p>Advanced information on coercions.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
