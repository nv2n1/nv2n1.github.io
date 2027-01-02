---
title: "MooseX::ClassAttribute::Trait::Class(3)"
name: "moosex-classattribute-trait-class"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-classattribute-trait-class/"
description: "MooseX::ClassAttribute::Trait::Class – A trait for classes with class attributes"
---

<p>MooseX::ClassAttribute::Trait::Class – A trait for classes with class attributes</p> <h2>VERSION</h2>
<p>version 0.29</p> <h2>SYNOPSIS</h2>
<pre><code>  for my $attr ( HasClassAttributes-&gt;meta()-&gt;get_all_class_attributes() )
  {
      print $attr-&gt;name();
  }</code></pre><h2>DESCRIPTION</h2>
<p>This role adds awareness of class attributes to a metaclass object. It provides a set of introspection methods that largely parallel the existing attribute methods, except they operate on class attributes.</p> <h2>METHODS</h2>
<p>Every method provided by this role has an analogous method in &quot;Class::MOP::Class&quot; or &quot;Moose::Meta::Class&quot; for regular attributes.</p> <h3>$meta-&gt;has_class_attribute($name)</h3> <h3>$meta-&gt;get_class_attribute($name)</h3> <h3>$meta-&gt;<b>get_class_attribute_list()</b></h3>
<p>These methods operate on the current metaclass only.</p> <h3>$meta-&gt;add_class_attribute(...)</h3>
<p>This accepts the same options as the Moose::Meta::Attribute &quot;add_attribute()&quot; method. However, if an attribute is specified as &quot;required&quot; an error will be thrown.</p> <h3>$meta-&gt;remove_class_attribute($name)</h3>
<p>If the named class attribute exists, it is removed from the class, along with its accessor methods.</p> <h3>$meta-&gt;<b>get_all_class_attributes()</b></h3>
<p>This method returns a list of attribute objects for the class and all its parent classes.</p> <h3>$meta-&gt;find_class_attribute_by_name($name)</h3>
<p>This method looks at the class and all its parent classes for the named class attribute.</p> <h3>$meta-&gt;get_class_attribute_value($name)</h3> <h3>$meta-&gt;set_class_attribute_value($name, $value)</h3> <h3>$meta-&gt;set_class_attribute_value($name)</h3> <h3>$meta-&gt;clear_class_attribute_value($name)</h3>
<p>These methods operate on the storage for class attribute values, which is attached to the metaclass object.</p>
<p>There's really no good reason for you to call these methods unless you're doing some deep hacking. They are named as public methods solely because they are used by other meta roles and classes in this distribution.</p> <h2>BUGS</h2>
<p>See MooseX::ClassAttribute for details.</p>
<p>Bugs may be submitted through the RT bug tracker &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-ClassAttribute&gt; (or bug-moosex-classattribute@rt.cpan.org &lt;mailto:bug-moosex-classattribute@rt.cpan.org&gt;).</p>
<p>I am also usually active on IRC as 'drolsky' on &quot;irc://irc.perl.org&quot;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is Copyright (c) 2016 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
