---
title: "HTML::Microformats::Format::RelTag(3)"
name: "html-microformats-format-reltag"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-reltag/"
description: "HTML::Microformats::Format::RelTag – the rel-tag microformat"
---

<p>HTML::Microformats::Format::RelTag – the rel-tag microformat</p> <h2>SYNOPSIS</h2>
<pre><code> my @tags = HTML::Microformats::Format::RelTag-&gt;extract_all(
                   $doc-&gt;documentElement, $context);
 foreach my $tag (@tags)
 {
   print $tag-&gt;get_href . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::RelTag inherits from HTML::Microformats::Format_Rel. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h3>Additional Methods</h3>
<dl> 
<dt>&quot;$reltag-&gt;get_tag()&quot;</dt> 
<dd>Returns the tag being linked to. Given the following link:  <pre>  http://example.com/foo/bar?baz=quux#xyzzy
    </pre> <p>the tag is &quot;bar&quot;.</p> </dd> 
<dt>&quot;$reltag-&gt;get_tagspace()&quot;</dt> 
<dd>Returns the tagspace of the tag being linked to. Given the following link:  <pre>  http://example.com/foo/bar?baz=quux#xyzzy
    </pre> <p>the tagspace is &quot;http://example.com/foo/&quot;.</p> </dd>
</dl> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::RelTag supports rel-tag as described at &lt;http://microformats.org/wiki/rel-tag&gt;.</p>
<p>The &quot;title&quot; attribute on the link, and the linked text are taken to be significant.</p> <h2>RDF OUTPUT</h2>
<p>Data is returned using the Richard Newman's tag vocabulary (&lt;http://www.holygoat.co.uk/owl/redwood/0.1/tags/&gt;), the Atom OWL vocabulary (&lt;http://bblfish.net/work/atom-owl/2006-06-06/#&gt;) and occasional other terms.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format_Rel, HTML::Microformats, HTML::Microformats::Format::hAtom.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
