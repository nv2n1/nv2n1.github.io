---
title: "Glib::MainLoop(3)"
name: "glib-mainloop"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-mainloop/"
description: "Glib::MainLoop – An event source manager"
---

<p>Glib::MainLoop – An event source manager</p> <h2>DESCRIPTION</h2>
<p>Event-driven programs need some sort of loop which watches for events and launches the appropriate actions. Glib::MainLoop provides this functionality.</p>
<p>Mainloops have context, provided by the MainContext object. For the most part you can use the default context (see &quot;default&quot;), but if you want to create a subcontext for a nested loop which doesn't have the same event sources, etc, you can.</p>
<p>Event sources, attached to main contexts, watch for events to happen, and launch appropriate actions. Glib provides a few ready-made event sources, the Glib::Timeout, Glib::Idle, and io watch (&quot;Glib::IO-&gt;add_watch&quot;).</p>
<p>Under the hood, Gtk+ adds event sources for GdkEvents to dispatch events to your widgets. In fact, Gtk2 provides an abstraction of Glib::MainLoop (See &quot;Gtk2-&gt;main&quot; and friends), so you may rarely have cause to use Glib::MainLoop directly.</p>
<p>Note: As of version 1.080, the Glib module uses a custom event source to ensure that perl's safe signal handling and the glib polling event loop play nicely together. It is no longer necessary to install a timeout to ensure that async signals get handled in a timely manner.</p> <h2>CONSTANTS</h2>
<p>&quot;SOURCE_REMOVE&quot; and &quot;SOURCE_CONTINUE&quot; are designed for use as the return values from timeout, idle and I/O watch source functions. They return true to keep running or false to remove themselves. These constants can help you get that the right way around.</p>

<pre>    Glib::SOURCE_CONTINUE     # true
    Glib::SOURCE_REMOVE       # false
</pre> <h2>METHODS</h2> <h3>maincontext thingamabob = Glib::MainContext-&gt;<b>new</b></h3> <h3>mainloop = Glib::MainLoop-&gt;<b>new</b> ($context=undef, $is_running=FALSE)</h3>
<ul> <li>$context (Glib::MainContext thingamabob)</li> <li>$is_running (boolean)</li>
</ul> <h3>integer = Glib::Timeout-&gt;<b>add</b> ($interval, $callback, $data=undef, $priority=G_PRIORITY_DEFAULT)</h3>
<ul> <li>$interval (integer) number of milliseconds</li> <li>$callback (subroutine)</li> <li>$data (scalar)</li> <li>$priority (integer)</li>
</ul>
<p>Run <i>$callback</i><i></i> every <i></i><i>$interval</i><i></i> milliseconds until <i></i><i>$callback</i><i></i> returns false. Returns a source id which may be used with &quot;Glib::Source-&gt;remove&quot;. Note that a mainloop must be active for the timeout to execute.</p> <h3>integer = Glib::Idle-&gt;<b>add</b> ($callback, $data=undef, $priority=G_PRIORITY_DEFAULT_IDLE)</h3>
<ul> <li>$callback (subroutine)</li> <li>$data (scalar)</li> <li>$priority (integer)</li>
</ul>
<p>Run <i>$callback</i><i></i> when the mainloop is idle. If <i></i><i>$callback</i><i></i> returns false, it will uninstall itself, otherwise, it will run again at the next idle iteration. Returns a source id which may be used with &quot;Glib::Source-&gt;remove&quot;.</p> <h3>integer = Glib::Timeout-&gt;<b>add_seconds</b> ($interval, $callback, $data=undef, $priority=G_PRIORITY_DEFAULT)</h3>
<ul> <li>$interval (integer)</li> <li>$callback (scalar)</li> <li>$data (scalar)</li> <li>$priority (integer)</li>
</ul>
<p>Since: glib 2.14</p> <h3>integer = Glib::IO-&gt;<b>add_watch</b> ($fd, $condition, $callback, $data=undef, $priority=G_PRIORITY_DEFAULT)</h3>
<ul> <li>$fd (integer) file descriptor, e.g. fileno($filehandle)</li> <li>$condition (Glib::IOCondition)</li> <li>$callback (subroutine)</li> <li>$data (scalar)</li> <li>$priority (integer)</li>
</ul>
<p>Run <i>$callback</i><i></i> when there is an event on <i></i><i>$fd</i><i></i> that matches <i></i><i>$condition</i><i></i>. The watch uninstalls itself if <i></i><i>$callback</i><i></i> returns false. Returns a source id that may be used with &quot;Glib::Source-&gt;remove&quot;.</p>
<p>Glib's IO channels serve the same basic purpose as Perl's file handles, so for the most part you don't see GIOChannels in Perl. The IO watch integrates IO operations with the main loop, which Perl file handles don't do. For various reasons, this function requires raw file descriptors, not full file handles. See &quot;fileno&quot; in perlfunc.</p> <h3>maincontext thingamabob = $loop-&gt;<b>get_context</b></h3> <h3>maincontext thingamabob = Glib::MainContext-&gt;<b>default</b></h3> <h3>boolean = $context-&gt;<b>is_owner</b></h3>
<p>Since: glib 2.12</p> <h3>boolean = $loop-&gt;<b>is_running</b></h3> <h3>boolean = $context-&gt;<b>iteration</b> ($may_block)</h3>
<dl> 
<dt>•</dt> 
<dd>$may_block (boolean)</dd>
</dl> <h3>integer = Glib::main_depth</h3>
<p>Find the current main loop recursion level. This is handy in fringe situations, but those are very rare; see the C API reference for a more in-depth discussion.</p>
<p>Since: glib 2.4</p> <h3>boolean = $context-&gt;<b>pending</b></h3> <h3>$loop-&gt;<b>quit</b></h3> <h3>boolean = Glib::Source-&gt;<b>remove</b> ($tag)</h3>
<dl> 
<dt>•</dt> 
<dd>$tag (integer)</dd>
</dl>
<p>Remove an event source. <i>$tag</i><i></i> is the number returned by things like &quot;Glib::Timeout-&gt;add&quot;, &quot;Glib::Idle-&gt;add&quot;, and &quot;Glib::IO-&gt;add_watch&quot;.</p> <h3>$loop-&gt;<b>run</b></h3> <h3>integer = Glib::Child-&gt;<b>watch_add</b> ($pid, $callback, $data=undef, $priority=G_PRIORITY_DEFAULT)</h3>
<ul> <li>$pid (integer) child process ID</li> <li>$callback (subroutine)</li> <li>$data (scalar)</li> <li>$priority (integer)</li>
</ul>
<p>Add a source to the default main context which will call</p>

<pre>    &amp;$callback ($pid, $waitstatus, $data)
</pre>
<p>when child process $pid terminates. The return value is a source id which can be used with &quot;Glib::Source-&gt;remove&quot;. When the callback is made the source is removed automatically.</p>
<p>In a non-threaded program Glib implements this source by installing a SIGCHLD handler. Don't change $SIG{CHLD} in Perl or the callback will never run.</p>
<p>Since: glib 2.4</p> <h2>ENUMS AND FLAGS</h2> <h3>flags Glib::IOCondition</h3>
<ul> <li>'in' / 'G_IO_IN'</li> <li>'out' / 'G_IO_OUT'</li> <li>'pri' / 'G_IO_PRI'</li> <li>'err' / 'G_IO_ERR'</li> <li>'hup' / 'G_IO_HUP'</li> <li>'nval' / 'G_IO_NVAL'</li>
</ul> <h2>SEE ALSO</h2>
<p>Glib</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
