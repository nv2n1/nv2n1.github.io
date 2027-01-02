---
title: "Log::Dispatch::Null(3)"
name: "log-dispatch-null"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-null/"
description: "Log::Dispatch::Null – Object that accepts messages and does nothing"
---

<p>Log::Dispatch::Null – Object that accepts messages and does nothing</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  my $null
      = Log::Dispatch-&gt;new( outputs =&gt; [ [ 'Null', min_level =&gt; 'debug' ] ] );
  $null-&gt;emerg( "I've fallen and I can't get up" );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a null logging object. Messages can be sent to the object but it does nothing with them.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
