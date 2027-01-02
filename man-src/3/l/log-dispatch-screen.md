---
title: "Log::Dispatch::Screen(3)"
name: "log-dispatch-screen"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-screen/"
description: "Log::Dispatch::Screen – Object for logging to the screen"
---

<p>Log::Dispatch::Screen – Object for logging to the screen</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  my $log = Log::Dispatch-&gt;new(
      outputs =&gt; [
          [
              'Screen',
              min_level =&gt; 'debug',
              stderr    =&gt; 1,
              newline   =&gt; 1
          ]
      ],
  );
  $log-&gt;alert("I'm searching the city for sci-fi wasabi");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an object for logging to the screen (really &quot;STDOUT&quot; or &quot;STDERR&quot;).</p>
<p>Note that a newline will <i>not</i> be added automatically at the end of a message by default. To do that, pass &quot;newline =&gt; 1&quot;.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor takes the following parameters in addition to the standard parameters documented in Log::Dispatch::Output:</p>
<ul> <li>stderr (0 or 1) <p>Indicates whether or not logging information should go to &quot;STDERR&quot;. If false, logging information is printed to &quot;STDOUT&quot; instead.</p> <p>This defaults to true.</p> </li> <li>utf8 (0 or 1) <p>If this is true, then the output will be encoded using the UTF-8 encoding. If you have <i>already</i> applied an encoding layer to the relevant filehandle, &quot;STDOUT&quot; or &quot;STDERR&quot;, then your output will end up double-encoded if this is true.</p> <p>This defaults to false.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
