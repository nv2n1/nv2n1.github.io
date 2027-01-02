---
title: "MooseX::Clone(3)"
name: "moosex-clone"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-clone/"
description: "MooseX::Clone – Fine-grained cloning support for Moose objects."
---

<p>MooseX::Clone – Fine-grained cloning support for Moose objects.</p> <h2>VERSION</h2>
<p>version 0.06</p> <h2>SYNOPSIS</h2>
<pre><code>    package Bar;
    use Moose;
    with qw(MooseX::Clone);
    has foo =&gt; (
        isa =&gt; "Foo",
        traits =&gt; [qw(Clone)], # this attribute will be recursively cloned
    );
    package Foo;
    use Moose;
    # this API is used/provided by MooseX::Clone
    sub clone {
        my ( $self, %params ) = @_;
        # ...
    }
    # used like this:
    my $bar = Bar-&gt;new( foo =&gt; Foo-&gt;new );
    my $copy = $bar-&gt;clone( foo =&gt; [ qw(Args for Foo::clone) ] );</code></pre><h2>DESCRIPTION</h2>
<p>Out of the box Moose only provides very barebones cloning support in order to maximize flexibility.</p>
<p>This role provides a &quot;clone&quot; method that makes use of the low level cloning support already in Moose and adds selective deep cloning based on introspection on top of that. Attributes with the &quot;Clone&quot; trait will handle cloning of data within the object, typically delegating to the attribute value's own &quot;clone&quot; method.</p> <h2>TRAITS</h2>
<dl> 
<dt>Clone</dt> 
<dd>By default Moose objects are cloned like this:  <pre>    bless { %$old }, ref $old;
    </pre> <p>By specifying the Clone trait for certain attributes custom behavior the value's own &quot;clone&quot; method will be invoked.</p> <p>By extending this trait you can create custom cloning for certain attributes.</p> <p>By creating &quot;clone&quot; methods for your objects (e.g. by composing MooseX::Compile) you can make them interact with this trait.</p> </dd> 
<dt>NoClone</dt> 
<dd>Specifies attributes that should be skipped entirely while cloning.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>clone %params</dt> 
<dd>Returns a clone of the object. <p>All attributes which do the MooseX::Clone::Meta::Attribute::Trait::Clone role will handle cloning of that attribute. All other fields are plainly copied over, just like in &quot;clone_object&quot; in Class::MOP::Class.</p> <p>Attributes whose &quot;init_arg&quot; is in %params and who do the &quot;Clone&quot; trait will get that argument passed to the &quot;clone&quot; method (dereferenced). If the attribute does not self-clone then the param is used normally by &quot;clone_object&quot; in Class::MOP::Class, that is it will simply shadow the previous value, and does not have to be an array or hash reference.</p> </dd>
</dl> <h2>TODO</h2>
<p>Refactor to work in term of a metaclass trait so that &quot;meta-&gt;clone_object&quot; will still do the right thing.</p> <h2>THANKS</h2>
<p>clkao made the food required to write this module</p> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by XXXX XXX'XX (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
