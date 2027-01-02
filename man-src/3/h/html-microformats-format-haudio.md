---
title: "HTML::Microformats::Format::hAudio(3)"
name: "html-microformats-format-haudio"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-haudio/"
description: "HTML::Microformats::Format::hAudio – the hAudio microformat"
---

<p>HTML::Microformats::Format::hAudio – the hAudio microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Dumper;
 use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hAudio;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @haudios = HTML::Microformats::Format::hAudio-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $haudio (@haudios)
 {
   print $haudio-&gt;get_fn . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hAudio inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::hAudio supports hAudio 0.91 as described at &lt;http://microformats.org/wiki/hAudio&gt;, plus:</p>
<ul> <li>'publisher' property <p>A 'publisher' property with an embedded hCard can be used to indicate the publisher of the audio item (e.g. record label).</p> </li> <li>'title' property <p>In earlier drafts pf hAudio, the 'fn' property was called 'title'. This module supports the older class name for backwards compatibility. When both are provided, only 'fn' will be used.</p> </li>
</ul> <h2>RDF OUTPUT</h2>
<p>RDF output uses Manu Sporny's audio vocabulary &lt;http://purl.org/media/audio&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
