---
title: "HTML::Microformats::Format::hResume(3)"
name: "html-microformats-format-hresume"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-hresume/"
description: "HTML::Microformats::Format::hResume – the hResume microformat"
---

<p>HTML::Microformats::Format::hResume – the hResume microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hResume;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @resumes = HTML::Microformats::Format::hResume-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $resume (@resumes)
 {
   print $resume-&gt;get_contact-&gt;get_fn . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hResume inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::hResume supports hResume as described at &lt;http://microformats.org/wiki/hresume&gt;.</p> <h2>RDF OUTPUT</h2>
<p>The RDF output is modelled on Uldis Bojars' ResumeRDF Ontology &lt;http://purl.org/captsolo/resume-rdf/0.2/cv#&gt;, with some additional terms from Toby Inkster's hResume vocab &lt;http://ontologi.es/hresume#&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats::Format::hCard, HTML::Microformats::Format::hCalendar, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
