---
title: "Chart::Clicker::Axis::DateTime(3)"
name: "chart-clicker-axis-datetime"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-axis-datetime/"
description: "Chart::Clicker::Axis::DateTime – An X or Y Axis using DateTime"
---

<p>Chart::Clicker::Axis::DateTime – An X or Y Axis using DateTime</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  my $axis = Chart::Clicker::Axis::DateTime-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>A temporal Axis. Requires DateTime and DateTime::Set. Inherits from Axis, so check the methods there as well. Expects that times will be in unix format.</p> <h2>ATTRIBUTES</h2> <h3>format</h3>
<p>Set/Get the formatting string used to format the DateTime. See DateTime's strftime.</p> <h3>time_zone</h3>
<p>Set/Get the time zone to use when creating DateTime objects! Accepts an object or a string ('America/Chicago').</p> <h2>METHODS</h2> <h3>format_value</h3>
<p>Formats the value using DateTime's strftime.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
