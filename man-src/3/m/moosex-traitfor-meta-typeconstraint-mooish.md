---
title: "MooseX::TraitFor::Meta::TypeConstraint::Mooish(3)"
name: "moosex-traitfor-meta-typeconstraint-mooish"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-traitfor-meta-typeconstraint-mooish/"
description: "MooseX::TraitFor::Meta::TypeConstraint::Mooish – Handle Moo-style constraints"
---

<p>MooseX::TraitFor::Meta::TypeConstraint::Mooish – Handle Moo-style constraints</p> <h2>VERSION</h2>
<p>This document describes version 0.001 of MooseX::TraitFor::Meta::TypeConstraint::Mooish - released March 12, 2015 as part of MooseX-Meta-TypeConstraint-Mooish.</p> <h2>SYNOPSIS</h2>
<p>This trait implements the functionality described in MooseX::Meta::TypeConstraint::Mooish, and you, dear reader, are encouraged to read about it over there. Here we simply document the nuts and bolts.</p><h2>DESCRIPTION</h2>
<pre>    # determining where this goes is left as an exercise for the reader
    with 'MooseX::TraitFor::Meta::TypeConstraint::Mooish';
</pre> <h2>ATTRIBUTES</h2> <h3>original_constraint</h3>
<p>The original constraint CodeRef is stashed away here.</p> <h3>mooish</h3>
<p>If true, the constraint should be considered written in the style of Moo constraints; that is, if an exception is thrown the constraint is considered to have failed; otherwise it passes. Return values are ignored.</p>
<p>Default is true.</p> <h2>METHODS</h2> <h3><b>original_constraint()</b></h3>
<p>Reader for the &quot;original_constraint&quot; attribute; returns the original constraint as passed to <b>new()</b>.</p> <h3><b>has_original_constraint()</b></h3>
<p>Predicate for the &quot;original_constraint&quot; attribute.</p> <h3><b>mooish()</b></h3>
<p>Reader for the &quot;mooish&quot; attribute.</p> <h3>compile_type_constraint</h3>
<p>If &quot;mooish&quot; is true, we wrap the &quot;original_constraint&quot; in a sub that translates Moo behaviors (die on fail; otherwise success) to Moose::Meta::TypeConstraint expectations (false on fail; true on success).</p>
<p>We stash the original constraint in &quot;original_constraint&quot; (surprise!), and set the constraint attribute to the wrapped constraint.</p> <h3>create_child_type</h3>
<p>Subtypes created here are not mooish, unless an explicit &quot;mooish =&quot; 1&gt; is passed.</p> <h2>SEE ALSO</h2>
<p>Please see those modules/websites for more information related to this module.</p>
<ul> <li>MooseX::Meta::TypeConstraint::Mooish</li> <li>MooseX::Meta::TypeConstraint::Mooish</li>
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
