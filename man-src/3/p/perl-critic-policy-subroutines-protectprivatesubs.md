---
title: "Perl::Critic::Policy::Subroutines::ProtectPrivateSubs(3)"
name: "perl-critic-policy-subroutines-protectprivatesubs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-subroutines-protectprivatesubs/"
description: "Perl::Critic::Policy::Subroutines::ProtectPrivateSubs – Prevent access to private subs in other packages."
---

<p>Perl::Critic::Policy::Subroutines::ProtectPrivateSubs – Prevent access to private subs in other packages.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>By convention Perl authors (like authors in many other languages) indicate private methods and variables by inserting a leading underscore before the identifier. This policy catches attempts to access private variables from outside the package itself.</p>
<p>The subroutines in the POSIX package which begin with an underscore (e.g. &quot;POSIX::_POSIX_ARG_MAX&quot;) are not flagged as errors by this policy.</p> <h2>CONFIGURATION</h2>
<p>You can define what a private subroutine name looks like by specifying a regular expression for the &quot;private_name_regex&quot; option in your <i>.perlcriticrc</i>:</p>

<pre>    [Subroutines::ProtectPrivateSubs]
    private_name_regex = _(?!_)\w+
</pre>
<p>The above example is a way of saying that subroutines that start with a double underscore are not considered to be private. (Perl::Critic, in its implementation, uses leading double underscores to indicate a distribution-private subroutine-- one that is allowed to be invoked by other Perl::Critic modules, but not by anything outside of Perl::Critic.)</p>
<p>You can configure additional subroutines to accept by specifying them in a space-delimited list to the &quot;allow&quot; option:</p>

<pre>    [Subroutines::ProtectPrivateSubs]
    allow = FOO::_bar FOO::_baz
</pre>
<p>These are added to the default list of exemptions from this policy. Allowing a subroutine also allows the corresponding method call. So &quot;FOO::_bar&quot; in the above example allows both FOO::_bar() and &quot;FOO-&gt;_bar()&quot;.</p> <h2>HISTORY</h2>
<p>This policy is inspired by a similar test in B::Lint.</p> <h2>BUGS</h2>
<p>Doesn't forbid &quot;$pkg-&gt;_foo()&quot; because it can't tell the difference between that and &quot;$self-&gt;_foo()&quot;.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::Variables::ProtectPrivateVars</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
