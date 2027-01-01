---
title: "Perl::Critic::Policy::NamingConventions::ProhibitAmbiguousNames(3)"
name: "perl-critic-policy-namingconventions-prohibitambiguousnames"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-namingconventions-prohibitambiguousnames/"
description: "Perl::Critic::Policy::NamingConventions::ProhibitAmbiguousNames – Don't use vague variable or subroutine names like 'last' or 'record'."
---

<p>Perl::Critic::Policy::NamingConventions::ProhibitAmbiguousNames – Don't use vague variable or subroutine names like 'last' or 'record'.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway lists a collection of English words which are highly ambiguous as variable or subroutine names. For example, $last can mean previous or final.</p>
<p>This policy tests against a list of ambiguous words for variable names.</p> <h2>CONFIGURATION</h2>
<p>The default list of forbidden words is:</p>

<pre>    abstract bases close contract last left no record right second set
</pre>
<p>This list can be changed by giving a value for &quot;forbid&quot; of a series of forbidden words separated by spaces.</p>
<p>For example, if you decide that &quot;bases&quot; is an OK name for variables (e.g. in bioinformatics), then put something like the following in &quot;$HOME/.perlcriticrc&quot;:</p>

<pre>    [NamingConventions::ProhibitAmbiguousNames]
    forbid = last set left right no abstract contract record second close
</pre> <h2>BUGS</h2>
<p>Currently this policy checks the entire variable and subroutine name, not parts of the name. For example, it catches $last but not $last_record. Hopefully future versions will catch both cases.</p>
<p>Some variable statements will be false positives if they have assignments where the right hand side uses forbidden names. For example, in this case the &quot;last&quot; incorrectly triggers a violation.</p>

<pre>    my $previous_record = $Foo::last;
</pre> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
