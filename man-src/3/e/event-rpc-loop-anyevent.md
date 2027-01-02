---
title: "Event::RPC::Loop::AnyEvent(3)"
name: "event-rpc-loop-anyevent"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-rpc-loop-anyevent/"
description: "Event::RPC::Loop::AnyEvent – AnyEvent mainloop for Event::RPC"
---

<p>Event::RPC::Loop::AnyEvent – AnyEvent mainloop for Event::RPC</p> <h2>SYNOPSIS</h2>
<pre><code>  use Event::RPC::Server;
  use Event::RPC::Loop::AnyEvent;
  
  my $server = Event::RPC::Server-&gt;new (
      ...
      loop =&gt; Event::RPC::Loop::AnyEvent-&gt;new(),
      ...
  );
  $server-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements a mainloop using AnyEvent for the Event::RPC::Server module. It implements the interface of Event::RPC::Loop. Please refer to the manpage of Event::RPC::Loop for details.</p> <h2>AUTHORS</h2>
<pre>  Jörn Reder &lt;joern AT zyn.de&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2015 by Jörn Reder &lt;joern AT zyn.de&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
