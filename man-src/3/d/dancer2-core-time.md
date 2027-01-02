---
title: "Dancer2::Core::Time(3)"
name: "dancer2-core-time"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-time/"
description: "Dancer2::Core::Time – class to handle common helpers for time manipulations"
---

<p>Dancer2::Core::Time – class to handle common helpers for time manipulations</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>    my $time = Dancer2::Core::Time-&gt;new( expression =&gt; "1h" );
    $time-&gt;seconds; # return 3600</code></pre><h2>DESCRIPTION</h2>
<p>For consistency, whenever something needs to work with time, it needs to be expressed in seconds, with a timestamp. Although it's very convenient for the machine and calculations, it's not very handy for a human-being, for instance in a configuration file.</p>
<p>This class provides everything needed to translate any human-understandable expression into a number of seconds.</p> <h2>ATTRIBUTES</h2> <h3>seconds</h3>
<p>Number of seconds represented by the object. Defaults to 0.</p> <h3>epoch</h3>
<p>The current epoch to handle. Defaults to seconds + time.</p> <h3>gmt_string</h3>
<p>Convert the current value in epoch as a GMT string.</p> <h3>expression</h3>
<p>Required. A human readable expression representing the number of seconds to provide.</p>
<p>The format supported is a number followed by an expression. It currently understands:</p>

<pre>    s second seconds sec secs
    m minute minutes min mins
    h hr hour hours
    d day days
    w week weeks
    M month months
    y year years
</pre>
<p>Months and years are currently fixed at 30 and 365 days. This may change. Anything else is used verbatim as the expression of a number of seconds.</p>
<p>Example:</p>

<pre>    2 hours, 3 days, 3d, 1 week, 3600, etc...
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
