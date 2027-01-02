---
title: "Perl::Critic::Policy::Community::PreferredAlternatives(3)"
name: "perl-critic-policy-community-preferredalternatives"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-preferredalternatives/"
description: "Perl::Critic::Policy::Community::PreferredAlternatives – Various modules with preferred alternatives"
---

<p>Perl::Critic::Policy::Community::PreferredAlternatives – Various modules with preferred alternatives</p> <h2>DESCRIPTION</h2>
<p>Various modules have alternatives that are preferred by some subsets of the community, for various reasons which may include: buggy behavior, cruft, performance problems, maintainer issues, or simply better modern replacements. This is a low severity complement to Perl::Critic::Policy::Community::DiscouragedModules.</p> <h2>MODULES</h2> <h3>Getopt::Std</h3>
<p>Getopt::Std was the original very simplistic command-line option processing module. It is now obsoleted by the much more complete solution Getopt::Long, which also supports short options, and is wrapped by modules such as Getopt::Long::Descriptive and Getopt::Long::Modern for simpler usage.</p> <h3>JSON</h3>
<p>JSON.pm is old and full of slow logic. Use JSON::MaybeXS instead, it is a drop-in replacement in most cases.</p> <h3>List::MoreUtils</h3>
<p>List::MoreUtils is a far more complex distribution than it needs to be. Use List::SomeUtils instead, or see List::Util or List::UtilsBy for alternatives.</p> <h3>Mouse</h3>
<p>Mouse was created to be a faster version of Moose, a niche that has since been better filled by Moo. Use Moo instead.</p> <h3>Readonly</h3>
<p>Readonly.pm is buggy and slow. Use Const::Fast or ReadonlyX instead, or the core pragma constant.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>Occasionally you may find yourself needing to use one of these non-preferred modules, and do not want the warnings. You can do so by putting something like the following in a <i>.perlcriticrc</i> file like this:</p>

<pre>    [Community::PreferredAlternatives]
    allowed_modules = Getopt::Std JSON
</pre>
<p>The same option is offered for Perl::Critic::Policy::Community::DiscouragedModules.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
