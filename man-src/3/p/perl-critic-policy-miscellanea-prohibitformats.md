---
title: "Perl::Critic::Policy::Miscellanea::ProhibitFormats(3)"
name: "perl-critic-policy-miscellanea-prohibitformats"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-miscellanea-prohibitformats/"
description: "Perl::Critic::Policy::Miscellanea::ProhibitFormats – Do not use \"format\"."
---

<p>Perl::Critic::Policy::Miscellanea::ProhibitFormats – Do not use &quot;format&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Formats are one of the oldest features of Perl. Unfortunately, they suffer from several limitations. Formats are static and cannot be easily defined at run time. Also, formats depend on several obscure global variables.</p>
<p>For more modern reporting tools, consider using one of the template frameworks like Template or try the Perl6::Form module.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
