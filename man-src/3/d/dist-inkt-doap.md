---
title: "Dist::Inkt::DOAP(3)"
name: "dist-inkt-doap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-inkt-doap/"
description: "Dist::Inkt::DOAP – various DOAP-related roles for Dist::Inkt"
---

<p>Dist::Inkt::DOAP – various DOAP-related roles for Dist::Inkt</p> <h2>DESCRIPTION</h2>
<p>Dist::Inkt is a framework for writing your own distribution builder. It's a simple class that makes an empty directory, creates a MANIFEST file listing the contents of the directory, and then compresses it into a tarball.</p>
<p>Which seems pretty useless. However, it provides tonnes of hooks that can be used by roles applied to the class. This distribution provides a collection of roles that help you populate the distribution's metadata (META.json, Changes, etc) from DOAP.</p> <h3>The Straight DOAP</h3>
<p>So what is DOAP? This explanation is lifted from Wikipedia &lt;http://en.wikipedia.org/wiki/DOAP&gt;.</p>
<p><i>DOAP (Description of a Project) is an RDF Schema and XML vocabulary</i> <i>to describe software projects, in particular free and open source</i> <i>software.</i></p>
<p><i>It was created and initially developed by Edd Dumbill to convey</i> <i>semantic information associated with open source software projects.</i></p>
<p><i>It is currently used in the Mozilla Foundation's project page and</i> <i>in several other software repositories, notably the Python Package</i> <i>Index.</i></p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/kjetilk/p5-dist-inkt-doap/issues&gt;</p> <h2>SEE ALSO</h2>
<p>Dist::Inkt.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;. Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2014 by Toby Inkster, 2017 by Kjetil Kjernsmo</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
