---
title: "Perl::Critic::Policy::CodeLayout::RequireConsistentNewlines(3)"
name: "perl-critic-policy-codelayout-requireconsistentnewlines"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-codelayout-requireconsistentnewlines/"
description: "Perl::Critic::Policy::CodeLayout::RequireConsistentNewlines – Use the same newline through the source."
---

<p>Perl::Critic::Policy::CodeLayout::RequireConsistentNewlines – Use the same newline through the source.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Source code files are divided into lines with line endings of &quot;\r&quot;, &quot;\n&quot; or &quot;\r\n&quot;. Mixing these different line endings causes problems in many text editors and, notably, Module::Signature and GnuPG.</p> <h2>CAVEAT</h2>
<p>This policy works outside of PPI because PPI automatically normalizes source code to local newline conventions. So, this will only work if we know the filename of the source code.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
