---
title: "HTML::Microformats::Datatype(3)"
name: "html-microformats-datatype"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-datatype/"
description: "HTML::Microformats::Datatype – representations of literal values"
---

<p>HTML::Microformats::Datatype – representations of literal values</p> <h2>DESCRIPTION</h2>
<p>Many places you'd expect a Perl scalar to appear, e.g.:</p>

<pre>  $my_hcard-&gt;get_fn;
</pre>
<p>What you actually get returned is an object from one of the Datatype modules. Why? Because using a scalar loses information. For example, most strings have associated language information (from HTML lang and xml:lang attributes). Using an object allows this information to be kept.</p>
<p>The Datatype modules overload stringification, which means that for the most part, you can use them as strings (subjecting them to regular expressions, concatenating them, printing them, etc) and everything will work just fine. But they're not strings.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats.</p>
<p>HTML::Microformats::Datatype::DateTime, HTML::Microformats::Datatype::Duration, HTML::Microformats::Datatype::Interval, HTML::Microformats::Datatype::String.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
