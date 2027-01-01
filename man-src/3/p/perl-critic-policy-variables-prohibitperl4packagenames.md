---
title: "Perl::Critic::Policy::Variables::ProhibitPerl4PackageNames(3)"
name: "perl-critic-policy-variables-prohibitperl4packagenames"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-variables-prohibitperl4packagenames/"
description: "Perl::Critic::Policy::Variables::ProhibitPerl4PackageNames – Use double colon (::) to separate package name components instead of single quotes (')."
---

<p>Perl::Critic::Policy::Variables::ProhibitPerl4PackageNames – Use double colon (::) to separate package name components instead of single quotes (').</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Perl 5 kept single quotes (&quot;'&quot;) as package component separators in order to remain backward compatible with prior &quot;perl&quot;s, but advocated using double colon (&quot;::&quot;) instead. In the more than a decade since Perl 5, double colons have been overwhelmingly adopted and most people are not even aware that the single quote can be used in this manner. So, unless you're trying to obfuscate your code, don't use them.</p>

<pre>    package Foo::Bar::Baz;    #ok
    package Foo'Bar'Baz;      #not ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>perlmod</p> <h2>AUTHOR</h2>
<p>Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2014 Elliot Shank.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
