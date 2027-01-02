---
title: "MooseX::XSAccessor::Trait::Attribute(3)"
name: "moosex-xsaccessor-trait-attribute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-xsaccessor-trait-attribute/"
description: "MooseX::XSAccessor::Trait::Attribute – get the Class::XSAccessor effect for a single attribute"
---

<p>MooseX::XSAccessor::Trait::Attribute – get the Class::XSAccessor effect for a single attribute</p> <h2>SYNOPSIS</h2>
<pre><code>   package MyClass;
   
   use Moose;
   
   has foo =&gt; (
      traits =&gt; ["MooseX::XSAccessor::Trait::Attribute"],
      ...,
   );
   
   say __PACKAGE__-&gt;meta-&gt;get_attribute("foo")-&gt;accessor_is_simple;</code></pre><h2>DESCRIPTION</h2>
<p>Attributes with this trait have the following additional methods, which each return booleans:</p>
<dl> 
<dt>&quot;accessor_is_simple&quot;</dt> 
 
<dt>&quot;reader_is_simple&quot;</dt> 
 
<dt>&quot;writer_is_simple&quot;</dt> 
 
<dt>&quot;predicate_is_simple&quot;</dt> 
 
<dt>&quot;clearer_is_simple&quot;</dt> 

</dl>
<p>What is meant by simple? Simple enough for Class::XSAccessor to take over the accessor's duties.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-moosex-xsaccessor/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>MooseX::XSAccessor.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
