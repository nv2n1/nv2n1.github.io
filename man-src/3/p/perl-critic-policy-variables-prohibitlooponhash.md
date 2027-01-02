---
title: "Perl::Critic::Policy::Variables::ProhibitLoopOnHash(3)"
name: "perl-critic-policy-variables-prohibitlooponhash"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-prohibitlooponhash/"
description: "Perl::Critic::Policy::Variables::ProhibitLoopOnHash – Don't write loops on hashes, only on keys and values of hashes"
---

<p>Perl::Critic::Policy::Variables::ProhibitLoopOnHash – Don't write loops on hashes, only on keys and values of hashes</p> <h2>VERSION</h2>
<p>version 0.009</p> <h2>DESCRIPTION</h2>
<p>When &quot;looping over hashes,&quot; we mean looping over hash keys or hash values. If you forgot to call &quot;keys&quot; or &quot;values&quot; you will accidentally loop over both.</p>

<pre>    foreach my $foo (%hash) {...}        # not ok
    action() for %hash;                  # not ok
    foreach my $foo ( keys %hash ) {...} # ok
    action() for values %hash;           # ok
</pre>
<p>An effort is made to detect expressions:</p>

<pre>    action() for %hash ? keys %hash : ();                             # ok
    action() for %{ $hash{'stuff'} } ? keys %{ $hash{'stuff'} } : (); # ok
</pre>
<p>(Granted, the second example there doesn't make much sense, but I have found a variation of it in real code.)</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Sawyer X, &quot;xsawyerx@cpan.org&quot;</p> <h2>THANKS</h2>
<p>Thank you to Ruud H.G. Van Tol.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p> <h2>AUTHOR</h2>
<p>Sawyer X</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2026 by Sawyer X.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
