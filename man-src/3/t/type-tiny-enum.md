---
title: "Type::Tiny::Enum(3)"
name: "type-tiny-enum"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-enum/"
description: "Type::Tiny::Enum – string enum type constraints"
---

<p>Type::Tiny::Enum – string enum type constraints</p> <h2>SYNOPSIS</h2>
<p>Using via Types::Standard:</p><pre><code>  package Horse {
    use Moo;
    use Types::Standard qw( Str Enum );
    
    has name    =&gt; ( is =&gt; 'ro', isa =&gt; Str );
    has status  =&gt; ( is =&gt; 'ro', isa =&gt; Enum[ 'alive', 'dead' ] );
    
    sub neigh {
      my ( $self ) = @_;
      return if $self-&gt;status eq 'dead';
      ...;
    }
  }</code></pre><p>Using Type::Tiny::Enum's export feature:</p><pre><code>  package Horse {
    use Moo;
    use Types::Standard qw( Str );
    use Type::Tiny::Enum Status =&gt; [ 'alive', 'dead' ];
    
    has name    =&gt; ( is =&gt; 'ro', isa =&gt; Str );
    has status  =&gt; ( is =&gt; 'ro', isa =&gt; Status, default =&gt; STATUS_ALIVE );
    
    sub neigh {
      my ( $self ) = @_;
      return if $self-&gt;status eq STATUS_DEAD;
      ...;
    }
  }</code></pre><p>Using Type::Tiny::Enum's object-oriented interface:</p><pre><code>  package Horse {
    use Moo;
    use Types::Standard qw( Str );
    use Type::Tiny::Enum;
    
    my $Status = Type::Tiny::Enum-&gt;new(
      name   =&gt; 'Status',
      values =&gt; [ 'alive', 'dead' ],
    );
    
    has name    =&gt; ( is =&gt; 'ro', isa =&gt; Str );
    has status  =&gt; ( is =&gt; 'ro', isa =&gt; $Status, default =&gt; $Status-&gt;[0] );
    
    sub neigh {
      my ( $self ) = @_;
      return if $self-&gt;status eq $Status-&gt;[0];
      ...;
    }
  }</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>Enum type constraints.</p>
<p>This package inherits from Type::Tiny; see that for most documentation. Major differences are listed below:</p> <h3>Constructors</h3>
<p>The &quot;new&quot; constructor from Type::Tiny still works, of course. But there is also:</p>
<dl> 
<dt>&quot;new_union( type_constraints =&gt; \@enums, %opts )&quot;</dt> 
<dd>Creates a new enum type constraint which is the union of existing enum type constraints.</dd> 
<dt>&quot;new_intersection( type_constraints =&gt; \@enums, %opts )&quot;</dt> 
<dd>Creates a new enum type constraint which is the intersection of existing enum type constraints.</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;values&quot;</dt> 
<dd>Arrayref of allowable value strings. Non-string values (e.g. objects with overloading) will be stringified in the constructor.</dd> 
<dt>&quot;constraint&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass a constraint coderef to the constructor. Instead rely on the default.</dd> 
<dt>&quot;inlined&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass an inlining coderef to the constructor. Instead rely on the default.</dd> 
<dt>&quot;parent&quot;</dt> 
<dd>Parent is always <b>Types::Standard::Str</b>, and cannot be passed to the constructor.</dd> 
<dt>&quot;sorter&quot;</dt> 
<dd>Sorters passed to the constructor. Instead, enum types can sort values based on the order the enum was originally defined in.</dd> 
<dt>&quot;unique_values&quot;</dt> 
<dd>The list of &quot;values&quot; but sorted and with duplicates removed. This cannot be passed to the constructor.</dd> 
<dt>&quot;coercion&quot;</dt> 
<dd>If &quot;coercion =&gt; 1&quot; is passed to the constructor, the type will have a coercion using the &quot;closest_match&quot; method.</dd> 
<dt>&quot;use_eq&quot;</dt> 
<dd>When generating Perl type checking code, Type::Tiny::Enum will traditionally test incoming strings for being valid using a single regular expression, unless Type::Tiny::XS is available and a faster XS check is possible. <p>From version 2.008006 onwards, if Type::Tiny::XS is unavailable, and the enum is &quot;small&quot; (five possible values or less), Type::Tiny::Enum will instead generate code like:</p>  <pre>  ( $_ eq &quot;foo&quot; or $_ eq &quot;bar&quot; or $_ eq &quot;baz&quot; )
    </pre> <p>... which benchmarks around 5% to 20% faster than &quot;/(?:ba[rz]|foo)/&quot;.</p> <p>However, it is possible to manually indicate whether you prefer it to generate code using &quot;eq&quot; or regexps by setting &quot;use_eq&quot; to a boolean value in the constructor. (If &quot;use_eq&quot; is not passed to the constructor at all, Type::Tiny::Enum will try to guess the most efficient technique.)</p> <p>If you know that certain values in your enumeration are more common than others, you can &quot;front load&quot; your enumeration with the most common values so that &quot;eq&quot; checks those <i>first</i>. This may allow you to speed up certain checks.</p>  <pre>  has car_colour =&gt; (
    is  =&gt; 'rw',
    isa =&gt; Type::Tiny::Enum-&gt;new( use_eq =&gt; 1, values =&gt; [qw/
      blue
      red
      grey
      white
      black
      green
      yellow
      orange
      purple
      pink
    /] );
  );
    </pre> </dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;as_regexp&quot;</dt> 
<dd>Returns the enum as a regexp which strings can be checked against. If you're checking <i>a lot</i> of strings, then using this regexp might be faster than checking each string against  <pre>  my $enum  = Type::Tiny::Enum-&gt;new(...);
  my $check = $enum-&gt;compiled_check;
  my $re    = $enum-&gt;as_regexp;
  
  # fast
  my @valid_tokens = grep $enum-&gt;check($_), @all_tokens;
  
  # faster
  my @valid_tokens = grep $check-&gt;($_), @all_tokens;
  
  # fastest
  my @valid_tokens = grep /$re/, @all_tokens;
    </pre> <p>You can get a case-insensitive regexp using &quot;$enum-&gt;as_regexp('i')&quot;.</p> </dd> 
<dt>&quot;closest_match&quot;</dt> 
<dd>Returns the closest match in the enum for a string.  <pre>  my $enum = Type::Tiny::Enum-&gt;new(
    values =&gt; [ qw( foo bar baz quux ) ],
  );
  
  say $enum-&gt;closest_match(&quot;FO&quot;);   # ==&gt; foo
    </pre> <p>It will try to find an exact match first, fall back to a case-insensitive match, if it still can't find one, will try to find a head substring match, and finally, if given an integer, will use that as an index.</p>  <pre>  my $enum = Type::Tiny::Enum-&gt;new(
    values =&gt; [ qw( foo bar baz quux ) ],
  );
  
  say $enum-&gt;closest_match(  0 );  # ==&gt; foo
  say $enum-&gt;closest_match(  1 );  # ==&gt; bar
  say $enum-&gt;closest_match(  2 );  # ==&gt; baz
  say $enum-&gt;closest_match( -1 );  # ==&gt; quux
    </pre> </dd> 
<dt>&quot;is_word_safe&quot;</dt> 
<dd>Returns true if none of the values in the enumeration contain a non-word character. Word characters include letters, numbers, and underscores, but not most punctuation or whitespace.</dd>
</dl> <h3>Exports</h3>
<p>Type::Tiny::Enum can be used as an exporter.</p>

<pre>  use Type::Tiny::Enum Status =&gt; [ 'dead', 'alive' ];
</pre>
<p>This will export the following functions into your namespace:</p>
<dl> 
<dt>&quot;Status&quot;</dt> 
 
<dt>is_Status( $value )</dt> 
 
<dt>assert_Status( $value )</dt> 
 
<dt>to_Status( $value )</dt> 
 
<dt>&quot;STATUS_DEAD&quot;</dt> 
 
<dt>&quot;STATUS_ALIVE&quot;</dt> 

</dl>
<p>Multiple enumerations can be exported at once:</p>

<pre>  use Type::Tiny::Enum (
    Status    =&gt; [ 'dead', 'alive' ],
    TaxStatus =&gt; [ 'paid', 'pending' ],
  );
</pre> <h3>Overloading</h3>
<dl> 
<dt>•</dt> 
<dd>Arrayrefification calls &quot;values&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny::Manual.</p>
<p>Type::Tiny.</p>
<p>Moose::Meta::TypeConstraint::Enum.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
