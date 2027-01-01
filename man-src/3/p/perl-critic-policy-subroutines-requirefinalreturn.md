---
title: "Perl::Critic::Policy::Subroutines::RequireFinalReturn(3)"
name: "perl-critic-policy-subroutines-requirefinalreturn"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-subroutines-requirefinalreturn/"
description: "Perl::Critic::Policy::Subroutines::RequireFinalReturn – End every path through a subroutine with an explicit \"return\" statement."
---

<p>Perl::Critic::Policy::Subroutines::RequireFinalReturn – End every path through a subroutine with an explicit &quot;return&quot; statement.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Require all subroutines to terminate explicitly with one of the following: &quot;return&quot;, &quot;carp&quot;, &quot;croak&quot;, &quot;die&quot;, &quot;exec&quot;, &quot;exit&quot;, &quot;goto&quot;, or &quot;throw&quot;.</p>
<p>Subroutines without explicit return statements at their ends can be confusing. It can be challenging to deduce what the return value will be.</p>
<p>Furthermore, if the programmer did not mean for there to be a significant return value, and omits a return statement, some of the subroutine's inner data can leak to the outside. Consider this case:</p>

<pre>    package Password;
    # every time the user guesses the password wrong, its value
    # is rotated by one character
    my $password;
    sub set_password {
        $password = shift;
    }
    sub check_password {
        my $guess = shift;
        if ($guess eq $password) {
            unlock_secrets();
        } else {
            $password = (substr $password, 1).(substr $password, 0, 1);
        }
    }
    1;
</pre>
<p>In this case, the last statement in <b>check_password()</b> is the assignment. The result of that assignment is the implicit return value, so a wrong guess returns the right password! Adding a &quot;return;&quot; at the end of that subroutine solves the problem.</p>
<p>The only exception allowed is an empty subroutine.</p>
<p>Be careful when fixing problems identified by this Policy; don't blindly put a &quot;return;&quot; statement at the end of every subroutine.</p> <h2>CONFIGURATION</h2>
<p>If you've created your own terminal functions that behave like &quot;die&quot; or &quot;exit&quot;, then you can configure Perl::Critic to recognize those functions as well. Just put something like this in your <i>.perlcriticrc</i>:</p>

<pre>    [Subroutines::RequireFinalReturn]
    terminal_funcs = quit abort bailout
</pre>
<p>If you've created your own terminal methods, then you can configure Perl::Critic to recognize those methods as well, but the class won't be considered. For example if you define throw_exception as terminal, then any method of that name will be terminal, regardless of class. Just put something like this in your <i>.perlcriticrc</i>:</p>

<pre>    [Subroutines::RequireFinalReturn]
    terminal_methods = throw_exception
</pre> <h2>BUGS</h2>
<p>We do not look for returns inside ternary operators. That construction is too complicated to analyze right now. Besides, a better form is the return outside of the ternary like this: &quot;return foo ? 1 : bar ? 2 : 3&quot;</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
