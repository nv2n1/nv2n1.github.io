---
title: "Perl::Critic::Policy::Variables::RequireInitializationForLocalVars(3)"
name: "perl-critic-policy-variables-requireinitializationforlocalvars"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-requireinitializationforlocalvars/"
description: "Perl::Critic::Policy::Variables::RequireInitializationForLocalVars – Write \"local $foo = $bar;\" instead of just \"local $foo;\"."
---

<p>Perl::Critic::Policy::Variables::RequireInitializationForLocalVars – Write &quot;local $foo = $bar;&quot; instead of just &quot;local $foo;&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Most people don't realize that a localized copy of a variable does not retain its original value. Unless you initialize the variable when you &quot;local&quot;-ize it, it defaults to &quot;undef&quot;. If you want the variable to retain its original value, just initialize it to itself. If you really do want the localized copy to be undef, then make it explicit.</p>

<pre>    package Foo;
    $Bar = '42';
    package Baz;
    sub frobulate {
        local $Foo::Bar;              #not ok, local $Foo::Bar is 'undef'
        local $Foo::Bar = undef;      #ok, local $Foo::Bar is obviously 'undef'
        local $Foo::Bar = $Foo::Bar;  #ok, local $Foo::Bar still equals '42'
    }
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
