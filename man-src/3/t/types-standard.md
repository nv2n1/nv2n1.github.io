---
title: "Types::Standard(3)"
name: "types-standard"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-standard/"
description: "Types::Standard – bundled set of built-in types for Type::Tiny"
---

<p>Types::Standard – bundled set of built-in types for Type::Tiny</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.36;
  
  package Horse {
    use Moo;
    use Types::Standard qw( Str Int Enum ArrayRef Object );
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
      isa      =&gt; ArrayRef[Object],
      default  =&gt; sub { return [] },
    );
    
    # method signature
    signature_for add_child =&gt; (
      method     =&gt; Object,
      positional =&gt; [ Object ],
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
  
  # is_Object($thing) returns a boolean
  my $is_it_an_object = is_Object $boldruler;
  
  # assert_Object($thing) returns $thing or dies
  say assert_Object($boldruler)-&gt;name;  # says "Bold Ruler"</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>This documents the details of the Types::Standard type library. Type::Tiny::Manual is a better starting place if you're new.</p>
<p>Type::Tiny bundles a few types which seem to be useful.</p> <h3>Moose-like</h3>
<p>The following types are similar to those described in Moose::Util::TypeConstraints.</p>
<ul> <li><b>Any</b> <p>Absolutely any value passes this type constraint (even undef).</p> </li> <li><b>Item</b> <p>Essentially the same as <b>Any</b>. All other type constraints in this library inherit directly or indirectly from <b>Item</b>.</p> </li> <li><b>Bool</b> <p>Values that are reasonable booleans. Accepts 1, 0, the empty string and undef.</p> <p>Other customers also bought: <b>BoolLike</b> from Types::TypeTiny.</p> </li> <li><b>Maybe[`a]</b> <p>Given another type constraint, also accepts undef. For example, <b>Maybe[Int]</b> accepts all integers plus undef.</p> </li> <li><b>Undef</b> <p>Only undef passes this type constraint.</p> </li> <li><b>Defined</b> <p>Only undef fails this type constraint.</p> </li> <li><b>Value</b> <p>Any defined, non-reference value.</p> </li> <li><b>Str</b> <p>Any string.</p> <p>(The only difference between <b>Value</b> and <b>Str</b> is that the former accepts typeglobs and vstrings.)</p> <p>Other customers also bought: <b>StringLike</b> from Types::TypeTiny.</p> <p>Notice: future versions of Types::Standard might introduce coercions to <b>Str</b> from <b>HasMethods['__TO_STRING__']</b> and from <b>StringLike</b>.</p> </li> <li><b>Num</b> <p>See <b>LaxNum</b> and <b>StrictNum</b> below.</p> </li> <li><b>Int</b> <p>An integer; that is a string of digits 0 to 9, optionally prefixed with a hyphen-minus character.</p> <p>Expect inconsistent results for dualvars, and numbers too high (or negative numbers too low) for Perl to safely represent as an integer.</p> </li> <li><b>ClassName</b> <p>The name of a loaded package. The package must have @ISA or $VERSION defined, or must define at least one sub to be considered a loaded package.</p> </li> <li><b>RoleName</b> <p>Like <b>ClassName</b>, but the package must <i>not</i> define a method called &quot;new&quot;. This is subtly different from Moose's type constraint of the same name; let me know if this causes you any problems. (I can't promise I'll change anything though.)</p> </li> <li><b>Ref[`a]</b> <p>Any defined reference value, including blessed objects.</p> <p>Unlike Moose, <b>Ref</b> is a parameterized type, allowing Scalar::Util::reftype checks, a la</p>  <pre>   Ref[&quot;HASH&quot;]  # hashrefs, including blessed hashrefs
    </pre> </li> <li><b>ScalarRef[`a]</b> <p>A value where &quot;ref($value) eq &quot;SCALAR&quot; or ref($value) eq &quot;REF&quot;&quot;.</p> <p>If parameterized, the referred value must pass the additional constraint. For example, <b>ScalarRef[Int]</b> must be a reference to a scalar which holds an integer value.</p> </li> <li><b>ArrayRef[`a]</b> <p>A value where &quot;ref($value) eq &quot;ARRAY&quot;&quot;.</p> <p>If parameterized, the elements of the array must pass the additional constraint. For example, <b>ArrayRef[Num]</b> must be a reference to an array of numbers.</p> <p>As an extension to Moose's <b>ArrayRef</b> type, a minimum and maximum array length can be given:</p>  <pre>   ArrayRef[CodeRef, 1]        # ArrayRef of at least one CodeRef
   ArrayRef[FileHandle, 0, 2]  # ArrayRef of up to two FileHandles
   ArrayRef[Any, 0, 100]       # ArrayRef of up to 100 elements
    </pre> <p>Other customers also bought: <b>ArrayLike</b> from Types::TypeTiny.</p> <p>Notice: future versions of Types::Standard might introduce coercions to <b>ArrayRef</b> from <b>HasMethods['__TO_ARRAYREF__']</b> and from <b>ArrayLike</b>.</p> </li> <li><b>HashRef[`a]</b> <p>A value where &quot;ref($value) eq &quot;HASH&quot;&quot;.</p> <p>If parameterized, the values of the hash must pass the additional constraint. For example, <b>HashRef[Num]</b> must be a reference to an hash where the values are numbers. The hash keys are not constrained, but Perl limits them to strings; see <b>Map</b> below if you need to further constrain the hash values.</p> <p>Other customers also bought: <b>HashLike</b> from Types::TypeTiny.</p> <p>Notice: future versions of Types::Standard might introduce coercions to <b>HashRef</b> from <b>HasMethods['__TO_HASHREF__']</b> and from <b>HashLike</b>.</p> </li> <li><b>CodeRef</b> <p>A value where &quot;ref($value) eq &quot;CODE&quot;&quot;.</p> <p>Other customers also bought: <b>CodeLike</b> from Types::TypeTiny.</p> <p>Notice: future versions of Types::Standard might introduce coercions to <b>CodeRef</b> from <b>HasMethods['__TO_CODEREF__']</b> and from <b>CodeLike</b>.</p> </li> <li><b>RegexpRef</b> <p>A reference where re::is_regexp($value) is true, or a blessed reference where &quot;$value-&gt;isa(&quot;Regexp&quot;)&quot; is true.</p> </li> <li><b>GlobRef</b> <p>A value where &quot;ref($value) eq &quot;GLOB&quot;&quot;.</p> </li> <li><b>FileHandle</b> <p>A file handle.</p> </li> <li><b>Object</b> <p>A blessed object.</p> <p>(This also accepts regexp refs.)</p> </li>
</ul> <h3>Structured</h3>
<p>Okay, so I stole some ideas from MooseX::Types::Structured.</p>
<ul> <li><b>Map[`k, `v]</b> <p>Similar to <b>HashRef</b> but parameterized with type constraints for both the key and value. The constraint for keys would typically be a subtype of <b>Str</b>.</p> </li> <li><b>Tuple[...]</b> <p>Subtype of <b>ArrayRef</b>, accepting a list of type constraints for each slot in the array.</p> <p><b>Tuple[Int, HashRef]</b> would match &quot;[1, {}]&quot; but not &quot;[{}, 1]&quot;.</p> </li> <li><b>Dict[...]</b> <p>Subtype of <b>HashRef</b>, accepting a list of type constraints for each slot in the hash.</p> <p>For example <b>Dict[name =&gt; Str, id =&gt; Int]</b> allows &quot;{ name =&gt; &quot;Bob&quot;, id =&gt; 42 }&quot;.</p> </li> <li><b>Optional[`a]</b> <p>Used in conjunction with <b>Dict</b> and <b>Tuple</b> to specify slots that are optional and may be omitted (but not necessarily set to an explicit undef).</p> <p><b>Dict[name =&gt; Str, id =&gt; Optional[Int]]</b> allows &quot;{ name =&gt; &quot;Bob&quot; }&quot; but not &quot;{ name =&gt; &quot;Bob&quot;, id =&gt; &quot;BOB&quot; }&quot;.</p> <p>Note that any use of <b>Optional[`a]</b> outside the context of parameterized <b>Dict</b> and <b>Tuple</b> type constraints makes little sense, and its behaviour is undefined. (An exception: it is used by Type::Params for a similar purpose to how it's used in <b>Tuple</b>.)</p> </li>
</ul>
<p>This module also exports a <b>Slurpy</b> parameterized type, which can be used as follows.</p>
<p>It can cause additional trailing values in a <b>Tuple</b> to be slurped into a structure and validated. For example, slurping into an arrayref:</p>

<pre>   my $type = Tuple[ Str, Slurpy[ ArrayRef[Int] ] ];
   
   $type-&gt;( [&quot;Hello&quot;] );                # ok
   $type-&gt;( [&quot;Hello&quot;, 1, 2, 3] );       # ok
   $type-&gt;( [&quot;Hello&quot;, [1, 2, 3]] );     # not ok
</pre>
<p>Or into a hashref:</p>

<pre>   my $type2 = Tuple[ Str, Slurpy[ Map[Int, RegexpRef] ] ];
   
   $type2-&gt;( [&quot;Hello&quot;] );                               # ok
   $type2-&gt;( [&quot;Hello&quot;, 1, qr/one/i, 2, qr/two/] );      # ok
</pre>
<p>It can cause additional values in a <b>Dict</b> to be slurped into a hashref and validated:</p>

<pre>   my $type3 = Dict[ values =&gt; ArrayRef, Slurpy[ HashRef[Str] ] ];
   
   $type3-&gt;( { values =&gt; [] } );                        # ok
   $type3-&gt;( { values =&gt; [], name =&gt; &quot;Foo&quot; } );         # ok
   $type3-&gt;( { values =&gt; [], name =&gt; [] } );            # not ok
</pre>
<p>In either <b>Tuple</b> or <b>Dict</b>, <b>Slurpy[Any]</b> can be used to indicate that additional values are acceptable, but should not be constrained in any way.</p>
<p><b>Slurpy[Any]</b> is an optimized code path. Although the following are essentially equivalent checks, the former should run a lot faster:</p>

<pre>   Tuple[ Int, Slurpy[Any] ]
   Tuple[ Int, Slurpy[ArrayRef] ]
</pre>
<p>A function slurpy($type) is also exported which was historically how slurpy types were created.</p>
<p>Outside of <b>Dict</b> and <b>Tuple</b>, <b>Slurpy[Foo]</b> should just act the same as <b>Foo</b>. But don't do that.</p> <h3>Objects</h3>
<p>Okay, so I stole some ideas from MooX::Types::MooseLike::Base.</p>
<ul> <li><b>InstanceOf[`a]</b> <p>Shortcut for a union of Type::Tiny::Class constraints.</p> <p><b>InstanceOf[&quot;Foo&quot;, &quot;Bar&quot;]</b> allows objects blessed into the &quot;Foo&quot; or &quot;Bar&quot; classes, or subclasses of those.</p> <p>Given no parameters, just equivalent to <b>Object</b>.</p> </li> <li><b>ConsumerOf[`a]</b> <p>Shortcut for an intersection of Type::Tiny::Role constraints.</p> <p><b>ConsumerOf[&quot;Foo&quot;, &quot;Bar&quot;]</b> allows objects where &quot;$o-&gt;DOES(&quot;Foo&quot;)&quot; and &quot;$o-&gt;DOES(&quot;Bar&quot;)&quot; both return true.</p> <p>Given no parameters, just equivalent to <b>Object</b>.</p> </li> <li><b>HasMethods[`a]</b> <p>Shortcut for a Type::Tiny::Duck constraint.</p> <p><b>HasMethods[&quot;foo&quot;, &quot;bar&quot;]</b> allows objects where &quot;$o-&gt;can(&quot;foo&quot;)&quot; and &quot;$o-&gt;can(&quot;bar&quot;)&quot; both return true.</p> <p>Given no parameters, just equivalent to <b>Object</b>.</p> </li>
</ul> <h3>More</h3>
<p>There are a few other types exported by this module:</p>
<ul> <li><b>Overload[`a]</b> <p>With no parameters, checks that the value is an overloaded object. Can be given one or more string parameters, which are specific operations to check are overloaded. For example, the following checks for objects which overload addition and subtraction.</p>  <pre>   Overload[&quot;+&quot;, &quot;-&quot;]
    </pre> </li> <li><b>Tied[`a]</b> <p>A reference to a tied scalar, array or hash.</p> <p>Can be parameterized with a type constraint which will be applied to the object returned by the tied() function. As a convenience, can also be parameterized with a string, which will be inflated to a Type::Tiny::Class.</p>  <pre>   use Types::Standard qw(Tied);
   use Type::Utils qw(class_type);
   
   my $My_Package = class_type { class =&gt; &quot;My::Package&quot; };
   
   tie my %h, &quot;My::Package&quot;;
   \%h ~~ Tied;                   # true
   \%h ~~ Tied[ $My_Package ];    # true
   \%h ~~ Tied[&quot;My::Package&quot;];    # true
   
   tie my $s, &quot;Other::Package&quot;;
   \$s ~~ Tied;                   # true
   $s  ~~ Tied;                   # false !!
    </pre> <p>If you need to check that something is specifically a reference to a tied hash, use an intersection:</p>  <pre>   use Types::Standard qw( Tied HashRef );
   
   my $TiedHash = (Tied) &amp; (HashRef);
   
   tie my %h, &quot;My::Package&quot;;
   tie my $s, &quot;Other::Package&quot;;
   
   \%h ~~ $TiedHash;     # true
   \$s ~~ $TiedHash;     # false
    </pre> </li> <li><b>StrMatch[`a]</b> <p>A string that matches a regular expression:</p>  <pre>   declare &quot;Distance&quot;,
      as StrMatch[ qr{^([0-9]+)\s*(mm|cm|m|km)$} ];
    </pre> <p>You can optionally provide a type constraint for the array of subexpressions:</p>  <pre>   declare &quot;Distance&quot;,
      as StrMatch[
         qr{^([0-9]+)\s*(.+)$},
         Tuple[
            Int,
            enum(DistanceUnit =&gt; [qw/ mm cm m km /]),
         ],
      ];
    </pre> <p>Here's an example using Regexp::Common:</p>  <pre>   package Local::Host {
      use Moose;
      use Regexp::Common;
      has ip_address =&gt; (
         is         =&gt; 'ro',
         required   =&gt; 1,
         isa        =&gt; StrMatch[qr/^$RE{net}{IPv4}$/],
         default    =&gt; '127.0.0.1',
      );
   }
    </pre> <p>On certain versions of Perl, type constraints of the forms <b>StrMatch[qr/../</b> and <b>StrMatch[qr/\A..\z/</b> with any number of intervening dots can be optimized to simple length checks.</p> </li> <li><b>Enum[`a]</b> <p>As per MooX::Types::MooseLike::Base:</p>  <pre>   has size =&gt; (
      is     =&gt; &quot;ro&quot;,
      isa    =&gt; Enum[qw( S M L XL XXL )],
   );
    </pre> <p>You can enable coercion by passing &quot;\1&quot; before the list of values.</p>  <pre>   has size =&gt; (
      is     =&gt; &quot;ro&quot;,
      isa    =&gt; Enum[ \1, qw( S M L XL XXL ) ],
      coerce =&gt; 1,
   );
    </pre> <p>This will use the &quot;closest_match&quot; method in Type::Tiny::Enum to coerce closely matching strings.</p> </li> <li><b>OptList</b> <p>An arrayref of arrayrefs in the style of Data::OptList output.</p> </li> <li><b>LaxNum</b>, <b>StrictNum</b> <p>In Moose 2.09, the <b>Num</b> type constraint implementation was changed from being a wrapper around Scalar::Util's &quot;looks_like_number&quot; function to a stricter regexp (which disallows things like &quot;-Inf&quot; and &quot;Nan&quot;).</p> <p>Types::Standard provides <i>both</i> implementations. <b>LaxNum</b> is measurably faster.</p> <p>The <b>Num</b> type constraint is currently an alias for <b>LaxNum</b> unless you set the &quot;PERL_TYPES_STANDARD_STRICTNUM&quot; environment variable to true before loading Types::Standard, in which case it becomes an alias for <b>StrictNum</b>. The constant &quot;Types::Standard::STRICTNUM&quot; can be used to check if <b>Num</b> is being strict.</p> <p>Most people should probably use <b>Num</b> or <b>StrictNum</b>. Don't explicitly use <b>LaxNum</b> unless you specifically need an attribute which will accept things like &quot;Inf&quot;.</p> </li> <li><b>CycleTuple[`a]</b> <p>Similar to <b>Tuple</b>, but cyclical.</p>  <pre>   CycleTuple[Int, HashRef]
    </pre> <p>will allow &quot;[1,{}]&quot; and &quot;[1,{},2,{}]&quot; but disallow &quot;[1,{},2]&quot; and &quot;[1,{},2,&quot;not a hashref&quot;]&quot;.</p> <p>I think you understand <b>CycleTuple</b> already.</p> <p>Currently <b>Optional</b> and <b>Slurpy</b> parameters are forbidden. There are fairly limited use cases for them, and it's not exactly clear what they should mean.</p> <p>The following is an efficient way of checking for an even-sized arrayref:</p>  <pre>   CycleTuple[Any, Any]
    </pre> <p>The following is an arrayref which would be suitable for coercing to a hashref:</p>  <pre>   CycleTuple[Str, Any]
    </pre> <p>All the examples so far have used two parameters, but the following is also a possible <b>CycleTuple</b>:</p>  <pre>   CycleTuple[Str, Int, HashRef]
    </pre> <p>This will be an arrayref where the 0th, 3rd, 6th, etc values are strings, the 1st, 4th, 7th, etc values are integers, and the 2nd, 5th, 8th, etc values are hashrefs.</p> </li>
</ul> <h3>Coercions</h3>
<p>Most of the types in this type library have no coercions. The exception is <b>Bool</b> as of Types::Standard 1.003_003, which coerces from <b>Any</b> via &quot;!!$_&quot;.</p>
<p>Some standalone coercions may be exported. These can be combined with type constraints using the &quot;plus_coercions&quot; method.</p>
<ul> <li><b>MkOpt</b> <p>A coercion from <b>ArrayRef</b>, <b>HashRef</b> or <b>Undef</b> to <b>OptList</b>. Example usage in a Moose attribute:</p>  <pre>   use Types::Standard qw( OptList MkOpt );
   
   has options =&gt; (
      is     =&gt; &quot;ro&quot;,
      isa    =&gt; OptList-&gt;plus_coercions( MkOpt ),
      coerce =&gt; 1,
   );
    </pre> </li> <li><b>Split[`a]</b> <p>Split a string on a regexp.</p>  <pre>   use Types::Standard qw( ArrayRef Str Split );
   
   has name =&gt; (
      is     =&gt; &quot;ro&quot;,
      isa    =&gt; ArrayRef-&gt;of(Str)-&gt;plus_coercions(Split[qr/\s/]),
      coerce =&gt; 1,
   );
    </pre> </li> <li><b>Join[`a]</b> <p>Join an array of strings with a delimiter.</p>  <pre>   use Types::Standard qw( Str Join );
   
   my $FileLines = Str-&gt;plus_coercions(Join[&quot;\n&quot;]);
   
   has file_contents =&gt; (
      is     =&gt; &quot;ro&quot;,
      isa    =&gt; $FileLines,
      coerce =&gt; 1,
   );
    </pre> </li>
</ul> <h3>Constants</h3>
<dl> 
<dt>&quot;Types::Standard::STRICTNUM&quot;</dt> 
<dd>Indicates whether <b>Num</b> is an alias for <b>StrictNum</b>. (It is usually an alias for <b>LaxNum</b>.)</dd>
</dl> <h3>Environment</h3>
<dl> 
<dt>&quot;PERL_TYPES_STANDARD_STRICTNUM&quot;</dt> 
<dd>Switches to more strict regexp-based number checking instead of using &quot;looks_like_number&quot;.</dd> 
<dt>&quot;PERL_TYPE_TINY_XS&quot;</dt> 
<dd>If set to false, can be used to suppress the loading of XS implementations of some type constraints.</dd> 
<dt>&quot;PERL_ONLY&quot;</dt> 
<dd>If &quot;PERL_TYPE_TINY_XS&quot; does not exist, can be set to true to suppress XS usage similarly. (Several other CPAN distributions also pay attention to this environment variable.)</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>The Type::Tiny homepage &lt;https://typetiny.toby.ink/&gt;.</p>
<p>Type::Tiny::Manual.</p>
<p>Type::Tiny, Type::Library, Type::Utils, Type::Coercion.</p>
<p>Moose::Util::TypeConstraints, Mouse::Util::TypeConstraints, MooseX::Types::Structured.</p>
<p>Types::XSD provides some type constraints based on XML Schema's data types; this includes constraints for ISO8601-formatted datetimes, integer ranges (e.g. <b>PositiveInteger[maxInclusive=&gt;10]</b> and so on.</p>
<p>Types::Encodings provides <b>Bytes</b> and <b>Chars</b> type constraints that were formerly found in Types::Standard.</p>
<p>Types::Common::Numeric and Types::Common::String provide replacements for MooseX::Types::Common.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
