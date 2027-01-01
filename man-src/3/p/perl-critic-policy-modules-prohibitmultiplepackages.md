---
title: "Perl::Critic::Policy::Modules::ProhibitMultiplePackages(3)"
name: "perl-critic-policy-modules-prohibitmultiplepackages"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-modules-prohibitmultiplepackages/"
description: "Perl::Critic::Policy::Modules::ProhibitMultiplePackages – Put packages (especially subclasses) in separate files."
---

<p>Perl::Critic::Policy::Modules::ProhibitMultiplePackages – Put packages (especially subclasses) in separate files.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway doesn't specifically mention this, but I find it annoying when there are multiple packages in the same file. When searching for methods or keywords in your editor, it makes it hard to find the right chunk of code, especially if each package is a subclass of the same base.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
