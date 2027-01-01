---
title: "Glib::Signal(3)"
name: "glib-signal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-signal/"
description: "Glib::Signal – Object customization and general purpose notification"
---

<p>Glib::Signal – Object customization and general purpose notification</p> <h2>DESCRIPTION</h2>
<p>This page describes some functions related to signals in Glib. Since most things you can do with signals are tied to Glib::Object instances, the majority of the signal functions are documented there.</p> <h3>Thread safety</h3>
<p>Some libraries, most notably GStreamer, sometimes invoke signal handlers from a foreign thread that has no Perl interpreter associated with it. When this happens, we have no choice but to hand the marshalling over to the main loop which in turn later wakes up the main thread and lets it handle the request. We cannot invoke the signal handler from the foreign thread since the Perl interpreter may not be used concurrently.</p>
<p>The downside to this approach is that the foreign thread is blocked until the main thread has finished executing the signal handler. This might lead to deadlocks. It might help in this case to wrap the crucial parts of the signal handler inside a Glib::Idle callback so that the signal handler can return directly.</p> <h2>METHODS</h2> <h3>integer = Glib-&gt;<b>install_exception_handler</b> ($func, $data=undef)</h3>
<ul> <li>$func (subroutine)</li> <li>$data (scalar)</li>
</ul>
<p>Install a subroutine to be executed when a signal emission traps an exception (a croak or die). <i>$func</i><i></i> should return boolean (true if the handler should remain installed) and expect to receive a single scalar. This scalar will be a private copy of $@ which the handler can mangle to its heart's content.</p>
<p>Returns an identifier that may be used with &quot;remove_exception_handler&quot;.</p>
<p>See gperl_install_exception_handler() in Glib::xsapi.</p> <h3>Glib-&gt;<b>remove_exception_handler</b> ($tag)</h3>
<dl> 
<dt>•</dt> 
<dd>$tag (integer)</dd>
</dl>
<p>Remove the exception handler identified by <i>$tag</i><i></i>, as returned by &quot;install_exception_handler&quot;. If <i></i><i>$tag</i><i></i> cannot be found, this does nothing.</p>
<p>WARNING: Do not call this function from within an exception handler. If you want to remove your handler during its execution just have it return false.</p>
<p>See gperl_remove_exception_handler() in Glib::xsapi.</p> <h2>ENUMS AND FLAGS</h2> <h3>flags Glib::SignalFlags</h3>
<ul> <li>'run-first' / 'G_SIGNAL_RUN_FIRST'</li> <li>'run-last' / 'G_SIGNAL_RUN_LAST'</li> <li>'run-cleanup' / 'G_SIGNAL_RUN_CLEANUP'</li> <li>'no-recurse' / 'G_SIGNAL_NO_RECURSE'</li> <li>'detailed' / 'G_SIGNAL_DETAILED'</li> <li>'action' / 'G_SIGNAL_ACTION'</li> <li>'no-hooks' / 'G_SIGNAL_NO_HOOKS'</li>
</ul> <h2>SEE ALSO</h2>
<p>Glib, Glib::Object</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
