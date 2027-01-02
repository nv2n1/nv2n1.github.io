---
title: "DateTime::Format::Epoch::NTP(3)"
name: "datetime-format-epoch-ntp"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-epoch-ntp/"
description: "DateTime::Format::Epoch::NTP – Convert DateTimes to/from NTP epoch seconds"
---

<p>DateTime::Format::Epoch::NTP – Convert DateTimes to/from NTP epoch seconds</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::Epoch::NTP;
  my $dt = DateTime::Format::Epoch::NTP-&gt;parse_datetime( 3629861151 );
  print $dt-&gt;datetime; # '2015-01-10T06:45:51'
  my $formatter = DateTime::Format::Epoch::NTP-&gt;new();
  my $dt = DateTime-&gt;new( year =&gt; 2015, month =&gt; 1, day =&gt; 10,
    time_zone =&gt; 'Europe/Amsterdam' );
  print $formatter-&gt;format_datetime($dt); # '3629833200'</code></pre><h2>DESCRIPTION</h2>
<p>This module can convert a DateTime object (or any object that can be converted to a DateTime object) to the number of seconds since the NTP epoch.</p>
<p>The NTP epoch uses UTC; if you parse an NTP date your DateTime object will be using the UTC timezone.</p> <h2>METHODS</h2>
<p>Most of the methods are the same as those in DateTime::Format::Epoch. The only difference is the constructor.</p>
<dl> 
<dt>•</dt> 
<dd><b>new()</b> <p>Constructor of the formatter/parser object. It has no parameters.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See http://lists.perl.org/ for more details.</p> <h2>AUTHOR</h2>
<p>Eugene van der Pijll &lt;pijll@gmx.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2015 Michiel Beijen. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>DateTime</p>
<p>datetime@perl.org mailing list</p>
