---
title: "HTML::Microformats::Format::XMDP(3)"
name: "html-microformats-format-xmdp"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-xmdp/"
description: "HTML::Microformats::Format::XMDP – the XMDP microformat"
---

<p>HTML::Microformats::Format::XMDP – the XMDP microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats;
 use LWP::Simple qw[get];
 use RDF::TrineShortcuts;
 
 my $uri  = 'http://microformats.org/profile/hcard';
 my $html = get($uri);
 my $doc  = HTML::Microformats-&gt;new_document($html, $uri);
 $doc-&gt;assume_all_profiles;
 
 my @xmdp_objects = $doc-&gt;objects('XMDP');
 foreach my $xo (@xmdp_objects)
 {
   print $xo-&gt;serialise_model(
       as         =&gt; 'Turtle',
       namespaces =&gt; {
           rdfs  =&gt; 'http://www.w3.org/2000/01/rdf-schema#',
           hcard =&gt; 'http://microformats.org/profile/hcard#',
           },
       );
   print "########\n\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::XMDP inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p>
<p>HTML::Microformats::Format::XMDP also inherits from HTML::Microformats::Format::XOXO, and the &quot;data&quot; method returns the same structure.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::XMDP supports XMDP as described at &lt;http://gmpg.org/xmdp/&gt;.</p> <h2>RDF OUTPUT</h2>
<p>Data is returned using RDFS.</p> <h2>BUGS</h2>
<p>A limitation is that for any &lt;dd&gt; element with &lt;dl&gt; children, only the first such &lt;dl&gt; is looked at. This means that the XFN 1.1 profile document is only partially parsable; most other microformat profile document can be properly parsed though.</p>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
