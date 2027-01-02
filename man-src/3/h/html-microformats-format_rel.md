---
title: "HTML::Microformats::Format_Rel(3)"
name: "html-microformats-format_rel"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format_rel/"
description: "HTML::Microformats::Format_Rel – base rel-* microformat class"
---

<p>HTML::Microformats::Format_Rel – base rel-* microformat class</p> <h2>SYNOPSIS</h2>
<pre><code> my @tags = HTML::Microformats::RelTag-&gt;extract_all(
                   $doc-&gt;documentElement, $context);
 foreach my $tag (@tags)
 {
   print $tag-&gt;get_href . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format_Rel inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h3>Additional Methods</h3>
<dl> 
<dt>&quot;$relfoo-&gt;get_href()&quot;</dt> 
<dd>Returns the absolute URL of the resource being linked to.</dd> 
<dt>&quot;$relfoo-&gt;get_label()&quot;</dt> 
<dd>Returns the linked text of the &lt;a&gt; element. Microformats patterns like value excerpting are used.</dd> 
<dt>&quot;$relfoo-&gt;get_title()&quot;</dt> 
<dd>Returns the contents of the title attribute of the &lt;a&gt; element, or the same as &quot;$relfoo-&gt;get_label()&quot; if the attribute is not set.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
