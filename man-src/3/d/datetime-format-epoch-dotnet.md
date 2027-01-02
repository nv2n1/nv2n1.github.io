---
title: "DateTime::Format::Epoch::DotNet(3)"
name: "datetime-format-epoch-dotnet"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-epoch-dotnet/"
description: "DateTime::Format::Epoch::DotNet – Convert DateTimes to/from .NET epoch seconds"
---

<p>DateTime::Format::Epoch::DotNet – Convert DateTimes to/from .NET epoch seconds</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::Epoch::DotNet;
  my $dt = DateTime::Format::Epoch::DotNet-&gt;parse_datetime( 1051488000 );
  DateTime::Format::Epoch::DotNet-&gt;format_datetime($dt);
   # 1051488000
  my $formatter = DateTime::Format::Epoch::DotNet-&gt;new();
  my $dt2 = $formatter-&gt;parse_datetime( 1051488000 );
  $formatter-&gt;format_datetime($dt2);</code></pre><h2>DESCRIPTION</h2>
<p>This module can convert a DateTime object (or any object that can be converted to a DateTime object) to the number of seconds since the epoch defined in the .NET Framework SDK.</p>
<p>Note that this epoch is defined in the <i>local</i> time zone. This means that these two pieces of code will print the same number of seconds, even though they represent two datetimes 6 hours apart:</p>

<pre>    $dt = DateTime-&gt;new( year =&gt; 2003, month =&gt; 5, day =&gt; 2,
                         time_zone =&gt; 'Europe/Amsterdam' );
    print $formatter-&gt;format_datetime($dt);
    $dt = DateTime-&gt;new( year =&gt; 2003, month =&gt; 5, day =&gt; 2,
                         time_zone =&gt; 'America/Chicago' );
    print $formatter-&gt;format_datetime($dt);
</pre> <h2>METHODS</h2>
<p>Most of the methods are the same as those in DateTime::Format::Epoch. The only difference is the constructor.</p>
<dl> 
<dt>•</dt> 
<dd><b>new()</b> <p>Constructor of the formatter/parser object. It has no parameters.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See http://lists.perl.org/ for more details.</p> <h2>AUTHOR</h2>
<p>Eugene van der Pijll &lt;pijll@gmx.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Eugene van der Pijll. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>DateTime</p>
<p>datetime@perl.org mailing list</p>
