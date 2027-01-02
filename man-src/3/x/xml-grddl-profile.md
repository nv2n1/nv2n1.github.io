---
title: "XML::GRDDL::Profile(3)"
name: "xml-grddl-profile"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-grddl-profile/"
description: "XML::GRDDL::Profile – represents a profile URI"
---

<p>XML::GRDDL::Profile – represents a profile URI</p> <h2>DESCRIPTION</h2>
<p>This module is used internally by XML::GRDDL and you probably don't want to mess with it.</p>
<p>@XML::GRDDL::Profile::ignore is an array of strings and regular expressions for matching profile URIs that should be ignored. You can fiddle with it, but it voids your warranty.</p>
<p>The ignore list currently consists of the RDFa profile, the GRDDL profile itself, and regular expressions matching profiles that start 'http://purl.org/uF/', 'http://microformats.org/profile/' and 'http://ufs.cc/x/'.</p>
<p>Profile documents many be written in any format supported by RDF::RDFa::Parser or RDF::Trine::Parser, including RDF/XML, Turtle and XHTML+RDFa.</p> <h2>SEE ALSO</h2>
<p>XML::GRDDL.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
