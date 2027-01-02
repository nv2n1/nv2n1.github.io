---
title: "Log::ger::Format::MultilevelLog(3)"
name: "log-ger-format-multilevellog"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-ger-format-multilevellog/"
description: "Log::ger::Format::MultilevelLog – Create a log($LEVEL, ...) subroutine/method"
---

<p>Log::ger::Format::MultilevelLog – Create a log($LEVEL, ...) subroutine/method</p> <h2>VERSION</h2>
<p>version 0.042</p> <h2>SYNOPSIS</h2>
<p>To use for the current package:</p><pre><code> use Log::ger::Format MultilevelLog =&gt; (
     # sub_name =&gt; 'log_it',    # optional, defaults to 'log'
     # method_name =&gt; 'log_it', # optional, defaults to 'log'
     # exclusive =&gt; 1,          # optional, defaults to 0
 );
 use Log::ger;
 log('warn', 'This is a warning');
 log('debug', 'This is a debug, data is %s', $data);
 log_warn "This is also a warning"; # still available, unless you set exclusive to 1</code></pre><h2>DESCRIPTION</h2>
<p>The Log::ger default is to create separate &quot;log_LEVEL&quot; subroutine (or &quot;LEVEL&quot; methods) for each level, e.g. &quot;log_trace&quot; subroutine (or &quot;trace&quot; method), &quot;log_warn&quot; (or &quot;warn&quot;), and so on. But sometimes you might want a log routine that takes $level as the first argument. That is, instead of:</p>

<pre> log_warn('blah ...');
</pre>
<p>or:</p>

<pre> $log-&gt;debug('Blah: %s', $data);
</pre>
<p>you prefer:</p>

<pre> log('warn', 'blah ...');
</pre>
<p>or:</p>

<pre> $log-&gt;log('debug', 'Blah: %s', $data);
</pre>
<p>This format plugin can create such log routine for you.</p>
<p>Note: the multilevel log is slightly slower because of the extra argument and additional string level -&gt; numeric level conversion. See benchmarks in Bencher::Scenarios::Log::ger.</p>
<p>Note: the individual separate &quot;log_LEVEL&quot; subroutines (or &quot;LEVEL&quot; methods) are still installed, unless you specify configuration &quot;exclusive&quot; to true.</p> <h2>CONFIGURATION</h2> <h3>sub_name</h3>
<p>String. Defaults to &quot;log&quot;.</p> <h3>method_name</h3>
<p>String. Defaults to &quot;log&quot;.</p> <h3>exclusive</h3>
<p>Boolean. If set to true, will block the generation of the default &quot;log_LEVEL&quot; subroutines or &quot;LEVEL&quot; methods (e.g. &quot;log_warn&quot;, &quot;trace&quot;, ...).</p> <h2>SEE ALSO</h2>
<p>Log::ger::Format::HashArgs</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023, 2022, 2020, 2019, 2018, 2017 by perlancar &lt;perlancar@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
