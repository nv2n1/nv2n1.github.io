---
title: "HTML::Microformats::Format::RelLicense(3)"
name: "html-microformats-format-rellicense"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-rellicense/"
description: "HTML::Microformats::Format::RelLicense – the rel-license microformat"
---

<p>HTML::Microformats::Format::RelLicense – the rel-license microformat</p> <h2>SYNOPSIS</h2>
<pre><code> my @licences = HTML::Microformats::Format::RelLicense-&gt;extract_all(
                   $doc-&gt;documentElement, $context);
 foreach my $licence (@licences)
 {
   print $licence-&gt;get_href . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::RelLicense inherits from HTML::Microformats::Format_Rel. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::RelLicense supports rel-license as described at &lt;http://microformats.org/wiki/rel-license&gt;.</p> <h2>RDF OUTPUT</h2>
<p>Data is returned using the Creative Commons vocabulary (&lt;http://creativecommons.org/ns#&gt;) and occasional other terms.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format_Rel, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
