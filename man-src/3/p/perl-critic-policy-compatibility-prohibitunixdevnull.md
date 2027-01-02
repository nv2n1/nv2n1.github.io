---
title: "Perl::Critic::Policy::Compatibility::ProhibitUnixDevNull(3)"
name: "perl-critic-policy-compatibility-prohibitunixdevnull"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-compatibility-prohibitunixdevnull/"
description: "Perl::Critic::Policy::Compatibility::ProhibitUnixDevNull – don't use explicit /dev/null"
---

<p>Perl::Critic::Policy::Compatibility::ProhibitUnixDevNull – don't use explicit /dev/null</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It ask you to not to use filename</p>

<p><i>/dev/null</i></p>
<p>explicitly, but instead &quot;File::Spec-&gt;devnull()&quot; for maximum portability across operating systems.</p>
<p>This policy is under the &quot;maintenance&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic) on the basis that even if you're on a Unix system now you never know where your code might travel in the future.</p>
<p>devnull() is new in &quot;File::Spec&quot; version 0.8, so you should require that version (it's included in Perl 5.6.0 and up).</p>
<p>The checks for <i>/dev/null</i> are unsophisticated. A violation is reported for any string &quot;/dev/null&quot;, possibly with an &quot;open&quot; style mode part, and any &quot;qw&quot; containing &quot;/dev/null&quot;.</p>

<pre>    open my $fh, '&lt; /dev/null';                    # bad
    do_something (&quot;/dev/null&quot;);                    # bad
    foreach my $file (qw(/dev/null /etc/passwd))   # bad
</pre>
<p>String comparisons are allowed because they're not uses of <i>/dev/null</i> as such but likely some sort of cross-platform check.</p>

<pre>    if ($f eq '/dev/null') { ... }                 # ok
    return ($f ne '&gt;/dev/null');                   # ok
</pre>
<p><i>/dev/null</i> as just part of a string is allowed, including things like backticks and &quot;system&quot;.</p>

<pre>    print &quot;Flames to /dev/null please\n&quot;           # ok
    system ('rmdir /foo/bar &gt;/dev/null 2&gt;&amp;1');     # ok
    $hi = `echo hi &lt;/dev/null`;                    # ok
</pre>
<p>Whether <i>/dev/null</i> is a good idea in such command strings depends what sort of shell you reach with that command and how much of Unix it might emulate on a non-Unix system.</p> <h3>Disabling</h3>
<p>If you only ever use a system with <i>/dev/null</i> or if everything else you write is hopelessly wedded to Unix anyway then you can disable &quot;ProhibitUnixDevNull&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Compatibility::ProhibitUnixDevNull]
</pre> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, File::Spec</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
