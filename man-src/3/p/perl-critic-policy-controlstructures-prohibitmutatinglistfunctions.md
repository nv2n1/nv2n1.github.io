---
title: "Perl::Critic::Policy::ControlStructures::ProhibitMutatingListFunctions(3)"
name: "perl-critic-policy-controlstructures-prohibitmutatinglistfunctions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-controlstructures-prohibitmutatinglistfunctions/"
description: "Perl::Critic::Policy::ControlStructures::ProhibitMutatingListFunctions – Don't modify \"$_\" in list functions."
---

<p>Perl::Critic::Policy::ControlStructures::ProhibitMutatingListFunctions – Don't modify &quot;$_&quot; in list functions.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>&quot;map&quot;, &quot;grep&quot; and other list operators are intended to transform arrays into other arrays by applying code to the array elements one by one. For speed, the elements are referenced via a $_ alias rather than copying them. As a consequence, if the code block of the &quot;map&quot; or &quot;grep&quot; modify $_ in any way, then it is actually modifying the source array. This IS technically allowed, but those side effects can be quite surprising, especially when the array being passed is @_ or perhaps values(%ENV)! Instead authors should restrict in-place array modification to &quot;for(@array) { ... }&quot; constructs instead, or use List::SomeUtils:apply() or List::MoreUtils::apply().</p> <h2>CONFIGURATION</h2>
<p>By default, this policy applies to the following list functions:</p>

<pre>    map grep
    List::Util qw(first)
    List::MoreUtils qw(any all none notall true false firstidx
                       first_index lastidx last_index insert_after
                       insert_after_string)
    List::SomeUtils qw(any all none notall true false firstidx
                       first_index lastidx last_index insert_after
                       insert_after_string)
</pre>
<p>This list can be overridden the <i>.perlcriticrc</i> file like this:</p>

<pre>    [ControlStructures::ProhibitMutatingListFunctions]
    list_funcs = map grep List::Util::first
</pre>
<p>Or, one can just append to the list like so:</p>

<pre>    [ControlStructures::ProhibitMutatingListFunctions]
    add_list_funcs = Foo::Bar::listmunge
</pre> <h2>LIMITATIONS</h2>
<p>This policy deliberately does not apply to &quot;for (@array) { ... }&quot; or List::MoreUtils::apply() List::SomeUtils::apply().</p>
<p>Currently, the policy only detects explicit external module usage like this:</p>

<pre>    my @out = List::MoreUtils::any {s/^foo//} @in;
    my @out = List::SomeUtils::any {s/^foo//} @in;
</pre>
<p>and not like this:</p>

<pre>    use List::MoreUtils qw(any);
    my @out = any {s/^foo//} @in;
    use List::SomeUtils qw(any);
    my @out = any {s/^foo//} @in;
</pre>
<p>This policy looks only for modifications of $_. Other naughtiness could include modifying $a and $b in &quot;sort&quot; and the like. That's beyond the scope of this policy.</p> <h2>SEE ALSO</h2>
<p>There is discussion of this policy at &lt;http://perlmonks.org/index.pl?node_id=743445&gt;.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p>
<p>Michael Wolf &lt;MichaelRWolf@att.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2021 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
