---
title: "Perl::Critic::Policy::Compatibility::PodMinimumVersion(3)"
name: "perl-critic-policy-compatibility-podminimumversion"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-compatibility-podminimumversion/"
description: "Perl::Critic::Policy::Compatibility::PodMinimumVersion – check Perl version declared against POD features used"
---

<p>Perl::Critic::Policy::Compatibility::PodMinimumVersion – check Perl version declared against POD features used</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It checks that the POD features you use don't exceed your target Perl version as indicated by &quot;use 5.008&quot; etc.</p>

<pre>    use 5.005;
    =pod
    C&lt;&lt; something &gt;&gt;    # bad, double angles needs 5.006
</pre>
<p>POD doesn't affect how the code runs, so this policy is low severity, and under the &quot;compatibility&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>See &quot;Pod::MinimumVersion&quot; for the POD version checks applied. The key idea is for example when targeting Perl 5.005 you avoid things like double-angles &quot;C&lt;&lt; &gt;&gt;&quot;, since &quot;pod2man&quot; in 5.005 didn't support them. It may be possible to get newer versions of the POD translators from CPAN, but whether they run on an older Perl and whether you want to require that of users is another matter.</p>
<p>Adding the sort of &quot;use 5.006&quot; etc to declare a target Perl can be a bit tedious. The config option below lets you set a base version you use. As always if you don't care at all about this sort of thing you can disable the policy from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Compatibility::PodMinimumVersion]
</pre> <h3>&quot;RequirePodLinksIncludeText&quot; Policy</h3>
<p>The &quot;Documentation::RequirePodLinksIncludeText&quot; policy asks you to use the &quot;L&lt;target|display&gt;&quot; style always. That feature is new in Perl 5.005 and will be reported by &quot;PodMinimumVersion&quot; unless you've got use 5.005 or higher or set &quot;above_version&quot; below.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>&quot;above_version&quot; (version string, default none)</dt> 
<dd>Report only things about Perl versions above this. The string is anything the &quot;version.pm&quot; module understands. For example if you always use Perl 5.6 or higher then set  <pre>    [Compatibility::PodMinimumVersion]
    above_version = 5.006
    </pre> <p>The effect is that all POD features up to and including Perl 5.6 are allowed, only things above that will be reported (and still only those exceeding any &quot;use 5.xxx&quot; in the file).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Pod::MinimumVersion, Perl::Critic</p>
<p>Perl::Critic::Policy::Documentation::RequirePodLinksIncludeText, Perl::Critic::Policy::Compatibility::PerlMinimumVersionAndWhy, Perl::Critic::Policy::Modules::PerlMinimumVersion</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
