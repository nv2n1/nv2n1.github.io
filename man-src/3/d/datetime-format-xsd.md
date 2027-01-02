---
title: "DateTime::Format::XSD(3)"
name: "datetime-format-xsd"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-xsd/"
description: "DateTime::Format::XSD – Format DateTime according to xsd:dateTime"
---

<p>DateTime::Format::XSD – Format DateTime according to xsd:dateTime</p> <h2>VERSION</h2>
<p>version 0.4</p> <h2>SYNOPSIS</h2>
<pre><code>  my $str = DateTime::Format::XSD-&gt;format_datetime($dt);</code></pre><h2>DESCRIPTION</h2>
<p>XML Schema defines a usage profile which is a subset of the ISO8601 profile. This profile defines that the following is the only possible representation for a dateTime, despite all other options ISO provides.</p>

<pre>   YYYY-MM-DD&quot;T&quot;HH:MI:SS(Z|[+-]zh:zm)
</pre>
<p>This module is a subclass of DateTime::Format::ISO8601, therefore it will be able to parse all other ISO options, but will only format it in this exact spec.</p> <h2>SEE ALSO</h2>
<p>DateTime, DateTime::Format::ISO8601, The XML Schema speficitation.</p> <h2>BUG REPORTS</h2>
<p>Please submit all bugs regarding &quot;DateTime::Format::XSD&quot; to &quot;bug-datetime-format-xsd@rt.cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<pre>    This software is copyright (c) 2004 by Daniel Ruoso.
</pre> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<ul> <li>Daniel Ruoso &lt;daniel@ruoso.com&gt;</li> <li>Timothy Legge &lt;timlegge@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Daniel Ruoso.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
