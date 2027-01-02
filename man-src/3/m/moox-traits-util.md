---
title: "MooX::Traits::Util(3)"
name: "moox-traits-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-traits-util/"
description: "MooX::Traits::Util – non-role alternative to MooX::Traits"
---

<p>MooX::Traits::Util – non-role alternative to MooX::Traits</p> <h2>SYNOPSIS</h2>
<p>Given some roles:</p><pre><code>   package Role;
   use Moo::Role;
   has foo =&gt; ( is =&gt; 'ro', required =&gt; 1 );</code></pre><p>And a class:</p><pre><code>   package Class;
   use Moo;</code></pre><p>Apply the roles to the class:</p><pre><code>   use MooX::Traits::Util -all;
   
   my $class = new_class_with_traits('Class', 'Role');</code></pre><p>Then use your customized class:</p><pre><code>   my $object = $class-&gt;new( foo =&gt; 42 );
   $object-&gt;isa('Class'); # true
   $object-&gt;does('Role'); # true
   $object-&gt;foo; # 42</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the functionality of MooX::Traits, but it's an exporter rather than a role.</p>
<p>It's inspired by, but not compatible with MooseX::Traits::Util. The latter module is undocumented, and it's not entirely clear whether it's intended to be consumed by end-users, or is an entirely internal API.</p>
<p>This module exports nothing by default.</p> <h3>Functions</h3>
<dl> 
<dt>&quot;new_class_with_traits( $class, @traits )&quot;</dt> 
<dd>Return a new class name with the traits applied. <p>This function is not quite compatible with the &quot;new_class_with_traits&quot; function provided by MooseX::Traits::Util, in that the latter will return a metaclass object.</p> <p>This function can be exported.</p> </dd> 
<dt>&quot;new_class_with_traits_one_by_one( $class, @traits )&quot;</dt> 
<dd>Rather than applying the the traits simultaneously, the traits are applied one at a time. It is roughly equivalent to:  <pre>   use List::Util qw(reduce);
   use MooX::Traits::Util qw( new_class_with_traits );
   
   my $class  = ...;
   my @traits = ...;
   my $new    = reduce { new_class_with_traits($a, $b) } $class, @traits;
    </pre> <p>Applying traits one by one has implications for method modifiers, and for method conflict detection. <b>Use with caution.</b></p> <p>There is no equivalent functionality in MooseX::Traits::Util.</p> <p>This function can be exported.</p> </dd> 
<dt>&quot;resolve_traits( $class, @traits )&quot;</dt> 
<dd>This function returns a list of traits, but does not apply them to the class. It honours the class' &quot;_trait_namespace&quot; method (but only if the class does the MooX::Traits role) and handles parameter hashrefs for parameterizable roles. (That is, parameters are applied to the role, and the list of traits returned by the function includes the result of that application instead of including the original hashref.) <p>This function is not quite compatible with the &quot;resolve_traits&quot; function provided by MooseX::Traits::Util, in that the latter will not handle parameter hashrefs, trusting Moose to do that.</p> <p>This function <i>cannot</i> be exported.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=MooX-Traits&gt;.</p> <h2>SEE ALSO</h2>
<p>MooX::Traits.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
