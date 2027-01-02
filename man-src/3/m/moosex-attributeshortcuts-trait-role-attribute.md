---
title: "MooseX::AttributeShortcuts::Trait::Role::Attribute(3)"
name: "moosex-attributeshortcuts-trait-role-attribute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-attributeshortcuts-trait-role-attribute/"
description: "MooseX::AttributeShortcuts::Trait::Role::Attribute – Role attribute trait to create builder method"
---

<p>MooseX::AttributeShortcuts::Trait::Role::Attribute – Role attribute trait to create builder method</p> <h2>VERSION</h2>
<p>This document describes version 0.037 of MooseX::AttributeShortcuts::Trait::Role::Attribute - released November 20, 2017 as part of MooseX-AttributeShortcuts.</p> <h2>DESCRIPTION</h2>
<p>Normally, attribute options processing takes place at the time an attribute is created and attached to a class, either by virtue of a &quot;has&quot; statement in a class definition or when a role is applied to a class.</p>
<p>This is not an optimal approach for inline builder methods.</p>
<p>This is a role attribute trait, to create builder methods when role attributes are created, so that they can be aliased, excluded, etc, like any other role method.</p> <h2>ROLE PARAMETERS</h2>
<p>Parameterized roles accept parameters that influence their construction. This role accepts the following parameters.</p> <h3>builder_prefix</h3> <h2>AROUND METHOD MODIFIERS</h2> <h3>new</h3>
<p>If we have an inline builder defined in our role options, swizzle our options such that &quot;builder&quot; becomes the builder method name, and &quot;anon_builder&quot; is the anonymous sub.</p> <h2>AFTER METHOD MODIFIERS</h2> <h3>attach_to_role</h3>
<p>If we have an inline builder defined in our role options, install it as a method.</p> <h2>METHODS</h2> <h3><b>builder_method_metaclass()</b></h3>
<p>Returns the metaclass we'll use to install a inline builder.</p> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<dl> 
<dt>•</dt> 
<dd>MooseX::AttributeShortcuts</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/RsrchBoy/moosex-attributeshortcuts/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017, 2015, 2014, 2013, 2012, 2011 by Chris Weyl.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
