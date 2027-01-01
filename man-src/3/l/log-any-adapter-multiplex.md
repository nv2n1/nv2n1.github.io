---
title: "Log::Any::Adapter::Multiplex(3)"
name: "log-any-adapter-multiplex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any-adapter-multiplex/"
description: "Log::Any::Adapter::Multiplex – Adapter to use allow structured logging across other adapters"
---

<p>Log::Any::Adapter::Multiplex – Adapter to use allow structured logging across other adapters</p> <h2>VERSION</h2>
<p>version 1.720</p> <h2>SYNOPSIS</h2>
<pre><code>    Log::Any::Adapter-&gt;set(
        'Multiplex',
        adapters =&gt; {
            'Stdout' =&gt; [],
            'Stderr' =&gt; [ log_level =&gt; 'warn' ],
            ...
            $adapter =&gt; \@adapter_args
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This built-in Log::Any adapter provides a simple means of routing logs to multiple other Log::Any::Adapters.</p>
<p>Adapters receiving messages from this adapter can behave just like they are the only recipient of the log message. That means they can, for example, use &quot;Structured logging&quot; in Log::Any::Adapter::Development (or not).</p>
<p>&quot;adapters&quot; is a hashref whose keys should be adapters, and whose values are the arguments to pass those adapters on initialization.</p>
<p>Note that this differs from other loggers like Log::Dispatch, which will only provide its output modules a single string $message, and not the full &quot;Log context data&quot; in Log::Any.</p> <h2>SEE ALSO</h2>
<p>Log::Any, Log::Any::Adapter</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Doug Bell &lt;preaction@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>Stephen Thirlwall &lt;sdt@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Jonathan Swartz, David Golden, and Doug Bell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
