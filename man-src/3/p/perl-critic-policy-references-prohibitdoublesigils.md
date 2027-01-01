---
title: "Perl::Critic::Policy::References::ProhibitDoubleSigils(3)"
name: "perl-critic-policy-references-prohibitdoublesigils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-references-prohibitdoublesigils/"
description: "Perl::Critic::Policy::References::ProhibitDoubleSigils – Write \"@{ $array_ref }\" instead of \"@$array_ref\"."
---

<p>Perl::Critic::Policy::References::ProhibitDoubleSigils – Write &quot;@{ $array_ref }&quot; instead of &quot;@$array_ref&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>When dereferencing a reference, put braces around the reference to separate the sigils. Especially for newbies, the braces eliminate any potential confusion about the relative precedence of the sigils.</p>

<pre>  push @$array_ref, 'foo', 'bar', 'baz';      #not ok
  push @{ $array_ref }, 'foo', 'bar', 'baz';  #ok
  foreach ( keys %$hash_ref ){}               #not ok
  foreach ( keys %{ $hash_ref } ){}           #ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
