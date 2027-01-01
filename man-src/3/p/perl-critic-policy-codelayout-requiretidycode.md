---
title: "Perl::Critic::Policy::CodeLayout::RequireTidyCode(3)"
name: "perl-critic-policy-codelayout-requiretidycode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-codelayout-requiretidycode/"
description: "Perl::Critic::Policy::CodeLayout::RequireTidyCode – Must run code through perltidy."
---

<p>Perl::Critic::Policy::CodeLayout::RequireTidyCode – Must run code through perltidy.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway does make specific recommendations for whitespace and curly-braces in your code, but the most important thing is to adopt a consistent layout, regardless of the specifics. And the easiest way to do that is to use Perl::Tidy. This policy will complain if your code hasn't been run through Perl::Tidy.</p> <h2>CONFIGURATION</h2>
<p>This policy can be configured to tell Perl::Tidy to use a particular <i>perltidyrc</i> file or no configuration at all. By default, Perl::Tidy is told to look in its default location for configuration. Perl::Critic can be told to tell Perl::Tidy to use a specific configuration file by putting an entry in a <i>.perlcriticrc</i> file like this:</p>

<pre>    [CodeLayout::RequireTidyCode]
    perltidyrc = /usr/share/perltidy.conf
</pre>
<p>As a special case, setting &quot;perltidyrc&quot; to the empty string tells Perl::Tidy not to load any configuration file at all and just use Perl::Tidy's own default style.</p>

<pre>    [CodeLayout::RequireTidyCode]
    perltidyrc =
</pre> <h2>SEE ALSO</h2>
<p>Perl::Tidy</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
