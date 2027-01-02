---
title: "Rose::DateTime(3)"
name: "rose-datetime"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-datetime/"
description: "Rose::DateTime – DateTime helper functions and objects."
---

<p>Rose::DateTime – DateTime helper functions and objects.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Rose::DateTime::Util qw(:all);
    $now  = parse_date('now');
    $then = parse_date('12/25/2001 6pm');
    $date_text = format_date($then, "%D at %T %p");
    ...
    use Rose::DateTime::Parser;
    $parser = Rose::DateTime::Parser-&gt;new(time_zone =&gt; 'UTC');
    $date = $parser-&gt;parse_date('12/25/1999');</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Rose::DateTime::*&quot; modules provide a few convenience functions and objects for use with &quot;DateTime&quot; dates.</p>
<p>Rose::DateTime::Util contains a simple date parser and a slightly customized date formatter.</p>
<p>Rose::DateTime::Parser encapsulates a date parser with an associated default time zone.</p>
<p>This module (&quot;Rose::DateTime&quot;) exists mostly to provide a version number for CPAN. See the individual modules for some actual documentation.</p> <h2>SEE ALSO</h2>
<p>DateTime, DateTime::TimeZone</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
