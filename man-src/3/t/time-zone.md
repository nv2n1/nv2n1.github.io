---
title: "Time::Zone(3)"
name: "time-zone"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-zone/"
description: "Time::Zone – - miscellaneous timezone manipulations routines"
---

<p>Time::Zone – miscellaneous timezone manipulations routines</p> <h2>VERSION</h2>
<p>version 2.35</p> <h2>SYNOPSIS</h2>
<pre><code>    use Time::Zone;
    print tz2zone();
    print tz2zone($ENV{'TZ'});
    print tz2zone($ENV{'TZ'}, time());
    my $isdst = 0;
    print tz2zone($ENV{'TZ'}, undef, $isdst);
    my $offset = tz_local_offset();
    my $TZ = "EST";
    $offset = tz_offset($TZ);</code></pre><h2>DESCRIPTION</h2>
<p>This is a collection of miscellaneous timezone manipulation routines.</p>
<p>tz2zone() parses the TZ environment variable and returns a timezone string suitable for inclusion in <b><a href="/docs/linux/man/1-date/">date</a></b>(1)-like output. It optionally takes a timezone string, a time, and a is-dst flag.</p>
<p>tz_local_offset() determines the offset from GMT time in seconds. It only does the calculation once.</p>
<p>tz_offset() determines the offset from GMT in seconds of a specified timezone.</p>
<p>tz_name() determines the name of the timezone based on its offset</p> <h2>NAME</h2>
<p>Time::Zone -- miscellaneous timezone manipulations routines</p> <h2>AUTHORS</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt; David Muir Sharnoff &lt;muir@idiom.com&gt; Paul Foley &lt;paul@ascent.com&gt;</p> <h2>AUTHOR</h2>
<p>Graham &lt;gbarr@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Graham Barr.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
