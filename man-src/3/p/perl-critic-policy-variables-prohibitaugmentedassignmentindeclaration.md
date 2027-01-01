---
title: "Perl::Critic::Policy::Variables::ProhibitAugmentedAssignmentInDeclaration(3)"
name: "perl-critic-policy-variables-prohibitaugmentedassignmentindeclaration"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-prohibitaugmentedassignmentindeclaration/"
description: "Perl::Critic::Policy::Variables::ProhibitAugmentedAssignmentInDeclaration – Do not write \" my $foo .= 'bar'; \"."
---

<p>Perl::Critic::Policy::Variables::ProhibitAugmentedAssignmentInDeclaration – Do not write &quot; my $foo .= 'bar'; &quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Variable declarations that also do initialization with '=' are common. Perl also allows you to use operators like '.=', '+=', etc., but it it is more clear to not do so.</p>

<pre>    my $foo .= 'bar';              # same as my $foo = 'bar';
    our $foo *= 2;                 # same as our $foo = 0;
    my ( $foo, $bar ) += ( 1, 2 ); # same as my ( $foo, $bar ) = ( undef, 2 );
    local $Carp::CarpLevel += 1;   # same as local $Carp::CarpLevel = 1;
    state $foo += 2;               # adds 2 every time it's encountered
</pre>
<p>Such constructs are usually the result of botched cut-and-paste, and often are bugs. Some produce warnings.</p> <h2>CONFIGURATION</h2>
<p>There is an &quot;allow_our&quot; boolean option for this Policy. If set, augmented assignments are allowed when declaring &quot;our&quot; variables. Since &quot;our&quot; variables are globally accessible, some modules will want to allow users to initialize the variable prior to the module using the variable. Modules may also wish to use the same our variable in different scopes without declaring it at the outer scope.</p>
<p>With this option set, the following are flagged as indicated:</p>

<pre>    our $DEBUG //= 1;           # ok
</pre>
<p>This can be enabled in your <i>.perlcriticrc</i>:</p>

<pre>    [Perl::Critic::Policy::Variables::ProhibitAugmentedAssignmentInDeclaration]
    allow_our = 1
</pre> <h2>AUTHOR</h2>
<p>Mike O'Regan</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2023 Mike O'Regan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
