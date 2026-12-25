---
title: "Net::DBus::Reactor(3)"
name: "net-dbus-reactor"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-reactor/"
description: "Net::DBus::Reactor – application event loop"
---

<p>Net::DBus::Reactor – application event loop</p> <h2>SYNOPSIS</h2>
<p>Create and run an event loop:</p><pre><code>   use Net::DBus::Reactor;
   my $reactor = Net::DBus::Reactor-&gt;main();
   $reactor-&gt;run();</code></pre><p>Manage some file handlers</p><pre><code>   $reactor-&gt;add_read($fd,
                      Net::DBus::Callback-&gt;new(method =&gt; sub {
                         my $fd = shift;
                         ...read some data...
                      }, args =&gt; [$fd]));
   $reactor-&gt;add_write($fd,
                       Net::DBus::Callback-&gt;new(method =&gt; sub {
                          my $fd = shift;
                          ...write some data...
                       }, args =&gt; [$fd]));</code></pre><p>Temporarily (dis|en)able a handle</p><pre><code>   # Disable
   $reactor-&gt;toggle_read($fd, 0);
   # Enable
   $reactor-&gt;toggle_read($fd, 1);</code></pre><p>Permanently remove a handle</p><pre><code>   $reactor-&gt;remove_read($fd);</code></pre><p>Manage a regular timeout every 100 milliseconds</p><pre><code>   my $timer = $reactor-&gt;add_timeout(100,
                                     Net::DBus::Callback-&gt;new(
              method =&gt; sub {
                 ...process the alarm...
              }));</code></pre><p>Temporarily (dis|en)able a timer</p><pre><code>   # Disable
   $reactor-&gt;toggle_timeout($timer, 0);
   # Enable
   $reactor-&gt;toggle_timeout($timer, 1);</code></pre><p>Permanently remove a timer</p><pre><code>   $reactor-&gt;remove_timeout($timer);</code></pre><p>Add a post-dispatch hook</p><pre><code>   my $hook = $reactor-&gt;add_hook(Net::DBus::Callback-&gt;new(
         method =&gt; sub {
            ... do some work...
         }));</code></pre><p>Remove a hook</p><pre><code>   $reactor-&gt;remove_hook($hook);</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a general purpose event loop for the purposes of multiplexing I/O events and timeouts in a single process. The underlying implementation is done using the select system call. File handles can be registered for monitoring on read, write and exception (out-of-band data) events. Timers can be registered to expire with a periodic frequency. These are implemented using the timeout parameter of the select system call. Since this parameter merely represents an upper bound on the amount of time the select system call is allowed to sleep, the actual period of the timers may vary. Under normal load this variance is typically 10 milliseconds. Finally, hooks may be registered which will be invoked on each iteration of the event loop (ie after processing the file events, or timeouts indicated by the select system call returning).</p> <h2>METHODS</h2>
<dl> 
<dt>my $reactor = Net::DBus::Reactor-&gt;<b>new()</b>;</dt> 
<dd>Creates a new event loop ready for monitoring file handles, or generating timeouts. Except in very unusual circumstances (examples of which I can't think up) it is not necessary or desriable to explicitly create new reactor instances. Instead call the main method to get a handle to the singleton instance.</dd> 
<dt>$reactor = Net::DBus::Reactor-&gt;main;</dt> 
<dd>Return a handle to the singleton instance of the reactor. This is the recommended way of getting hold of a reactor, since it removes the need for modules to pass around handles to their privately created reactors.</dd> 
<dt>$reactor-&gt;manage($connection);</dt> 
 
<dt>$reactor-&gt;manage($server);</dt> 
<dd>Registers a &quot;Net::DBus::Binding::Connection&quot; or &quot;Net::DBus::Binding::Server&quot; object for management by the event loop. This basically involves hooking up the watch &amp; timeout callbacks to the event loop. For connections it will also register a hook to invoke the &quot;dispatch&quot; method periodically.</dd> 
<dt>$reactor-&gt;<b>run()</b>;</dt> 
<dd>Starts the event loop monitoring any registered file handles and timeouts. At least one file handle, or timer must have been registered prior to running the reactor, otherwise it will immediately exit. The reactor will run until all registered file handles, or timeouts have been removed, or disabled. The reactor can be explicitly stopped by calling the &quot;shutdown&quot; method.</dd> 
<dt>$reactor-&gt;<b>shutdown()</b>;</dt> 
<dd>Explicitly shutdown the reactor after pending events have been processed.</dd> 
<dt>$reactor-&gt;<b>step()</b>;</dt> 
<dd>Perform one iteration of the event loop, going to sleep until an event occurs on a registered file handle, or a timeout occurrs. This method is generally not required in day-to-day use.</dd> 
<dt>$reactor-&gt;add_read($fd, $callback[, $status]);</dt> 
<dd>Registers a file handle for monitoring of read events. The $callback parameter specifies either a code reference to a subroutine, or an instance of the &quot;Net::DBus::Callback&quot; object to invoke each time an event occurs. The optional $status parameter is a boolean value to specify whether the watch is initially enabled.</dd> 
<dt>$reactor-&gt;add_write($fd, $callback[, $status]);</dt> 
<dd>Registers a file handle for monitoring of write events. The $callback parameter specifies either a code reference to a subroutine, or an instance of the &quot;Net::DBus::Callback&quot; object to invoke each time an event occurs. The optional $status parameter is a boolean value to specify whether the watch is initially enabled.</dd> 
<dt>$reactor-&gt;add_exception($fd, $callback[, $status]);</dt> 
<dd>Registers a file handle for monitoring of exception events. The $callback parameter specifies either a code reference to a subroutine, or an instance of the &quot;Net::DBus::Callback&quot; object to invoke each time an event occurs. The optional $status parameter is a boolean value to specify whether the watch is initially enabled.</dd> 
<dt>my $id = $reactor-&gt;add_timeout($interval, $callback, $status);</dt> 
<dd>Registers a new timeout to expire every $interval milliseconds. The $callback parameter specifies either a code reference to a subroutine, or an instance of the &quot;Net::DBus::Callback&quot; object to invoke each time the timeout expires. The optional $status parameter is a boolean value to specify whether the timeout is initially enabled. The return parameter is a unique identifier which can be used to later remove or disable the timeout.</dd> 
<dt>$reactor-&gt;remove_timeout($id);</dt> 
<dd>Removes a previously registered timeout specified by the $id parameter.</dd> 
<dt>$reactor-&gt;toggle_timeout($id, $status[, $interval]);</dt> 
<dd>Updates the state of a previously registered timeout specified by the $id parameter. The $status parameter specifies whether the timeout is to be enabled or disabled, while the optional $interval parameter can be used to change the period of the timeout.</dd> 
<dt>my $id = $reactor-&gt;add_hook($callback[, $status]);</dt> 
<dd>Registers a new hook to be fired on each iteration of the event loop. The $callback parameter specifies either a code reference to a subroutine, or an instance of the &quot;Net::DBus::Callback&quot; class to invoke. The $status parameter determines whether the hook is initially enabled, or disabled. The return parameter is a unique id which should be used to later remove, or disable the hook.</dd> 
<dt>$reactor-&gt;remove_hook($id)</dt> 
<dd>Removes the previously registered hook identified by $id.</dd> 
<dt>$reactor-&gt;toggle_hook($id, $status)</dt> 
<dd>Updates the status of the previously registered hook identified by $id. The $status parameter determines whether the hook is to be enabled or disabled.</dd> 
<dt>$reactor-&gt;remove_read($fd);</dt> 
 
<dt>$reactor-&gt;remove_write($fd);</dt> 
 
<dt>$reactor-&gt;remove_exception($fd);</dt> 
<dd>Removes a watch on the file handle $fd.</dd> 
<dt>$reactor-&gt;toggle_read($fd, $status);</dt> 
 
<dt>$reactor-&gt;toggle_write($fd, $status);</dt> 
 
<dt>$reactor-&gt;toggle_exception($fd, $status);</dt> 
<dd>Updates the status of a watch on the file handle $fd. The $status parameter species whether the watch is to be enabled or disabled.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::DBus::Callback, Net::DBus::Connection, Net::DBus::Server</p> <h2>AUTHOR</h2>
<p>Daniel Berrange &lt;dan@berrange.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2011 by Daniel Berrange</p>
