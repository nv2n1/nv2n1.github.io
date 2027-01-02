---
title: "Event::RPC::Loop(3)"
name: "event-rpc-loop"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-rpc-loop/"
description: "Event::RPC::Loop – Mainloop Abstraction layer for Event::RPC"
---

<p>Event::RPC::Loop – Mainloop Abstraction layer for Event::RPC</p> <h2>SYNOPSIS</h2>
<pre><code>  use Event::RPC::Server;
  use Event::RPC::Loop::Glib;
  
  my $server = Event::RPC::Server-&gt;new (
      ...
      loop =&gt; Event::RPC::Loop::Glib-&gt;new(),
      ...
  );
  $server-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>This modules defines the interface of Event::RPC's mainloop abstraction layer. It's a virtual class all mainloop modules should inherit from.</p> <h2>INTERFACE</h2>
<p>The following methods need to be implemented:</p>
<dl> 
<dt>$loop-&gt;<b>enter</b> ()</dt> 
<dd>Enter resp. start a mainloop.</dd> 
<dt>$loop-&gt;<b>leave</b> ()</dt> 
<dd>Leave the mainloop, which was started with the <b>enter()</b> method.</dd> 
<dt>$watcher = $loop-&gt;<b>add_io_watcher</b> ( %options )</dt> 
<dd>Add an I/O watcher. Options are passed as a hash of key/value pairs. The following options are known:</dd>
</dl> <dl> 
<dt><b>fh</b></dt> 
<dd>The filehandle to be watched.</dd> 
<dt><b>cb</b></dt> 
<dd>This callback is called, without any parameters, if an event occurred on the filehandle above.</dd> 
<dt><b>desc</b></dt> 
<dd>A description of the watcher. Not necessarily implemented by all modules, so it may be ignored.</dd> 
<dt><b>poll</b></dt> 
<dd>Either 'r', if your program reads from the filehandle, or 'w' if it writes to it.</dd>
</dl> <p>A watcher object is returned. What this exactly is depends on the implementation, so you can't do anything useful with it besides passing it back to <b>del_io_watcher()</b>.</p> <dl> 
<dt>$loop-&gt;<b>del_io_watcher</b> ( $watcher )</dt> 
<dd>Deletes an I/O watcher which was added with $loop-&gt;<b>add_io_watcher()</b>.</dd> 
<dt>$timer = $loop-&gt;<b>add_timer</b> ( %options )</dt> 
<dd>This sets a timer, a subroutine called after a specific timeout or on a regularly basis with a fixed time interval. <p>Options are passed as a hash of key/value pairs. The following options are known:</p> </dd>
</dl> <dl> 
<dt><b>interval</b></dt> 
<dd>A time interval in seconds, may be fractional.</dd> 
<dt><b>after</b></dt> 
<dd>Callback is called once after this amount of seconds, may be fractional.</dd> 
<dt><b>cb</b></dt> 
<dd>The callback.</dd> 
<dt><b>desc</b></dt> 
<dd>A description of the timer. Not necessarily implemented by all modules, so it may be ignored.</dd>
</dl> <p>A timer object is returned. What this exactly is depends on the implementation, so you can't do anything useful with it besides passing it back to <b>del_io_timer()</b>.</p> <dl> 
<dt>$loop-&gt;<b>del_timer</b> ( $timer )</dt> 
<dd>Deletes a timer which was added with $loop-&gt;<b>add_timer()</b>.</dd>
</dl> <h2>DIRECT USAGE IN YOUR SERVER</h2>
<p>You may use the methods of Event::RPC::Loop by yourself if you like. This way your program keeps independent of the actual mainloop module in use, if the simplified interface of Event::RPC::Loop is sufficient for you.</p>
<p>In your server program you access the actual mainloop object this way:</p>

<pre>  my $loop = Event::RPC::Server-&gt;instance-&gt;get_loop;
</pre>
<p>Naturally nothing speaks against making your program to work only with a specific mainloop implementation, if you need its features. In that case you may use the corresponding API directly (e.g. of Event or Glib), no need to access it through Event::RPC::Loop.</p> <h2>AUTHORS</h2>
<pre>  Jörn Reder &lt;joern AT zyn.de&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2015 by Jörn Reder &lt;joern AT zyn.de&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
