---
title: "HTML::Microformats::Format::VoteLinks(3)"
name: "html-microformats-format-votelinks"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-votelinks/"
description: "HTML::Microformats::Format::VoteLinks – the VoteLinks microformat"
---

<p>HTML::Microformats::Format::VoteLinks – the VoteLinks microformat</p> <h2>SYNOPSIS</h2>
<pre><code> my @vlinks = HTML::Microformats::Format::VoteLinks-&gt;extract_all(
                   $doc-&gt;documentElement, $context);
 foreach my $link (@vlinks)
 {
   printf("%s (%s)\n", $link-&gt;get_href, $link-&gt;get_vote;
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::VoteLinks inherits from HTML::Microformats::Format_Rel. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h3>Additional Methods</h3>
<dl> 
<dt>&quot;$link-&gt;get_vote()&quot;</dt> 
<dd>Returns the string 'for', 'against' or 'abstain'.</dd> 
<dt>&quot;$link-&gt;get_voter()&quot;</dt> 
<dd>Returns the hCard of the person who authored the VoteLinks link, if it can be determined from context. (It usually can't unless the page is also using hAtom, and the hAtom on the page has already been parsed.)</dd>
</dl> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::VoteLinks supports VoteLinks as described at &lt;http://microformats.org/wiki/vote-links&gt;.</p> <h2>RDF OUTPUT</h2>
<p>Data is returned using the Tom Morris' vote vocabulary (&lt;http://rdf.opiumfield.com/vote/&gt;).</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format_Rel, HTML::Microformats, HTML::Microformats::Format::hAtom.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
