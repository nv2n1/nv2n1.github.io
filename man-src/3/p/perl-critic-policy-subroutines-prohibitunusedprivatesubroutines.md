---
title: "Perl::Critic::Policy::Subroutines::ProhibitUnusedPrivateSubroutines(3)"
name: "perl-critic-policy-subroutines-prohibitunusedprivatesubroutines"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-subroutines-prohibitunusedprivatesubroutines/"
description: "Perl::Critic::Policy::Subroutines::ProhibitUnusedPrivateSubroutines – Prevent unused private subroutines."
---

<p>Perl::Critic::Policy::Subroutines::ProhibitUnusedPrivateSubroutines – Prevent unused private subroutines.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>By convention Perl authors (like authors in many other languages) indicate private methods and variables by inserting a leading underscore before the identifier. This policy catches such subroutines which are not used in the file which declares them.</p>
<p>This module defines a 'use' of a subroutine as a subroutine or method call to it (other than from inside the subroutine itself), a reference to it (i.e. &quot;my $foo = \&amp;_foo&quot;), a &quot;goto&quot; to it outside the subroutine itself (i.e. &quot;goto &amp;_foo&quot;), or the use of the subroutine's name as an even-numbered argument to &quot;use overload&quot;.</p> <h2>CONFIGURATION</h2>
<p>You can define what a private subroutine name looks like by specifying a regular expression for the &quot;private_name_regex&quot; option in your <i>.perlcriticrc</i>:</p>

<pre>    [Subroutines::ProhibitUnusedPrivateSubroutines]
    private_name_regex = _(?!_)\w+
</pre>
<p>The above example is a way of saying that subroutines that start with a double underscore are not considered to be private. (Perl::Critic, in its implementation, uses leading double underscores to indicate a distribution-private subroutine -- one that is allowed to be invoked by other Perl::Critic modules, but not by anything outside of Perl::Critic.)</p>
<p>You can configure additional subroutines to accept by specifying them in a space-delimited list to the &quot;allow&quot; option:</p>

<pre>    [Subroutines::ProhibitUnusedPrivateSubroutines]
    allow = _bar _baz
</pre>
<p>These are added to the default list of exemptions from this policy. So the above allows &quot;sub _bar {}&quot; and &quot;sub _baz {}&quot;, even if they are not referred to in the module that defines them.</p>
<p>You can allow a whole class or subroutine names by defining a regular expression that matches allowed names.</p>

<pre>    [Subroutines::ProhibitUnusedPrivateSubroutines]
    allow_name_regex = _build_\w+
</pre>
<p>You can configure this policy not to check private subroutines declared in a file that uses one or more particular named modules. This allows you to, for example, exclude unused private subroutine checking in classes that are roles.</p>

<pre>    [Subroutines::ProhibitUnusedPrivateSubroutines]
    skip_when_using = Moose::Role Moo::Role Role::Tiny
</pre> <h2>HISTORY</h2>
<p>This policy is derived from Perl::Critic::Policy::Subroutines::ProtectPrivateSubs, which looks at the other side of the problem.</p> <h2>BUGS</h2>
<p>Does not forbid &quot;sub Foo::_foo{}&quot; because it does not know (and can not assume) what is in the &quot;Foo&quot; package.</p>
<p>Does not respect the scope caused by multiple packages in the same file. For example a file:</p>

<pre>    package Foo;
    sub _is_private { print &quot;A private sub!&quot;; }
    package Bar;
    _is_private();
</pre>
<p>Will not trigger a violation even though &quot;Foo::_is_private&quot; is not called. Similarly, &quot;skip_when_using&quot; currently works on a <i>file</i> level, not on a <i>package scope</i> level.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::Subroutines::ProtectPrivateSubs.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009-2021 Thomas R. Wyant, III.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
