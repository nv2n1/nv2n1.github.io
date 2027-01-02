---
title: "DateTime::Format::Epoch::TAI64(3)"
name: "datetime-format-epoch-tai64"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-epoch-tai64/"
description: "DateTime::Format::Epoch::TAI64 – Convert DateTimes to/from TAI64 values"
---

<p>DateTime::Format::Epoch::TAI64 – Convert DateTimes to/from TAI64 values</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::Epoch::TAI64;
  my $dt = DateTime::Format::Epoch::TAI64
                -&gt;parse_datetime( '4611686019483526367' );
   # 2003-06-20T19:49:59
  DateTime::Format::Epoch::TAI64-&gt;format_datetime($dt);
   # 4611686019483526367
  my $formatter = DateTime::Format::Epoch::TAI64-&gt;new();
  $dt = $formatter-&gt;parse_datetime( '4611686019483526367' );
   # 2003-06-20T19:49:59
  $formatter-&gt;format_datetime($dt);
   # 4611686019483526367
  my $str_frmt = DateTime::Format::Epoch::TAI64-&gt;new(
                                                format =&gt; 'string' );
  $dt = $str_frmt-&gt;parse_datetime( "\x40\0\0\0\x3e\xf3\x69\x6a" );
   # 2003-06-20T19:49:59
  $str_frmt-&gt;format_datetime($dt);
   # "\x40\0\0\0\x3e\xf3\x69\x6a"</code></pre><h2>DESCRIPTION</h2>
<p>This module can convert a DateTime object (or any object that can be converted to a DateTime object) to a TAI64 value. The TAI64 timescale covers the entire expected lifespan of the universe (at least, if you expect the universe to be closed).</p> <h2>METHODS</h2>
<p>Most of the methods are the same as those in DateTime::Format::Epoch. The only difference is the constructor.</p>
<dl> 
<dt>•</dt> 
<dd>new( [format =&gt; 'string'] ) <p>Constructor of the formatter/parser object. If the optional format parameter is set to 'string', TAI64 values will be expected to be 8 byte strings.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See http://lists.perl.org/ for more details.</p> <h2>AUTHOR</h2>
<p>Eugene van der Pijll &lt;pijll@gmx.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003, 2004 Eugene van der Pijll. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>DateTime</p>
<p>datetime@perl.org mailing list</p>
<p>http://cr.yp.to/time.html</p>
