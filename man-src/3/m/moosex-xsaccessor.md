---
title: "MooseX::XSAccessor(3)"
name: "moosex-xsaccessor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-xsaccessor/"
description: "MooseX::XSAccessor – use Class::XSAccessor to speed up Moose accessors"
---

<p>MooseX::XSAccessor – use Class::XSAccessor to speed up Moose accessors</p> <h2>SYNOPSIS</h2>
<pre><code>   package MyClass;
   
   use Moose;
   use MooseX::XSAccessor;
   
   has foo =&gt; (...);</code></pre><h2>DESCRIPTION</h2>
<p>This module accelerates Moose-generated accessor, reader, writer and predicate methods using Class::XSAccessor. You get a speed-up for no extra effort. It is automatically applied to every attribute in the class.</p>
<p>The use of the following features of Moose attributes prevents a reader from being accelerated:</p>
<ul> <li>Lazy builder or lazy default.</li> <li>Auto-deref. (Does anybody use this anyway??)</li>
</ul>
<p>The use of the following features prevents a writer from being accelerated:</p>
<ul> <li>Type constraints (except &quot;Any&quot;; &quot;Any&quot; is effectively a no-op).</li> <li>Triggers</li> <li>Weak references</li>
</ul>
<p>An &quot;rw&quot; accessor is effectively a reader and a writer glued together, so both of the above lists apply.</p>
<p>Predicates can always be accelerated, provided you're using Class::XSAccessor 1.17 or above.</p>
<p>Clearers can not be accelerated (as of current versions of Class::XSAccessor).</p> <h3>Functions</h3>
<p>This module also provides one function, which is not exported so needs to be called by its full name.</p>
<dl> 
<dt>MooseX::XSAccessor::is_xs($sub)</dt> 
<dd>Returns a boolean indicating whether a sub is an XSUB. <p>$sub may be a coderef, Class::MOP::Method object, or a qualified sub name as a string (e.g. &quot;MyClass::foo&quot;).</p> <p>This function doesn't just work with accessors, but should be able to detect the difference between Perl and XS subs in general. (It may not be 100% reliable though.)</p> </dd>
</dl> <h3>Chained accessors and writers</h3>
<p>MooseX::XSAccessor can detect chained accessors and writers created using MooseX::Attribute::Chained, and can accelerate those too.</p>

<pre>   package Local::Class;
   use Moose;
   use MooseX::XSAccessor;
   use MooseX::Attribute::Chained;
   
   has foo =&gt; (traits =&gt; [&quot;Chained&quot;], is =&gt; &quot;rw&quot;);
   has bar =&gt; (traits =&gt; [&quot;Chained&quot;], is =&gt; &quot;ro&quot;, writer =&gt; &quot;_set_bar&quot;);
   has baz =&gt; (                       is =&gt; &quot;rw&quot;);  # not chained
   
   my $obj = &quot;Local::Class&quot;-&gt;new;
   $obj-&gt;foo(1)-&gt;_set_bar(2);
   print $obj-&gt;dump;
</pre> <h3>Lvalue accessors</h3>
<p>MooseX::XSAccessor will detect lvalue accessors created with MooseX::LvalueAttribute and, by default, skip accelerating them.</p>
<p>However, by setting $MooseX::XSAccessor::LVALUE to true (preferably using the &quot;local&quot; Perl keyword), you can force it to accelerate those too. This introduces a visible change in behaviour though. MooseX::LvalueAttribute accessors normally allow two patterns for setting the value:</p>

<pre>   $obj-&gt;foo = 42;   # as an lvalue
   $obj-&gt;foo(42);    # as a method call
</pre>
<p>However, once accelerated, they may <i>only</i> be set as an lvalue. For this reason, setting $MooseX::XSAccessor::LVALUE to true is considered an experimental feature.</p> <h2>HINTS</h2>
<ul> <li>Make attributes read-only when possible. This means that type constraints and coercions will only apply to the constructor, not the accessors, enabling the accessors to be accelerated.</li> <li>If you do need a read-write attribute, consider making the main accessor read-only, and having a separate writer method. (Like MooseX::SemiAffordanceAccessor.)</li> <li>Make defaults eager instead of lazy when possible, allowing your readers to be accelerated.</li> <li>If you need to accelerate just a specific attribute, apply the attribute trait directly:  <pre>   package MyClass;
   
   use Moose;
   
   has foo =&gt; (
      traits =&gt; [&quot;MooseX::XSAccessor::Trait::Attribute&quot;],
      ...,
   );
    </pre> </li> <li>If you don't want to add a dependency on MooseX::XSAccessor, but do want to use it if it's available, the following code will use it optionally:  <pre>   package MyClass;
   
   use Moose;
   BEGIN { eval &quot;use MooseX::XSAccessor&quot; };
   
   has foo =&gt; (...);
    </pre> </li>
</ul> <h2>CAVEATS</h2>
<ul> <li>Calling a writer method without a parameter in Moose does not raise an exception:  <pre>   $person-&gt;set_name();    # sets name attribute to &quot;undef&quot;
    </pre> <p>However, this is a fatal error in Class::XSAccessor.</p> </li> <li>MooseX::XSAccessor does not play nice with attribute traits that alter accessor behaviour, or define additional accessors for attributes. MooseX::SetOnce is an example thereof. MooseX::Attribute::Chained is handled as a special case.</li> <li>MooseX::XSAccessor only works on blessed hash storage; not e.g. MooseX::ArrayRef or MooseX::InsideOut. MooseX::XSAccessor is usually able to detect such situations and silently switch itself off.</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-moosex-xsaccessor/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>MooseX::XSAccessor::Trait::Attribute.</p>
<p>Moose, Moo, Class::XSAccessor.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013, 2017, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
