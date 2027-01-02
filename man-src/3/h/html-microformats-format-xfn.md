---
title: "HTML::Microformats::Format::XFN(3)"
name: "html-microformats-format-xfn"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-xfn/"
description: "HTML::Microformats::Format::XFN – the XFN microformat"
---

<p>HTML::Microformats::Format::XFN – the XFN microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Dumper;
 use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::XFN;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @links   = HTML::Microformats::Format::XFN-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $link (@links)
 {
   printf("&lt;%s&gt; %s\n", $link-&gt;get_href, join(" ", $link-&gt;get_rel));
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::XFN inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h3>Additional Public Methods</h3>
<dl> 
<dt>&quot;$xfn-&gt;subject_hcard&quot;</dt> 
<dd>Returns the hCard for the subject of the relationship. e.g. if Mary has parent Sue, then Mary is the subject. <p>If the subject could not be determined, may return undef.</p> </dd> 
<dt>&quot;$xfn-&gt;object_hcard&quot;</dt> 
<dd>Returns the hCard for the object of the relationship. e.g. if Mary has parent Sue, then Sue is the object. <p>The person that is the object of the relationship may not have an hCard on this page, or the parser may not be able to determine the correct hCard, in which case, may return undef.</p> </dd>
</dl> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::XFN supports XHTML Friends Network 1.0 and 1.1 as described at &lt;http://gmpg.org/xfn/1&gt; and &lt;http://gmpg.org/xfn/11&gt;; plus the relationship profile described at &lt;http://purl.org/vocab/relationship/&gt;; and XHTML Enemies Network 1.0 as described at &lt;http://xen.adactio.com/&gt;.</p>
<p>By default, only XFN 1.1 is parsed, but if the context has profiles matching the other URIs above, then the other vocabularies are supported.</p> <h2>RDF OUTPUT</h2>
<p>Data is returned using the DERI's XFN vocabulary (&lt;http://vocab.sindice.com/xfn#&gt;) and when appropriate, Ian Davis' RDF relationship vocab (&lt;http://purl.org/vocab/relationship/&gt;) and Toby Inkster's XEN vocab (&lt;http://buzzword.org.uk/rdf/xen#&gt;).</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats, HTML::Microformats::Format::hCard.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
