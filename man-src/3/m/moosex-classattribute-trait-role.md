---
title: "MooseX::ClassAttribute::Trait::Role(3)"
name: "moosex-classattribute-trait-role"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-classattribute-trait-role/"
description: "MooseX::ClassAttribute::Trait::Role – A trait for roles with class attributes"
---

<p>MooseX::ClassAttribute::Trait::Role – A trait for roles with class attributes</p> <h2>VERSION</h2>
<p>version 0.29</p> <h2>SYNOPSIS</h2>
<pre><code>  for my $attr ( HasClassAttributes-&gt;meta()-&gt;get_all_class_attributes() )
  {
      print $attr-&gt;name();
  }</code></pre><h2>DESCRIPTION</h2>
<p>This role adds awareness of class attributes to a role metaclass object. It provides a set of introspection methods that largely parallel the existing attribute methods, except they operate on class attributes.</p> <h2>METHODS</h2>
<p>Every method provided by this role has an analogous method in &quot;Class::MOP::Class&quot; or &quot;Moose::Meta::Class&quot; for regular attributes.</p> <h3>$meta-&gt;has_class_attribute($name)</h3> <h3>$meta-&gt;get_class_attribute($name)</h3> <h3>$meta-&gt;<b>get_class_attribute_list()</b></h3>
<p>These methods are exactly like their counterparts in MooseX::ClassAttribute::Trait::Class.</p> <h3>$meta-&gt;add_class_attribute(...)</h3>
<p>This accepts the same options as the Moose::Meta::Attribute &quot;add_attribute()&quot; method. However, if an attribute is specified as &quot;required&quot; an error will be thrown.</p> <h3>$meta-&gt;remove_class_attribute($name)</h3>
<p>If the named class attribute exists, it is removed from the role.</p> <h2>BUGS</h2>
<p>See MooseX::ClassAttribute for details.</p>
<p>Bugs may be submitted through the RT bug tracker &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-ClassAttribute&gt; (or bug-moosex-classattribute@rt.cpan.org &lt;mailto:bug-moosex-classattribute@rt.cpan.org&gt;).</p>
<p>I am also usually active on IRC as 'drolsky' on &quot;irc://irc.perl.org&quot;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is Copyright (c) 2016 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
