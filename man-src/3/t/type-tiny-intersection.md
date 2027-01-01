---
title: "Type::Tiny::Intersection(3)"
name: "type-tiny-intersection"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-intersection/"
description: "Type::Tiny::Intersection – intersection type constraints"
---

<p>Type::Tiny::Intersection – intersection type constraints</p> <h2>SYNOPSIS</h2>
<p>Using via the "&amp;" operator overload:</p><pre><code>  package Local::Stash {
    use Moo;
    use Types::Common qw( LowerCaseStr StrLength );
    
    has identifier =&gt; (
      is   =&gt; 'ro',
      isa  =&gt; (LowerCaseStr) &amp; (StrLength[4, 8]),
    );
  }
  
  my $x = Local::Stash-&gt;new( data =&gt; {} );  # not ok
  my $y = Local::Stash-&gt;new( data =&gt; [] );  # not ok</code></pre><p>Note that it is a good idea to enclose each type being intersected in parentheses to avoid Perl thinking the "&amp;" is the sigil for a coderef.</p><p>Using Type::Tiny::Intersection's object-oriented interface:</p><pre><code>  package Local::Stash {
    use Moo;
    use Types::Common qw( LowerCaseStr StrLength );
    use Type::Tiny::Intersection;
    
    my $ShortLcStr = Type::Tiny::Intersection-&gt;new(
      name             =&gt; 'AnyData',
      type_constraints =&gt; [ LowerCaseStr, StrLength[4, 8] ],
    );
    
    has identifier =&gt; (
      is   =&gt; 'ro',
      isa  =&gt; $ShortLcStr,
    );
  }</code></pre><p>Using Type::Utils's functional interface:</p><pre><code>  package Local::Stash {
    use Moo;
    use Types::Common qw( LowerCaseStr StrLength );
    use Type::Utils;
    
    my $ShortLcStr = intersection ShortLcStr =&gt; [ LowerCaseStr, StrLength[4, 8] ];
    
    has identifier =&gt; (
      is   =&gt; 'ro',
      isa  =&gt; $ShortLcStr,
    );
  }</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>Intersection type constraints.</p>
<p>Intersection type constraints are not often very useful. Consider the intersection of <b>HashRef</b> and <b>ArrayRef</b>. A value will only pass if it is both a hashref and an arrayref. Given that neither of those type constraints accept &quot;undef&quot; or overloaded objects, there is no possible value that can pass both.</p>
<p>Which is not to say that intersections are never useful, but it happens quite rarely.</p>
<p>This package inherits from Type::Tiny; see that for most documentation. Major differences are listed below:</p> <h3>Constructor</h3>
<p>The &quot;new&quot; constructor from Type::Tiny still works, of course. But there is also:</p>
<dl> 
<dt>new_by_overload(%attributes)</dt> 
<dd>Like the &quot;new&quot; constructor, but will sometimes return another type constraint which is not strictly an instance of Type::Tiny::Intersection, but still encapsulates the same meaning. This constructor is used by Type::Tiny's overloading of the &quot;&amp;&quot; operator.</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;type_constraints&quot;</dt> 
<dd>Arrayref of type constraints. <p>When passed to the constructor, if any of the type constraints in the intersection is itself an intersection type constraint, this is &quot;exploded&quot; into the new intersection.</p> </dd> 
<dt>&quot;constraint&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass a constraint coderef to the constructor. Instead rely on the default.</dd> 
<dt>&quot;inlined&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass an inlining coderef to the constructor. Instead rely on the default.</dd> 
<dt>&quot;parent&quot;</dt> 
<dd>Unlike Type::Tiny, you <i>cannot</i> pass an inlining coderef to the constructor. A parent will instead be automatically calculated. <p>(Technically any of the types in the intersection could be treated as a parent type; we choose the first arbitrarily.)</p> </dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>stringifies_to($constraint)</dt> 
<dd>See Type::Tiny::ConstrainedObject.</dd> 
<dt>numifies_to($constraint)</dt> 
<dd>See Type::Tiny::ConstrainedObject.</dd> 
<dt>&quot;with_attribute_values($attr1 =&gt; $constraint1, ...)&quot;</dt> 
<dd>See Type::Tiny::ConstrainedObject.</dd>
</dl> <h3>Overloading</h3>
<dl> 
<dt>•</dt> 
<dd>Arrayrefification calls &quot;type_constraints&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny::Manual.</p>
<p>Type::Tiny.</p>
<p>MooseX::Meta::TypeConstraint::Intersection.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
