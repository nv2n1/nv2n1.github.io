---
title: "MooseX::Blessed::Reconstruct(3)"
name: "moosex-blessed-reconstruct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-blessed-reconstruct/"
description: "MooseX::Blessed::Reconstruct – A Data::Visitor for creating Moose objects from blessed placeholders"
---

<p>MooseX::Blessed::Reconstruct – A Data::Visitor for creating Moose objects from blessed placeholders</p> <h2>VERSION</h2>
<p>version 1.01</p> <h2>SYNOPSIS</h2>
<pre><code>        use MooseX::Blessed::Reconstruct;
        my $obj = bless( {
                init_arg_foo =&gt; "Blah",
                arf =&gt; "yay",
        }, "Foo" );
        my $proper = MooseX::Blessed::Reconstruct-&gt;new-&gt;visit($obj);
        # equivalent to:
        my $proper = Foo-&gt;meta-&gt;new_object(%$obj);
        # but recursive (and works with shared references)</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of this module is to &quot;fix up&quot; blessed data into a real Moose object.</p> <h2>METHODS</h2>
<p>See Data::Visitor</p> <h3>new</h3>
<p>Constructor.</p>
<p><i>arguments</i></p>
<dl> 
<dt>load_classes</dt> 
<dd>If &quot;true&quot; (which is the default), we will try to require its class when the target object is &quot;visit&quot;ed.</dd>
</dl> <h3>load_classes</h3>
<p>Read/write accessor to the &quot;load_classes&quot; attribute. If &quot;true&quot;, we try to require its class when a target object is &quot;visit&quot;ed.</p> <h3>visit_object $object</h3>
<p>Calls &quot;load_class&quot; in Class::MOP on the &quot;ref&quot; of $object.</p>
<p>If there's a metaclass, calls &quot;visit_object_with_meta&quot;, otherwise &quot;visit_ref&quot; is used to walk the object brutishly.</p>
<p>Returns a deep clone of the input structure with all the Moose objects reconstructed &quot;properly&quot;.</p> <h3>visit_object_with_meta $obj, $meta</h3>
<p>Uses the metaclass $meta to create a new instance, registers the instance with Data::Visitor's cycle tracking, and then inflates it using &quot;new_object&quot; in Moose::Meta::Class.</p> <h3>prepare_args $obj</h3>
<p>Collapses $obj into key value pairs to be used as init args to &quot;new_object&quot; in Moose::Meta::Class.</p> <h2>AUTHORS</h2>
<ul> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li> <li>Jonathan Rockway &lt;jrockway@cpan.org&gt;</li> <li>Yanick Champoux &lt;yanick@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018, 2014 by Infinity Interactive, Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
