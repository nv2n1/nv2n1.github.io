---
title: "Perl::Critic::Policy::Variables::ProhibitUnusedVariables(3)"
name: "perl-critic-policy-variables-prohibitunusedvariables"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-prohibitunusedvariables/"
description: "Perl::Critic::Policy::Variables::ProhibitUnusedVariables – Don't ask for storage you don't need."
---

<p>Perl::Critic::Policy::Variables::ProhibitUnusedVariables – Don't ask for storage you don't need.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Unused variables clutter code and require the reader to do mental bookkeeping to figure out if the variable is actually used or not.</p>
<p>At present, this Policy is very limited in order to ensure that there aren't any false positives. Hopefully, this will become more sophisticated soon.</p>
<p>Right now, this only looks for simply declared, uninitialized lexical variables.</p>

<pre>    my $x;          # not ok, assuming no other appearances.
    my @y = ();     # ok, not handled yet.
    our $z;         # ok, global.
    local $w;       # ok, global.
</pre>
<p>This module is very dumb: it does no scoping detection, i.e. if the same variable name is used in two different locations, even if they aren't the same variable, this Policy won't complain.</p>
<p>Have to start somewhere.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2021 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
