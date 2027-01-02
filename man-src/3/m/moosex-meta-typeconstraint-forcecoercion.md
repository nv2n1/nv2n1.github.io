---
title: "MooseX::Meta::TypeConstraint::ForceCoercion(3)"
name: "moosex-meta-typeconstraint-forcecoercion"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-meta-typeconstraint-forcecoercion/"
description: "MooseX::Meta::TypeConstraint::ForceCoercion – Force coercion when validating type constraints"
---

<p>MooseX::Meta::TypeConstraint::ForceCoercion – Force coercion when validating type constraints</p> <h2>VERSION</h2>
<p>version 0.01</p> <h2>SYNOPSIS</h2>
<pre><code>    use MooseX::Types:::Moose qw/Str Any/;
    use Moose::Util::TypeConstraints;
    use MooseX::Meta::TypeConstraint::ForceCoercion;
    # get any type constraint
    my $tc = Str;
    # declare one or more coercions for it
    coerce $tc,
        from Any,
        via { ... };
    # wrap the $tc to force coercion
    my $coercing_tc = MooseX::Meta::TypeConstraint::ForceCoercion-&gt;new(
        type_constraint =&gt; $tc,
    );
    # check a value against new type constraint. this will run the type
    # coercions for the wrapped type, even if the value already passes
    # validation before coercion. it will fail if the value couldn't be
    # coerced
    $coercing_tc-&gt;check('Affe');</code></pre><h2>DESCRIPTION</h2>
<p>This class allows to wrap any &quot;Moose::Meta::TypeConstraint&quot; in a way that will force coercion of the value when checking or validating a value against it.</p> <h2>ATTRIBUTES</h2> <h3>type_constraint</h3>
<p>The type constraint to wrap. All methods except for &quot;validate&quot; and &quot;check&quot; are delegated to the value of this attribute.</p> <h2>METHODS</h2> <h3>check ($value)</h3>
<p>Same as &quot;Moose::Meta::TypeConstraint::check&quot;, except it will always try to coerce $value before checking it against the actual type constraint. If coercing fails the check will fail, too.</p> <h3>validate ($value, $coerced_ref?)</h3>
<p>Same as &quot;Moose::Meta::TypeConstraint::validate&quot;, except it will always try to coerce $value before validating it against the actual type constraint. If coercing fails the validation will fail, too.</p>
<p>If coercion was successful and a $coerced_ref references was passed, the coerced value will be stored in that.</p> <h2>AUTHOR</h2>
<pre>  Florian Ragwitz &lt;rafl@debian.org&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as perl itself.</p>
