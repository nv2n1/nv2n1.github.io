---
title: "Perl::Critic::Policy::Variables::RequireLocalizedPunctuationVars(3)"
name: "perl-critic-policy-variables-requirelocalizedpunctuationvars"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-requirelocalizedpunctuationvars/"
description: "Perl::Critic::Policy::Variables::RequireLocalizedPunctuationVars – Magic variables should be assigned as \"local\"."
---

<p>Perl::Critic::Policy::Variables::RequireLocalizedPunctuationVars – Magic variables should be assigned as &quot;local&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Punctuation variables (and their English.pm equivalents) are global variables. Messing with globals is dangerous in a complex program as it can lead to very subtle and hard to fix bugs. If you must change a magic variable in a non-trivial program, do it in a local scope.</p>
<p>For example, to slurp a filehandle into a scalar, it's common to set the record separator to undef instead of a newline. If you choose to do this (instead of using Path::Tiny!) then be sure to localize the global and change it for as short a time as possible.</p>

<pre>    # BAD:
    $/ = undef;
    my $content = &lt;$fh&gt;;
    # BETTER:
    my $content;
    {
        local $/ = undef;
        $content = &lt;$fh&gt;;
    }
    # A popular idiom:
    my $content = do { local $/ = undef; &lt;$fh&gt; };
</pre>
<p>This policy also allows the use of &quot;my&quot;. Perl prevents using &quot;my&quot; with &quot;proper&quot; punctuation variables, but allows $a, @ARGV, the names declared by English, etc. This is not a good coding practice, however it is not the concern of this specific policy to complain about that.</p>
<p>There are exemptions for $_ and @_, and the English equivalent $ARG.</p> <h2>CONFIGURATION</h2>
<p>You can configure your own exemptions using the &quot;allow&quot; option:</p>

<pre>    [Variables::RequireLocalizedPunctuationVars]
    allow = @ARGV $ARGV
</pre>
<p>These are added to the default exemptions.</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Chris Dolan. Many rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
