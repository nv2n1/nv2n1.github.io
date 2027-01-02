---
title: "HTML::Microformats::Datatype::DateTime(3)"
name: "html-microformats-datatype-datetime"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-datatype-datetime/"
description: "HTML::Microformats::Datatype::DateTime – dates and datetimes"
---

<p>HTML::Microformats::Datatype::DateTime – dates and datetimes</p> <h2>SYNOPSIS</h2>
<pre><code> my $duration = HTML::Microformats::Datatype::DateTime-&gt;now;
 print "$duration\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class inherits from DateTime, so supports all of DateTime's methods.</p> <h3>Constructors</h3>
<p>This class inherits from DateTime, so DateTime's standard constructors (&quot;new&quot;, &quot;now&quot;, etc) should work. Also:</p>
<dl> 
<dt>&quot;$dt = HTML::Microformats::Datatype::DateTime-&gt;parse($string, $elem, $context, [$tz], [$base])&quot;</dt> 
<dd>Creates a new HTML::Microformats::Datatype::DateTime object. <p>$tz is the timezone to use (if it can't be figured out) and $base is a base datetime to use for relative datetimes, whatever that means.</p> </dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt>&quot;$d-&gt;to_string&quot;</dt> 
<dd>Returns a literal string.</dd> 
<dt>&quot;$d-&gt;datatype&quot;</dt> 
<dd>Returns an the RDF datatype URI representing the data type of this literal.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats, HTML::Microformats::Datatype, DateTime.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
