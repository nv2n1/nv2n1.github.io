---
title: "Plack::Middleware::SimpleLogger(3)"
name: "plack-middleware-simplelogger"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-simplelogger/"
description: "Plack::Middleware::SimpleLogger – Simple logger that prints to psgi.errors"
---

<p>Plack::Middleware::SimpleLogger – Simple logger that prints to psgi.errors</p> <h2>SYNOPSIS</h2>
<pre><code>  enable "SimpleLogger", level =&gt; "warn";</code></pre><h2>DESCRIPTION</h2>
<p>SimpleLogger is a middleware component that formats the log message with information such as the time and PID and prints them to <i>psgi.errors</i> stream, which is mostly STDERR or server log output.</p> <h2>SEE ALSO</h2>
<p>Plack::Middleware::LogErrors, essentially the opposite of this module</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p>
