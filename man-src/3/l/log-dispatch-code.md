---
title: "Log::Dispatch::Code(3)"
name: "log-dispatch-code"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-code/"
description: "Log::Dispatch::Code – Object for logging to a subroutine reference"
---

<p>Log::Dispatch::Code – Object for logging to a subroutine reference</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  my $log = Log::Dispatch-&gt;new(
      outputs =&gt; [
          [
              'Code',
              min_level =&gt; 'emerg',
              code      =&gt; \&amp;_log_it,
          ],
      ]
  );
  sub _log_it {
      my %p = @_;
      warn $p{message};
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module supplies a simple object for logging to a subroutine reference.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor takes the following parameters in addition to the standard parameters documented in Log::Dispatch::Output:</p>
<dl> 
<dt>•</dt> 
<dd>code ($) <p>The subroutine reference.</p> </dd>
</dl> <h2>HOW IT WORKS</h2>
<p>The subroutine you provide will be called with a hash of named arguments. The two arguments are:</p>
<ul> <li>level <p>The log level of the message. This will be a string like &quot;info&quot; or &quot;error&quot;.</p> </li> <li>message <p>The message being logged.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
