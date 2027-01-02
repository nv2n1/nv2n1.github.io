---
title: "Log::Report::Dispatcher::Perl(3)"
name: "log-report-dispatcher-perl"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-dispatcher-perl/"
description: "Log::Report::Dispatcher::Perl – send messages to die and warn"
---

<p>Log::Report::Dispatcher::Perl – send messages to die and warn</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Dispatcher::Perl
   is a Log::Report::Dispatcher
</pre> <h2>SYNOPSIS</h2>
<pre><code>  dispatcher Log::Report::Dispatcher::Perl =&gt; 'default',
    accept =&gt; 'NOTICE-';
  # close the default dispatcher
  dispatcher close =&gt; 'default';</code></pre><h2>DESCRIPTION</h2>
<p>Ventilate the problem reports via the standard Perl error mechanisms: die(), warn(), and print(). There can be only one such dispatcher (per thread), because once die() is called, we are not able to return. Therefore, this dispatcher will always be called last.</p>
<p>In the early releases of Log::Report, it tried to simulate the behavior of warn and die using STDERR and exit; however: that is not possible.</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Dispatcher.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Dispatcher.</p> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Log::Report::Dispatcher.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Perl does not support charset $cs</dt> 
<dd>Cast by new()</dd> 
<dt>Alert: cannot use class $backend:\n$@: $!</dt> 
<dd>Cast by new()</dd> 
<dt>Error: illegal format_reason '$format' for dispatcher</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
