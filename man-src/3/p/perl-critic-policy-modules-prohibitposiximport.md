---
title: "Perl::Critic::Policy::Modules::ProhibitPOSIXimport(3)"
name: "perl-critic-policy-modules-prohibitposiximport"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-modules-prohibitposiximport/"
description: "Perl::Critic::Policy::Modules::ProhibitPOSIXimport – don't import the whole of POSIX into a module"
---

<p>Perl::Critic::Policy::Modules::ProhibitPOSIXimport – don't import the whole of POSIX into a module</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you not to &quot;use POSIX&quot; with an import of all the symbols from that module if you're only using a few things.</p>

<pre>    package Foo;
    use POSIX;    # bad
</pre>
<p>The aim is to save some memory, and maybe run a bit faster. A full &quot;POSIX&quot; import adds about 550 symbols to your module and that's about 30 to 40 kbytes in Perl 5.10 on a 32-bit system, or about 115 kbytes in Perl 5.8. If lots of modules do this then it adds up.</p>
<p>As noted in the &quot;POSIX&quot; module docs, the way it exports everything by default is an historical accident, not something to encourage.</p> <h3>Allowed Forms</h3>
<p>A full import is allowed in &quot;package main&quot;, which is the top-level of a script etc, since in a script you want convenience rather than a bit of memory, at least initially.</p>

<pre>    #!/usr/bin/perl
    use POSIX;        # ok
</pre>
<p>An import of no symbols is allowed and you then add a &quot;POSIX::&quot; qualifier to each call or constant. Qualifiers like this can make it clear where the function is coming from.</p>

<pre>    package Foo;
    use POSIX (); # ok
    my $fd = POSIX::dup(0);
    if ($! == POSIX::ENOENT())
</pre>
<p>An import of an explicit set of functions and constants is allowed. This allows short names without the memory penalty of a full import. However it can be error-prone to update the imports with what you actually use (see &quot;ProhibitCallsToUndeclaredSubs&quot; for some checking).</p>

<pre>    package Foo;
    use POSIX qw(dup ENOENT); # ok
    ...
    my $fd = dup(0);
</pre>
<p>A full import is allowed in a module if there's 15 or more calls to &quot;POSIX&quot; module functions. This rule might change or be configurable in the future, but the intention is that a module making heavy use of &quot;POSIX&quot; shouldn't be burdened by a &quot;POSIX::&quot; on every call or by maintaining a list of explicit imports.</p>

<pre>    package Foo;
    use POSIX;         # ok
    ...
    tzset(); dup(1)... # 15 or more calls to POSIX stuff
</pre> <h3>Disabling</h3>
<p>If you don't care this sort of thing you can always disable &quot;ProhibitPOSIXimport&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Modules::ProhibitPOSIXimport]
</pre> <h2>SEE ALSO</h2>
<p>POSIX, Perl::Critic::Pulp, Perl::Critic, Perl::Critic::Policy::Subroutines::ProhibitCallsToUndeclaredSubs</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
