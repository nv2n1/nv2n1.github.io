---
title: "MooseX::Types::VariantTable::Declare(3)"
name: "moosex-types-varianttable-declare"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-varianttable-declare/"
description: "MooseX::Types::VariantTable::Declare – Declarative sugar for MooseX::Types::VariantTable based methods."
---

<p>MooseX::Types::VariantTable::Declare – Declarative sugar for MooseX::Types::VariantTable based methods.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Awesome;
    use Moose;
    variant_method dance =&gt; Item =&gt; sub {
        # Item is the least derived type in the hierarchy,
        # every other type subtypes it
        # this is in effect a fallback
        return "fallback";
    };
    # a more specific type
    variant_method dance =&gt; Ballerina =&gt; sub {
        my ( $self, $ballerina, @args ) = @_;
        $ballerina; # a value that passed the TC named "Ballerina"
        return "pretty!";
    };
    # also works with objects
    variant_method dance =&gt; $type_object =&gt; sub { ... };</code></pre><h2>DESCRIPTION</h2>
<p>This module provides declarative sugar for defining Moose::Meta::Method::VariantTable methods in your Moose classes and roles.</p>
<p>These methods have some semantics:</p> <h3>Declaration</h3>
<p>The order of the declarations do not matter in most cases.</p>
<p>It is the type hierarchy that defines the order in which the constraints are checked and items dispatched.</p>
<p>However, in the case that two constraints without an explicit relationship between them (one is a subtype of the other) both accept the same value, the one that was declared earlier will win. There is no way around this issue, so be careful what types you use especially when mixing variants form many different sources.</p>
<p>Adding the same type to a variant table twice is an error.</p> <h3>Inheritence</h3>
<p>When dispatching all of the subclass's variants will be tried before the superclass.</p>
<p>This allows shadowing of types from the superclass even using broader types.</p> <h3>Roles</h3>
<p>... are currently broken.</p>
<p>Don't use variant table methods in a role, unless that's the only definition, because in the future variant table merging will happen at role composition time in a role composition like way, so your code will not continue to work the same.</p>
