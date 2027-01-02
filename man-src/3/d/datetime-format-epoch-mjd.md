---
title: "DateTime::Format::Epoch::MJD(3)"
name: "datetime-format-epoch-mjd"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-epoch-mjd/"
description: "DateTime::Format::Epoch::MJD – Convert DateTimes to/from Modified Julian Days"
---

<p>DateTime::Format::Epoch::MJD – Convert DateTimes to/from Modified Julian Days</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::Epoch::MJD;
  my $dt = DateTime::Format::Epoch::MJD-&gt;parse_datetime( 53244 );
   # 2004-08-27T00:00:00
  DateTime::Format::Epoch::MJD-&gt;format_datetime($dt);
   # 53244
  my $formatter = DateTime::Format::Epoch::MJD-&gt;new();
  my $dt2 = $formatter-&gt;parse_datetime( 53244 );
   # 2004-08-27T00:00:00
  $formatter-&gt;format_datetime($dt2);
   # 53244</code></pre><h2>DESCRIPTION</h2>
<p>This module can convert a DateTime object (or any object that can be converted to a DateTime object) to the Modified Julian Day number. See DateTime::Format::Epoch::JD for a description.</p> <h2>METHODS</h2>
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
