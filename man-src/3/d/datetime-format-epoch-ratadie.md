---
title: "DateTime::Format::Epoch::RataDie(3)"
name: "datetime-format-epoch-ratadie"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-epoch-ratadie/"
description: "DateTime::Format::Epoch::RataDie – Convert DateTimes to/from Rata Die"
---

<p>DateTime::Format::Epoch::RataDie – Convert DateTimes to/from Rata Die</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::Epoch::RataDie;
  my $dt = DateTime::Format::Epoch::RataDie-&gt;parse_datetime( $count );
  DateTime::Format::Epoch::RataDie-&gt;format_datetime($dt);
   # $count
  my $formatter = DateTime::Format::Epoch::RataDie-&gt;new();
  my $dt2 = $formatter-&gt;parse_datetime( $count );
  $formatter-&gt;format_datetime($dt2);</code></pre><h2>DESCRIPTION</h2>
<p>This module can convert a DateTime object (or any object that can be converted to a DateTime object) to the Rata Die count. See DateTime::Format::Epoch::JD for a description.</p> <h2>METHODS</h2>
<p>Most of the methods are the same as those in DateTime::Format::Epoch. The only difference is the constructor.</p>
<dl> 
<dt>•</dt> 
<dd><b>new()</b> <p>Constructor of the formatter/parser object. It has no parameters.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See http://lists.perl.org/ for more details.</p> <h2>AUTHOR</h2>
<p>Eugene van der Pijll &lt;pijll@gmx.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Eugene van der Pijll. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>DateTime</p>
<p>datetime@perl.org mailing list</p>
