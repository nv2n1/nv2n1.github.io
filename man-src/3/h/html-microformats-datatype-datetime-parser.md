---
title: "HTML::Microformats::Datatype::DateTime::Parser(3)"
name: "html-microformats-datatype-datetime-parser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-datatype-datetime-parser/"
description: "HTML::Microformats::Datatype::DateTime::Parser – parse ISO8601 datetimes"
---

<p>HTML::Microformats::Datatype::DateTime::Parser – parse ISO8601 datetimes</p> <h2>DESCRIPTION</h2>
<p>This module is a moderately modified version of DateTime::Format::ISO8601.</p>
<p>It allows datetimes to be expressed with a somewhat looser syntax, especially support for whitespace between the date and time instead of a &quot;T&quot;. It also calculates the &quot;resolution&quot; of the datetime (e.g. is it specified to year, month, day, hour, minute, second or nanosecond precision) which it places in $dt-&gt;{'resolution'}.</p>
<p>Other than that, it can be used exactly as DateTime::Format::ISO8601 can. It parses strings into normal DateTime objects.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Datatype::DateTime, DateTime.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p>
<p>Based on DateTime::Format::ISO8601 by Joshua Hoblitt.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2003-2005 Joshua Hoblitt</p>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
