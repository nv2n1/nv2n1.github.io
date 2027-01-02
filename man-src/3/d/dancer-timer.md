---
title: "Dancer::Timer(3)"
name: "dancer-timer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-timer/"
description: "Dancer::Timer – a timer for Dancer"
---

<p>Dancer::Timer – a timer for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dancer::Timer;
    my $timer = Dancer::Timer-&gt;new();
    my $time  = $timer-&gt;tick;
    print "[$time]: Doing something\n";
    # (time passes)
    $time = $timer-&gt;tick;
    print "[$time]: Doing something else\n";
    # (time passes)
    $time = $timer-&gt;to_string;
    print "[$time]: Doing another thing\n";</code></pre><h2>DESCRIPTION</h2>
<p>Dancer::Timer provides Dancer with a timing object to clock operations. For example, you might want a logging that shows you when each operation happened (at what time) to determine how long each operation was in order to know where to focus on for possible bugs or perhaps unnecessary slowness.</p>
<p>Dancer uses Dancer::Timer in facilities that want to provide this for you. Any plugin author is more than welcome to use it as well.</p> <h2>ATTRIBUTES</h2> <h3>start_time</h3>
<p>Retains the starting time of the timer. The default value is when the object is created. It fetches that using &quot;gettimeofday&quot; from Time::HiRes.</p> <h2>METHODS</h2> <h3>init</h3>
<p>This method is called when &quot;-&gt;new()&quot; is called. It initializes the &quot;start_time&quot; attribute.</p> <h3>tick</h3>
<p>Creates a tick in the timer and returns the interval between the &quot;start_time&quot; and now.</p> <h3>to_string</h3>
<p>Same as &quot;tick&quot;, just more expressive.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
