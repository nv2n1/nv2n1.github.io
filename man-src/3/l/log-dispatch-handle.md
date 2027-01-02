---
title: "Log::Dispatch::Handle(3)"
name: "log-dispatch-handle"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-handle/"
description: "Log::Dispatch::Handle – Object for logging to IO::Handle classes"
---

<p>Log::Dispatch::Handle – Object for logging to IO::Handle classes</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  my $log = Log::Dispatch-&gt;new(
      outputs =&gt; [
          [
              'Handle',
              min_level =&gt; 'emerg',
              handle    =&gt; $io_socket_object,
          ],
      ]
  );
  $log-&gt;emerg('I am the Lizard King!');</code></pre><h2>DESCRIPTION</h2>
<p>This module supplies a very simple object for logging to some sort of handle object. Basically, anything that implements a &quot;print()&quot; method can be passed the object constructor and it should work.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor takes the following parameters in addition to the standard parameters documented in Log::Dispatch::Output:</p>
<dl> 
<dt>•</dt> 
<dd>handle ($) <p>The handle object. This object must implement a &quot;print()&quot; method.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
