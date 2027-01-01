---
title: "Mouse::Spec(3)"
name: "mouse-spec"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse-spec/"
description: "Mouse::Spec – To what extent Mouse is compatible with Moose"
---

<p>Mouse::Spec – To what extent Mouse is compatible with Moose</p> <h2>VERSION</h2>
<p>This document describes Mouse version v2.6.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mouse::Spec;
    printf "Mouse/%s is compatible with Moose/%s\n",
        Mouse::Spec-&gt;MouseVersion, Mouse::Spec-&gt;MooseVersion;</code></pre><h2>DESCRIPTION</h2>
<p>Mouse is a subset of Moose. This document describes to what extend Mouse is compatible (and incompatible) with Moose.</p> <h3>Compatibility with Moose</h3>
<p><i>Sugary APIs</i></p>
<p>The sugary APIs are highly compatible with Moose. Methods which have the same name as Moose's are expected to be compatible with Moose's.</p>
<p><i>Meta object protocols</i></p>
<p>Meta object protocols are a subset of the counterpart of Moose. Their methods which have the same name as Moose's are expected to be compatible with Moose's. Feel free to use these methods even if they are not documented.</p>
<p>However, there are differences between Moose's MOP and Mouse's. For example, meta object protocols in Mouse have no attributes by default, so &quot;$metaclass-&gt;meta-&gt;make_immutable()&quot; will not work as you expect. <b>Don not make metaclasses immutable</b>.</p>
<p><i>Mouse::Meta::Instance</i></p>
<p>Meta instance mechanism is not implemented, so you cannot change the reftype of Mouse objects in the same way as Moose.</p>
<p><i>Role exclusion</i></p>
<p>Role exclusion, exclude(), is not implemented.</p>
<p><i>-metaclass in Mouse::Exporter</i></p>
<p>&quot;use Mouse -metaclass =&gt; ...&quot; are not implemented. Use &quot;use Mouse -traits =&gt; ...&quot; instead.</p>
<p><i>Mouse::Meta::Attribute::Native</i></p>
<p>Native traits are not supported directly, but &quot;MouseX::NativeTraits&quot; is available on CPAN. Once you have installed it, you can use it as the same way in Moose. That is, native traits are automatically loaded by Mouse.</p>
<p>See MouseX::NativeTraits for details.</p> <h3>Notes about Moose::Cookbook</h3>
<p>Many recipes in Moose::Cookbook fit Mouse, including:</p>
<ul> <li>Moose::Cookbook::Basics::Recipe1 - The (always classic) <b>Point</b> example</li> <li>Moose::Cookbook::Basics::Recipe2 - A simple <b>BankAccount</b> example</li> <li>Moose::Cookbook::Basics::Recipe3 - A lazy <b>BinaryTree</b> example</li> <li>Moose::Cookbook::Basics::Recipe4 - Subtypes, and modeling a simple <b>Company</b> class hierarchy</li> <li>Moose::Cookbook::Basics::Recipe5 - More subtypes, coercion in a <b>Request</b> class</li> <li>Moose::Cookbook::Basics::Recipe6 - The augment/inner example</li> <li>Moose::Cookbook::Basics::Recipe7 - Making Moose fast with immutable</li> <li>Moose::Cookbook::Basics::Recipe8 - Builder methods and lazy_build</li> <li>Moose::Cookbook::Basics::Recipe9 - Operator overloading, subtypes, and coercion</li> <li>Moose::Cookbook::Basics::Recipe10 - Using BUILDARGS and BUILD to hook into object construction</li> <li>Moose::Cookbook::Roles::Recipe1 - The Moose::Role example</li> <li>Moose::Cookbook::Roles::Recipe2 - Advanced Role Composition - method exclusion and aliasing</li> <li>Moose::Cookbook::Roles::Recipe3 - Applying a role to an object instance</li> <li>Moose::Cookbook::Meta::Recipe2 - A meta-attribute, attributes with labels</li> <li>Moose::Cookbook::Meta::Recipe3 - Labels implemented via attribute traits</li> <li>Moose::Cookbook::Extending::Recipe3 - Providing an alternate base object class</li>
</ul> <h2>SEE ALSO</h2>
<p>Mouse</p>
<p>Moose</p>
<p>Moose::Manual</p>
<p>Moose::Cookbook</p>
