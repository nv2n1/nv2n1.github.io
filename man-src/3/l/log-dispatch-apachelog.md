---
title: "Log::Dispatch::ApacheLog(3)"
name: "log-dispatch-apachelog"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-apachelog/"
description: "Log::Dispatch::ApacheLog – Object for logging to Apache::Log objects"
---

<p>Log::Dispatch::ApacheLog – Object for logging to Apache::Log objects</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  my $log = Log::Dispatch-&gt;new(
      outputs =&gt; [
          [ 'ApacheLog', apache =&gt; $r ],
      ],
  );
  $log-&gt;emerg('Kaboom');</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to pass messages to Apache's log object, represented by the Apache::Log class.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor takes the following parameters in addition to the standard parameters documented in Log::Dispatch::Output:</p>
<dl> 
<dt>•</dt> 
<dd>apache ($) <p>An object of either the Apache or Apache::Server classes. Required.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
