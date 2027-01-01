---
title: "Perl::Critic::Policy::Variables::RequireLexicalLoopIterators(3)"
name: "perl-critic-policy-variables-requirelexicalloopiterators"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-requirelexicalloopiterators/"
description: "Perl::Critic::Policy::Variables::RequireLexicalLoopIterators – Write \"for my $element (@list) {...}\" instead of \"for $element (@list) {...}\"."
---

<p>Perl::Critic::Policy::Variables::RequireLexicalLoopIterators – Write &quot;for my $element (@list) {...}&quot; instead of &quot;for $element (@list) {...}&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>This policy asks you to use &quot;my&quot;-style lexical loop iterator variables:</p>

<pre>    foreach my $zed (...) {
        ...
    }
</pre>
<p>Unless you use &quot;my&quot;, &quot;for&quot;/&quot;foreach&quot; loops use a global variable with its value &quot;local&quot; to the block. In other words,</p>

<pre>    foreach $zed (...) {
        ...
    }
</pre>
<p>is more-or-less equivalent to</p>

<pre>    {
        local $zed
        foreach $zed (...) {
            ...
        }
    }
</pre>
<p>This may not seem like a big deal until you see code like</p>

<pre>    my $bicycle;
    for $bicycle (@things_attached_to_the_bike_rack) {
        if (
                $bicycle-&gt;is_red()
            and $bicycle-&gt;has_baseball_card_in_spokes()
            and $bicycle-&gt;has_bent_kickstand()
        ) {
            $bicycle-&gt;remove_lock();
            last;
        }
    }
    if ( $bicycle and $bicycle-&gt;is_unlocked() ) {
        ride_home($bicycle);
    }
</pre>
<p>which is not going to allow you to arrive in time for dinner with your family because the $bicycle outside the loop is not changed by the loop. You may have unlocked your bicycle, but you can't remember which one it was.</p>
<p>Lexical loop variables were introduced in Perl 5.004. This policy does not report violations on code which explicitly specifies an earlier version of Perl (e.g. &quot;require 5.002;&quot;).</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>&quot;Foreach Loops&quot; in perlsyn</p>
<p>&quot;<b>my()</b> in Control Structures&quot; in perl5004delta</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
