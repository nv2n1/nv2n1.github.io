---
title: "Perl::Critic::Policy::Modules::RequireExplicitPackage(3)"
name: "perl-critic-policy-modules-requireexplicitpackage"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-modules-requireexplicitpackage/"
description: "Perl::Critic::Policy::Modules::RequireExplicitPackage – Always make the \"package\" explicit."
---

<p>Perl::Critic::Policy::Modules::RequireExplicitPackage – Always make the &quot;package&quot; explicit.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>In general, the first statement of any Perl module or library should be a &quot;package&quot; statement. Otherwise, all the code that comes before the &quot;package&quot; statement is getting executed in the caller's package, and you have no idea who that is. Good encapsulation and common decency require your module to keep its innards to itself.</p>
<p>There are some valid reasons for not having a &quot;package&quot; statement at all. But make sure you understand them before assuming that you should do it too.</p>
<p>One of those reasons is having a &quot;use VERSION&quot; line as the first line of your Perl file. It <i>declares</i> which version of the Perl language the following code is written. Because the effect is lexical, the previous remarks about the caller's package do not apply.</p>
<p>The maximum number of violations per document for this policy defaults to 1.</p> <h2>CONFIGURATION</h2>
<p>As for programs, most people understand that the default package is &quot;main&quot;, so this Policy doesn't apply to files that begin with a perl shebang. If you want to require an explicit &quot;package&quot; declaration in all files, including programs, then add the following to your <i>.perlcriticrc</i> file</p>

<pre>    [Modules::RequireExplicitPackage]
    exempt_scripts = 0
</pre>
<p>Some users may find it desirable to exempt the load of specific modules from this policy. For example, Perl does not support Unicode module names because of portability problems. Users who are not concerned about this and intend to use &quot;UTF-8&quot; module names will need to specify &quot;use utf8;&quot; before the package declaration. To do this, add the following to your <i>.perlcriticrc</i> file</p>

<pre>    [Modules::RequireExplicitPackage]
    allow_import_of = utf8
</pre>
<p>The &quot;allow_import_of&quot; configuration option takes multiple module names, separated by spaces.</p> <h2>IMPORTANT CHANGES</h2>
<p>This policy was formerly called &quot;ProhibitUnpackagedCode&quot; which sounded a bit odd. If you get lots of &quot;Cannot load policy module&quot; errors, then you probably need to change &quot;ProhibitUnpackagedCode&quot; to &quot;RequireExplicitPackage&quot; in your <i>.perlcriticrc</i> file.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
