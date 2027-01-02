---
title: "MooseX::TraitFor::Meta::Class::BetterAnonClassNames(3)"
name: "moosex-traitfor-meta-class-betteranonclassnames"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-traitfor-meta-class-betteranonclassnames/"
description: "MooseX::TraitFor::Meta::Class::BetterAnonClassNames – Metaclass trait to *attempt* to demystify generated anonymous class names"
---

<p>MooseX::TraitFor::Meta::Class::BetterAnonClassNames – Metaclass trait to *attempt* to demystify generated anonymous class names</p> <h2>VERSION</h2>
<p>This document describes version 0.002003 of MooseX::TraitFor::Meta::Class::BetterAnonClassNames - released March 23, 2017 as part of MooseX-TraitFor-Meta-Class-BetterAnonClassNames.</p> <h2>ATTRIBUTES</h2> <h3>is_anon</h3>
<p>Read-only, Boolean, default: false.</p>
<p>Provides an attribute in the place of &quot;is_anon&quot; in Class::MOP::Package.</p> <h3>anon_package_prefix</h3>
<p>Read-only, String</p> <h2>METHODS</h2> <h3>_build_anon_package_prefix</h3>
<p>Builder method for the &quot;anon_package_prefix&quot; attribute.</p> <h3>_anon_package_middle</h3>
<p>Defines what the &quot;middle&quot; of our anonymous package names is; provided for ease of overriding and hardcoded to:</p>

<pre>    ::__ANON__::SERIAL::
</pre> <h3>_anon_package_prefix</h3>
<p>Returns the full prefix used to generate anonymous package names; if called on an instance then returns a sensible prefix (generally class name) stashed in &quot;anon_package_prefix&quot;; otherwise returns the result of a call to &quot;_anon_package_prefix&quot; in Moose::Meta::Class.</p> <h3>create</h3>
<p>Set the package name to a nicer anonymous class name if is_anon is passed and true and anon_package_prefix is passed and a non-empty string.</p> <h3>create_anon_class</h3>
<p>Create an anonymous class, as via &quot;create_anon_class&quot; in Moose::Meta::Class, but with a kinder, gentler package name -- if possible.</p> <h2>SUMMARY</h2>
<p>You really want to be looking at &quot;with_traits&quot; in MooseX::Util.</p> <h2>TRAIT ALIASES</h2> <h3>BetterAnonClassNames</h3>
<p>Resolves out to the full name of this trait.</p> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<dl> 
<dt>•</dt> 
<dd>MooseX::Util</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/RsrchBoy/moosex-traitfor-meta-class-betteranonclassnames/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Chris Weyl.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
