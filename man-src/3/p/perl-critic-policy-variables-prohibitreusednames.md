---
title: "Perl::Critic::Policy::Variables::ProhibitReusedNames(3)"
name: "perl-critic-policy-variables-prohibitreusednames"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-prohibitreusednames/"
description: "Perl::Critic::Policy::Variables::ProhibitReusedNames – Do not reuse a variable name in a lexical scope"
---

<p>Perl::Critic::Policy::Variables::ProhibitReusedNames – Do not reuse a variable name in a lexical scope</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>It's really hard on future maintenance programmers if you reuse a variable name in a lexical scope. The programmer is at risk of confusing which variable is which. And, worse, the programmer could accidentally remove the inner declaration, thus silently changing the meaning of the inner code to use the outer variable.</p>

<pre>    my $x = 1;
    for my $i (0 .. 10) {
        my $x = $i+1;  # not OK, &quot;$x&quot; reused
    }
</pre>
<p>With &quot;use warnings&quot; in effect, Perl will warn you if you reuse a variable name at the same scope level but not within nested scopes. Like so:</p>

<pre>    % perl -we 'my $x; my $x'
    &quot;my&quot; variable $x masks earlier declaration in same scope at -e line 1.
</pre>
<p>This policy takes that warning to a stricter level.</p> <h2>CAVEATS</h2> <h3>Crossing subroutines</h3>
<p>This policy looks across subroutine boundaries. So, the following may be a false positive for you:</p>

<pre>    sub make_accessor {
        my ($self, $fieldname) = @_;
        return sub {
            my ($self) = @_;  # false positive, $self declared as reused
            return $self-&gt;{$fieldname};
        }
    }
</pre>
<p>This is intentional, though, because it catches bugs like this:</p>

<pre>    my $debug_mode = 0;
    sub set_debug {
        my $debug_mode = 1;  # accidental redeclaration
    }
</pre>
<p>I've done this myself several times -- it's a strong habit to put that &quot;my&quot; in front of variables at the start of subroutines.</p> <h3>Performance</h3>
<p>The current implementation walks the tree over and over. For a big file, this can be a huge time sink. I'm considering rewriting to search the document just once for variable declarations and cache the tree walking on that single analysis.</p> <h2>CONFIGURATION</h2>
<p>This policy has a single option, &quot;allow&quot;, which is a list of names to never count as duplicates. It defaults to containing $self and $class. You add to this by adding something like this to your <i>.perlcriticrc</i>:</p>

<pre>    [Variables::ProhibitReusedNames]
    allow = $self $class @blah
</pre> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p>
<p>This policy is inspired by &lt;http://use.perl.org/~jdavidb/journal/37548&gt;. Java does not allow you to reuse variable names declared in outer scopes, which I think is a nice feature.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2021 Chris Dolan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
