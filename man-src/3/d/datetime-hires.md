---
title: "DateTime::HiRes(3)"
name: "datetime-hires"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-hires/"
description: "DateTime::HiRes – Create DateTime objects with sub-second current time resolution"
---

<p>DateTime::HiRes – Create DateTime objects with sub-second current time resolution</p> <h2>VERSION</h2>
<p>version 0.04</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime::HiRes;
    my $dt = DateTime::HiRes-&gt;now;</code></pre><h2>DESCRIPTION</h2>
<p>This module enables you to generate DateTime objects that represent the current time with sub-second resolution.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>DateTime::HiRes-&gt;now( ... )</h3>
<p>Similar to &quot;DateTime-&gt;now&quot; but uses &quot;Time::HiRes::time()&quot; instead of Perl's &quot;CORE::time()&quot; to determine the current time. The returned object will have fractional second information stored as nanoseconds. The sub-second precision of &quot;Time::HiRes&quot; is highly system dependent and will vary from one platform to the next.</p>
<p>Just like &quot;DateTime-&gt;now&quot; it accepts &quot;time_zone&quot; and &quot;locale&quot; parameters.</p> <h2>CREDITS</h2>
<p>Everyone at the DateTime &quot;Asylum&quot;.</p> <h2>SEE ALSO</h2>
<p>DateTime, Time::HiRes</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-HiRes/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-HiRes can be found at &lt;https://github.com/houseabsolute/DateTime-HiRes&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Joshua Hoblitt &lt;jhoblitt@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>CONTRIBUTOR</h2>
<p>Roy Ivy III &lt;rivy.dev@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Joshua Hoblitt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
