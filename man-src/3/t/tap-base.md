---
title: "TAP::Base(3)"
name: "tap-base"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-base/"
description: "TAP::Base – Base class that provides common functionality to TAP::Parser and TAP::Harness"
---

<p>TAP::Base – Base class that provides common functionality to TAP::Parser and TAP::Harness</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>    package TAP::Whatever;
    use base 'TAP::Base';
    # ... later ...
    
    my $thing = TAP::Whatever-&gt;new();
    
    $thing-&gt;callback( event =&gt; sub {
        # do something interesting
    } );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;TAP::Base&quot; provides callback management.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<p><i>&quot;callback&quot;</i><i></i></p>
<p>Install a callback for a named event.</p>
<p><i>&quot;get_time&quot;</i><i></i></p>
<p>Return the current time using Time::HiRes if available.</p>
<p><i>&quot;time_is_hires&quot;</i><i></i></p>
<p>Return true if the time returned by get_time is high resolution (i.e. if Time::HiRes is available).</p>
<p><i>&quot;get_times&quot;</i><i></i></p>
<p>Return array reference of the four-element list of CPU seconds, as with &quot;times&quot; in perlfunc.</p>
