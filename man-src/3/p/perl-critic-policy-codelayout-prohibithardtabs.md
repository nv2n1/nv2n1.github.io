---
title: "Perl::Critic::Policy::CodeLayout::ProhibitHardTabs(3)"
name: "perl-critic-policy-codelayout-prohibithardtabs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-codelayout-prohibithardtabs/"
description: "Perl::Critic::Policy::CodeLayout::ProhibitHardTabs – Use spaces instead of tabs."
---

<p>Perl::Critic::Policy::CodeLayout::ProhibitHardTabs – Use spaces instead of tabs.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Putting hard tabs in your source code (or POD) is one of the worst things you can do to your co-workers and colleagues, especially if those tabs are anywhere other than a leading position. Because various applications and devices represent tabs differently, they can cause you code to look vastly different to other people. Any decent editor can be configured to expand tabs into spaces. Perl::Tidy also does this for you.</p>
<p>This Policy catches all tabs in your source code, including POD, quotes, and HEREDOCs. The contents of the &quot;__DATA__&quot; section are not examined.</p> <h2>CONFIGURATION</h2>
<p>Hard tabs in a string are always forbidden (use &quot;\t&quot; instead). But hard tabs in a leading position are allowed when they are used to indent code statements, qw() word lists, and regular expressions with the &quot;/x&quot; modifier. However, if you want to forbid all tabs everywhere, then add this to your <i>.perlcriticrc</i> file:</p>

<pre>    [CodeLayout::ProhibitHardTabs]
    allow_leading_tabs = 0
</pre> <h2>NOTES</h2>
<p>Beware that Perl::Critic may report the location of the string that contains the tab, not the actual location of the tab, so you may need to do some hunting. I'll try and fix this in the future.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
