---
title: "HTML::Microformats::Format::adr(3)"
name: "html-microformats-format-adr"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-adr/"
description: "HTML::Microformats::Format::adr – the adr microformat"
---

<p>HTML::Microformats::Format::adr – the adr microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Dumper;
 use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::adr;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @adrs    = HTML::Microformats::Format::adr-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $adr (@adrs)
 {
   print Dumper($adr-&gt;data) . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::adr inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::adr supports adr as described at &lt;http://microformats.org/wiki/adr&gt;, with the following additions:</p>
<ul> <li>'type' property <p>This module is used by HTML::Microformats::Format::hCard to handle addresses within the hCard microformat. hCard addresses include a 'type' property indicating the address type (e.g. home, work, etc). This module supports the 'type' property whether or the address is part of an hCard.</p> </li> <li>Embedded geo microformat <p>If an instance of the geo microformat is found embedded within an address, that geographic location will be associated with the address.</p> </li>
</ul> <h2>RDF OUTPUT</h2>
<p>Data is returned using the W3C's vCard vocabulary (&lt;http://www.w3.org/2006/vcard/ns#&gt;) and occasional other terms.</p>
<p>Like how HTML::Microformats::Format::hCard differentiates between the business card and the entity represented by the card, this module differentiates between the address and the location represented by it. The former is an abstract social construction, its definition being affected by ephemeral political boundaries; the latter is a physical place. Theoretically multiple addresses could represent the same, or overlapping locations, though this module does not generate any data where that is the case.</p>
<p>Where possible, the module uses Locale::Country to determine the two letter ISO code for the country of the location, and include this in the RDF output.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats, HTML::Microformats::Format::hCard, HTML::Microformats::Format::geo.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
