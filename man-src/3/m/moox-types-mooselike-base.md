---
title: "MooX::Types::MooseLike::Base(3)"
name: "moox-types-mooselike-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-types-mooselike-base/"
description: "MooX::Types::MooseLike::Base – A set of basic Moose-like types for Moo"
---

<p>MooX::Types::MooseLike::Base – A set of basic Moose-like types for Moo</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyPackage;
  use Moo;
  use MooX::Types::MooseLike::Base qw(:all);
  has "beers_by_day_of_week" =&gt; (
      isa =&gt; HashRef
  );
  has "current_BAC" =&gt; (
      isa =&gt; Num
  );
  # Also supporting is_$type.  For example, is_Int() can be used as follows
  has 'legal_age' =&gt; (
      is =&gt; 'ro',
      isa =&gt; sub { die "$_[0] is not of legal age"
                   unless (is_Int($_[0]) &amp;&amp; $_[0] &gt; 17) },
  );</code></pre><h2>DESCRIPTION</h2>
<p>Moo attributes (like Moose) have an 'isa' property. This module provides some basic types for this property. One can import all types with ':all' tag or import a list of types like:</p>

<pre>  use MooX::Types::MooseLike::Base qw/HashRef ArrayRef/;
</pre>
<p>so one could then declare some attributes like:</p>

<pre>  has 'contact' =&gt; (
    is =&gt; 'ro',
    isa =&gt; HashRef,
  );
  has 'guest_list' =&gt; (
    is =&gt; 'ro',
    isa =&gt; ArrayRef[HashRef],
  );
</pre>
<p>These types provide a check that the <i>contact</i> attribute is a &quot;hash&quot; reference, and that the <i>guest_list</i> is an &quot;array of hash&quot; references.</p> <h2>TYPES (1st class functions - return a coderef)</h2> <h3>Any</h3>
<p>Any type (test is always true)</p> <h3>Item</h3>
<p>Synonymous with Any type</p> <h3>Undef</h3>
<p>A type that is not defined</p> <h3>Defined</h3>
<p>A type that is defined</p> <h3>Bool</h3>
<p>A boolean 1|0 type</p> <h3>Value</h3>
<p>A non-reference type</p> <h3>Ref</h3>
<p>A reference type</p> <h3>Str</h3>
<p>A non-reference type where a reference to it is a SCALAR</p> <h3>Num</h3>
<p>A number type</p> <h3>Int</h3>
<p>An integer type</p> <h3>ArrayRef</h3>
<p>An ArrayRef (ARRAY) type</p> <h3>HashRef</h3>
<p>A HashRef (HASH) type</p> <h3>CodeRef</h3>
<p>A CodeRef (CODE) type</p> <h3>RegexpRef</h3>
<p>A regular expression reference type</p> <h3>GlobRef</h3>
<p>A glob reference type</p> <h3>FileHandle</h3>
<p>A type that is either a builtin perl filehandle or an IO::Handle object</p> <h3>Object</h3>
<p>A type that is an object (think blessed)</p> <h2>PARAMETERIZED TYPES</h2> <h3>Parameterizing Types With a Single Type</h3>
<p>The following types can be parameterized with other types.</p>
<p><i>ArrayRef</i></p>
<p>For example, ArrayRef[HashRef]</p>
<p><i>HashRef</i></p>
<p><i>ScalarRef</i></p>
<p><i>Maybe</i></p>
<p>For example, Maybe[Int] would be an integer or undef</p> <h3>Parameterizing Types With Multiple Types</h3>
<p><i>AnyOf</i></p>
<p>Check if the attribute is any of the listed types (think union). Takes a list of types as the argument, for example:</p>

<pre>  isa =&gt; AnyOf[Int, ArrayRef[Int], HashRef[Int]]
</pre>
<p>Note: AnyOf is passed an ArrayRef[CodeRef]</p>
<p><i>AllOf</i></p>
<p>Check if the attribute is all of the listed types (think intersection). Takes a list of types as the argument. For example:</p>

<pre>  isa =&gt; AllOf[
    InstanceOf['Human'],
    ConsumerOf['Air'],
    HasMethods['breath', 'dance']
  ],
</pre> <h3>Parameterizing Types With (Multiple) Strings</h3>
<p>In addition, we have some parameterized types that take string arguments.</p>
<p><i>InstanceOf</i></p>
<p>Check if the attribute is an object instance of one or more classes. Uses &quot;blessed&quot; and &quot;isa&quot; to do so. Takes a list of class names as the argument. For example:</p>

<pre>  isa =&gt; InstanceOf['MyClass','MyOtherClass']
</pre>
<p>Note: InstanceOf is passed an ArrayRef[Str]</p>
<p><i>ConsumerOf</i></p>
<p>Check if the attribute is blessed and consumes one or more roles. Uses &quot;blessed&quot; and &quot;does&quot; to do so. Takes a list of role names as the arguments. For example:</p>

<pre>  isa =&gt; ConsumerOf['My::Role', 'My::AnotherRole']
</pre>
<p><i>HasMethods</i></p>
<p>Check if the attribute is blessed and has one or more methods. Uses &quot;blessed&quot; and &quot;can&quot; to do so. Takes a list of method names as the arguments. For example:</p>

<pre>  isa =&gt; HasMethods[qw/postulate contemplate liberate/]
</pre>
<p><i>Enum</i></p>
<p>Check if the attribute is one of the enumerated strings. Takes a list of possible string values. For example:</p>

<pre>  isa =&gt; Enum['rock', 'spock', 'paper', 'lizard', 'scissors']
</pre> <h2>SEE ALSO</h2>
<p>MooX::Types::MooseLike::Numeric - an example of building subtypes.</p>
<p>MooX::Types::SetObject - an example of building parameterized types.</p>
<p>MooX::Types::MooseLike::Email, MooX::Types::MooseLike::DateTime</p> <h2>AUTHOR</h2>
<p>Mateu Hunter &quot;hunter@missoula.org&quot;</p> <h2>THANKS</h2>
<p>mst has provided critical guidance on the design</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2015 Mateu Hunter</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
