---
title: "MojoX::Log::Report(3)"
name: "mojox-log-report"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojox-log-report/"
description: "MojoX::Log::Report – divert log messages into Log::Report"
---

<p>MojoX::Log::Report – divert log messages into Log::Report</p> <h2>INHERITANCE</h2>
<pre> MojoX::Log::Report
   is a Mojo::Log
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use MojoX::Log::Report;
  my $log = MojoX::Log::Report-&gt;new(%options);
  $app-&gt;log($log);  # install logger in the Mojo::App</code></pre><h2>DESCRIPTION</h2>
<p>[Included since Log::Report v1.00] Mojo likes to log messages directly into a file, by default. Log::Report constructs a Log::Report::Exception object first.</p>
<p>Be aware that this extension does catch the messages to be logged, but that the dispatching of the error follows a different route now. For instance, you cannot use $ENV{MOJO_LOG_LEVEL} to control the output level, but you need to use <b>Log::Report::dispatcher()</b> action &quot;mode&quot;.</p>
<p>Mojo defines five &quot;levels&quot; of messages, which map onto Log::Report's reasons this way:</p>

<pre>  debug  TRACE
  info   INFO
  warn   WARNING
  error  ERROR
  fatal  ALERT
</pre> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited %options &quot;path&quot; and &quot;level&quot; are ignored.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
