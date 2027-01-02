---
title: "MooseX::Meta::TypeConstraint::Mooish(3)"
name: "moosex-meta-typeconstraint-mooish"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-meta-typeconstraint-mooish/"
description: "MooseX::Meta::TypeConstraint::Mooish – Translate Moo-style constraints to Moose-style"
---

<p>MooseX::Meta::TypeConstraint::Mooish – Translate Moo-style constraints to Moose-style</p> <h2>VERSION</h2>
<p>This document describes version 0.001 of MooseX::Meta::TypeConstraint::Mooish - released March 12, 2015 as part of MooseX-Meta-TypeConstraint-Mooish.</p> <h2>SYNOPSIS</h2>
<pre><code>    # easiest is via AttributeShortcuts
    use MooseX::AttributeShortcuts 0.028;
    has foo =&gt; (
        is  =&gt; 'rw',
        isa =&gt; sub { die unless $_[0] == 5 },
    );
    # or, the hard way
    use MooseX::Meta::TypeConstraint::Mooish;
    has foo =&gt; (
        is  =&gt; 'rw',
        isa =&gt; MooseX::Meta::TypeConstraint::Mooish-&gt;new(
            constraint =&gt; sub { die unless $_[0] == 5 },
        ),
    );</code></pre><h2>DESCRIPTION</h2>
<p>Moose type constraints are expected to return true if the value passes the constraint, and false otherwise; Moo &quot;constraints&quot;, on the other hand, die if validation fails.</p>
<p>This metaclass allows for Moo-style constraints; it will wrap them and translate their Moo into a dialect Moose understands.</p>
<p>Note that this is largely to enable functionality in MooseX::AttributeShortcuts; the easiest way use this metaclass is by using that package. Also, as it's not inconceivable that this functionality may be desired in other constraint metaclasses, the bulk of this metaclass' functionality is implemented as a trait.</p> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<ul> <li>MooseX::AttributeShortcuts</li> <li>MooseX::TraitFor::Meta::TypeConstraint::Mooish</li>
</ul> <h2>SOURCE</h2>
<p>The development version is on github at &lt;http://https://github.com/RsrchBoy/moosex-meta-typeconstraint-mooish&gt; and may be cloned from &lt;git://https://github.com/RsrchBoy/moosex-meta-typeconstraint-mooish.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/RsrchBoy/moosex-meta-typeconstraint-mooish/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</p> <h3>I'm a material boy in a material world</h3>
<p>Please note <b>I do not expect to be gittip'ed or flattr'ed for this work</b>, rather <b>it is simply a very pleasant surprise</b>. I largely create and release works like this because I need them or I find it enjoyable; however, don't let that stop you if you feel like it ;)</p>
<p>Flattr this &lt;https://flattr.com/submit/auto?user_id=RsrchBoy&amp;url=https%3A%2F%2Fgithub.com%2FRsrchBoy%2Fmoosex-meta-typeconstraint-mooish&amp;title=RsrchBoy's%20CPAN%20MooseX-Meta-TypeConstraint-Mooish&amp;tags=%22RsrchBoy's%20MooseX-Meta-TypeConstraint-Mooish%20in%20the%20CPAN%22&gt;, gittip me &lt;https://www.gittip.com/RsrchBoy/&gt;, or indulge my Amazon Wishlist &lt;http://bit.ly/rsrchboys-wishlist&gt;... If you so desire.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Chris Weyl.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
