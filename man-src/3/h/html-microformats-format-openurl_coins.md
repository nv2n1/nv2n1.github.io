---
title: "HTML::Microformats::Format::OpenURL_COinS(3)"
name: "html-microformats-format-openurl_coins"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-openurl_coins/"
description: "HTML::Microformats::Format::OpenURL_COinS – the OpenURL COinS poshformat"
---

<p>HTML::Microformats::Format::OpenURL_COinS – the OpenURL COinS poshformat</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::OpenURL_COinS;
 use Data::Dumper;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @objects = HTML::Microformats::Format::OpenURL_COinS-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 my $object = $objects[0];
 print Dumper($object-&gt;data);</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::OpenURL_COinS inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>OpenURL COinS is not technically a microformat. It was developed outside the microformats community and does not use many of the patterns developed by that community. Nevertheless it's an interesting format, and perhaps a useful one.</p>
<p>HTML::Microformats::Format::OpenURL_COinS supports COinS as described at &lt;http://ocoins.info/&gt;, with the following addition:</p>
<dl> 
<dt>•</dt> 
<dd>Support for additional elements and attributes <p>OpenURL COinS is only specified to work on &lt;span&gt; elements. This module allows its use on arbitrary HTML elements. When used with &lt;q&gt; or &lt;blockquote&gt; the 'cite' attribute is consulted in preference to 'title'; when used with &lt;link&gt;, &lt;a&gt; or &lt;area&gt;, 'href' is used in preference to 'title'.</p> <p>When either of the 'cite' or 'href' attributes is used, any leading string ending with a question mark is removed from the attribute value prior to OpenURL processing. This allows for the attibute values to be published as proper links.</p> <p>When &lt;q&gt; or &lt;blockquote&gt; is used, the quote is taken to be sourced from the entity described by the context object.</p> </dd>
</dl> <h2>RDF OUTPUT</h2>
<p>Like how HTML::Microformats::Format::hCard differentiates between the business card and the entity represented by the card, this module differentiates between the OpenURL context object and the book, journal entry or other publication represented by it. The former is essentially a set of search parameters which can be used to find the latter.</p>
<p>The RSS Context module (&lt;http://www.openurl.info/registry/fmt/xml/rss10/ctx#&gt;) is used to describe the context object. The Bibo ontology (&lt;http://purl.org/ontology/bibo/&gt;) and Dublin Core (&lt;http://purl.org/dc/terms/&gt;) are used to describe the work itself, with data being &quot;back-projected&quot; from the context object where not too complicated.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
