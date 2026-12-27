---
title: "CPAN::Meta::Feature(3)"
name: "cpan-meta-feature"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-feature/"
description: "CPAN::Meta::Feature – an optional feature provided by a CPAN distribution"
---

<p>CPAN::Meta::Feature – an optional feature provided by a CPAN distribution</p> <h2>VERSION</h2>
<p>version 2.150010</p> <h2>DESCRIPTION</h2>
<p>A CPAN::Meta::Feature object describes an optional feature offered by a CPAN distribution and specified in the distribution's <i>META.json</i> (or <i>META.yml</i>) file.</p>
<p>For the most part, this class will only be used when operating on the result of the &quot;feature&quot; or &quot;features&quot; methods on a CPAN::Meta object.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $feature = CPAN::Meta::Feature-&gt;new( $identifier =&gt; \%spec );
</pre>
<p>This returns a new Feature object. The %spec argument to the constructor should be the same as the value of the &quot;optional_feature&quot; entry in the distmeta. It must contain entries for &quot;description&quot; and &quot;prereqs&quot;.</p> <h3>identifier</h3>
<p>This method returns the feature's identifier.</p> <h3>description</h3>
<p>This method returns the feature's long description.</p> <h3>prereqs</h3>
<p>This method returns the feature's prerequisites as a CPAN::Meta::Prereqs object.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=CPAN-Meta&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by David Golden, Ricardo Signes, Adam Kennedy and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
