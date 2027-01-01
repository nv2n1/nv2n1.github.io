---
title: "Perl::Critic::Policy::ControlStructures::ProhibitCascadingIfElse(3)"
name: "perl-critic-policy-controlstructures-prohibitcascadingifelse"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-controlstructures-prohibitcascadingifelse/"
description: "Perl::Critic::Policy::ControlStructures::ProhibitCascadingIfElse – Don't write long \"if-elsif-elsif-elsif-elsif...else\" chains."
---

<p>Perl::Critic::Policy::ControlStructures::ProhibitCascadingIfElse – Don't write long &quot;if-elsif-elsif-elsif-elsif...else&quot; chains.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Long &quot;if-elsif&quot; chains are hard to digest, especially if they are longer than a single page or screen. If testing for equality, use a hash lookup instead.</p>

<pre>    if ($condition1) {         #ok
        $foo = 1;
    }
    elsif ($condition2) {      #ok
        $foo = 2;
    }
    elsif ($condition3) {      #ok
        $foo = 3;
    }
    elsif ($condition4) {      #too many!
        $foo = 4;
    }
    else {                     #ok
        $foo = $default;
    }
</pre> <h2>CONFIGURATION</h2>
<p>This policy can be configured with a maximum number of &quot;elsif&quot; alternatives to allow. The default is 2. This can be specified via a &quot;max_elsif&quot; item in the <i>.perlcriticrc</i> file:</p>

<pre>    [ControlStructures::ProhibitCascadingIfElse]
    max_elsif = 3
</pre> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2022 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
