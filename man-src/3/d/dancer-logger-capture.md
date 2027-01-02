---
title: "Dancer::Logger::Capture(3)"
name: "dancer-logger-capture"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-logger-capture/"
description: "Dancer::Logger::Capture – Capture dancer logs"
---

<p>Dancer::Logger::Capture – Capture dancer logs</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    set logger =&gt; "capture";
    my $trap = Dancer::Logger::Capture-&gt;trap;
    my $logs = $trap-&gt;read;</code></pre><h2>DESCRIPTION</h2>
<p>This is a logger class for Dancer which captures all logs to an object.</p>
<p>Its primary purpose is for testing.</p> <h3>Methods</h3>
<p><i>trap</i></p>
<p>Returns the Dancer::Logger::Capture::Trap object used to capture and read logs.</p> <h2>EXAMPLE</h2>
<pre>    use Test::More import =&gt; ['!pass'], tests =&gt; 2;
    use Dancer;
    set logger =&gt; 'capture';
    warning &quot;Danger!  Warning!&quot;;
    debug   &quot;I like pie.&quot;;
    my $trap = Dancer::Logger::Capture-&gt;trap;
    is_deeply $trap-&gt;read, [
        { level =&gt; &quot;warning&quot;, message =&gt; &quot;Danger!  Warning!&quot; },
        { level =&gt; &quot;debug&quot;,   message =&gt; &quot;I like pie.&quot;, }
    ];
    # each call to read cleans the trap
    is_deeply $trap-&gt;read, [];
</pre> <h2>SEE ALSO</h2>
<p>Dancer::Logger, Dancer::Logger::Capture::Trap</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
