---
title: "Perl::Critic::Policy::Variables::ProhibitConditionalDeclarations(3)"
name: "perl-critic-policy-variables-prohibitconditionaldeclarations"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-prohibitconditionaldeclarations/"
description: "Perl::Critic::Policy::Variables::ProhibitConditionalDeclarations – Do not write \" my $foo = $bar if $baz; \"."
---

<p>Perl::Critic::Policy::Variables::ProhibitConditionalDeclarations – Do not write &quot; my $foo = $bar if $baz; &quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Declaring a variable with a postfix conditional is really confusing. If the conditional is false, its not clear if the variable will be false, undefined, undeclared, or what. It's much more straightforward to make variable declarations separately.</p>

<pre>    my $foo = $baz if $bar;          #not ok
    my $foo = $baz unless $bar;      #not ok
    our $foo = $baz for @list;       #not ok
    local $foo = $baz foreach @list; #not ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey R. Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
