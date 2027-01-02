---
title: "Log::Report::DBIC::Profiler(3)"
name: "log-report-dbic-profiler"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-dbic-profiler/"
description: "Log::Report::DBIC::Profiler – query profiler for DBIx::Class"
---

<p>Log::Report::DBIC::Profiler – query profiler for DBIx::Class</p> <h2>INHERITANCE</h2>
<pre> Log::Report::DBIC::Profiler
   is a DBIx::Class::Storage::Statistics
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Report::DBIC::Profiler;
  $schema-&gt;storage-&gt;debugobj(Log::Report::DBIC::Profiler-&gt;new);
  $schema-&gt;storage-&gt;debug(1);
  # And maybe (if no exceptions expected from DBIC)
  $schema-&gt;exception_action(sub { panic @_ });
  # Log to syslog
  use Log::Report;
  dispatcher SYSLOG =&gt; 'myapp',
    identity =&gt; 'myapp',
    facility =&gt; 'local0',
    flags    =&gt; "pid ndelay nowait",
    mode     =&gt; 'DEBUG';</code></pre><h2>DESCRIPTION</h2>
<p>This profile will log DBIx::Class queries via Log::Report to a selected back-end (via a dispatcher, see Log::Report::Dispatcher)</p> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
