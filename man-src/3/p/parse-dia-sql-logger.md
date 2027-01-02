---
title: "Parse::Dia::SQL::Logger(3)"
name: "parse-dia-sql-logger"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dia-sql-logger/"
description: "Parse::Dia::SQL::Logger – Wrapper for Log::Log4perl"
---

<p>Parse::Dia::SQL::Logger – Wrapper for Log::Log4perl</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::Dia::SQL::Logger;
    my $logger = Parse::Dia::SQL::Logger::-&gt;new(loglevel =&gt; 'INFO');
    my $log = $logger-&gt;get_logger(__PACKAGE__);
    $log-&gt;error('error');
    $log-&gt;info('info');</code></pre><h2>DESCRIPTION</h2>
<p>This module is a wrapper around Log::Log4perl.</p> <h3>new</h3>
<p>The constructor.</p> <h3>get_logger</h3>
<pre>  Return logger singleton object.
</pre> <h3>log_off</h3>
<p>Decrease log level on all appenders. 1</p> <h3>log_on</h3>
<p>Increase log level on all appenders.</p>
