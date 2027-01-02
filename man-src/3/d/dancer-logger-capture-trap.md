---
title: "Dancer::Logger::Capture::Trap(3)"
name: "dancer-logger-capture-trap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-logger-capture-trap/"
description: "Dancer::Logger::Capture::Trap – a place to store captured Dancer logs"
---

<p>Dancer::Logger::Capture::Trap – a place to store captured Dancer logs</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    my $trap = Dancer::Logger::Capture::Trap-&gt;new;
    $trap-&gt;store( $level, $message );
    my $logs = $trap-&gt;read;</code></pre><h2>DESCRIPTION</h2>
<p>This is a place to store and retrieve capture Dancer logs used by Dancer::Logger::Capture.</p> <h3>Methods</h3>
<p><i>new</i></p>
<p><i>store</i></p>

<pre>    $trap-&gt;store($level, $message);
</pre>
<p>Stores a log $message and its $level.</p>
<p><i>read</i></p>

<pre>    my $logs = $trap-&gt;read;
</pre>
<p>Returns the logs stored as an array ref and clears the storage.</p>
<p>For example...</p>

<pre>    [{ level =&gt; &quot;warning&quot;, message =&gt; &quot;Danger! Warning! Dancer!&quot; },
     { level =&gt; &quot;error&quot;,   message =&gt; &quot;You fail forever&quot; }
    ];
</pre> <h2>SEE ALSO</h2>
<p>Dancer::Logger::Capture</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
