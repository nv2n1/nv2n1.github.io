---
title: "Event::RPC::Logger(3)"
name: "event-rpc-logger"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-rpc-logger/"
description: "Event::RPC::Logger – Logging facility for Event::RPC"
---

<p>Event::RPC::Logger – Logging facility for Event::RPC</p> <h2>SYNOPSIS</h2>
<pre><code>  use Event::RPC::Server;
  use Event::RPC::Logger;
  
  my $server = Event::RPC::Server-&gt;new (
      ...
      logger =&gt; Event::RPC::Logger-&gt;new(
          filename  =&gt; "/var/log/myserver.log",
          fh_lref   =&gt; [ $fh, $sock ],
          min_level =&gt; 2,
      ),
      ...
  );
  $server-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements a simple logging facility for the Event::RPC framework. Log messages may be written to a specific file and/or a bunch of filehandles, which may be sockets as well.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>This is a list of options you can pass to the <b>new()</b> constructor:</p>
<dl> 
<dt><b>filename</b></dt> 
<dd>All log messages are appended to this file.</dd> 
<dt><b>fh_lref</b></dt> 
<dd>All log messages are printed into this list of filehandles.</dd> 
<dt><b>min_level</b></dt> 
<dd>This is the minimum log level. Output of messages with a lower level is suppressed. This option may be altered using <b>set_min_level()</b> even in a running server.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$logger-&gt;<b>log</b> ( [$level, ] $msg )</dt> 
<dd>The <b>log()</b> method does the actual logging. Called with one argument the messages gets the default level of 1. With two argumens the first is the level for the message.</dd> 
<dt>$logger-&gt;<b>add_fh</b> ( $fh )</dt> 
<dd>This adds a filehandle to the internal list of filhandles all log messages are written to.</dd> 
<dt>$logger-&gt;<b>remove_fh</b> ( $fh )</dt> 
<dd>Removes a filehandle.</dd>
</dl> <h2>AUTHORS</h2>
<pre>  Jörn Reder &lt;joern AT zyn.de&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2015 by Jörn Reder &lt;joern AT zyn.de&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
