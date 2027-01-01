---
title: "Sys::Virt::EventImpl(3)"
name: "sys-virt-eventimpl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-eventimpl/"
description: "Sys::Virt::EventImpl – Event loop implementation parent class"
---

<p>Sys::Virt::EventImpl – Event loop implementation parent class</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::EventImpl&quot; module represents the contract for integrating libvirt with an event loop. This package is abstract and intended to be subclassed to provide an actual implementation.</p>
<p>This module is new in 9.5.0. To use this module while also supporting pre-9.5.0 versions, could may consider the code below to set up inheritance.</p>

<pre>  package YourImpl;
  use strict;
  use warnings;
  BEGIN {
    if (require Sys::Virt::EventImpl) {
       eval &quot;use parent 'Sys::Virt::EventImpl';&quot;;
    }
    else {
       eval &quot;use parent 'Sys::Virt::Event';&quot;;
    }
  }
</pre> <h2>EVENT LOOP IMPLEMENTATION</h2>
<p>When implementing an event loop, the implementation must be a sub-class of the &quot;Sys::Virt::EventImpl&quot; class. It must override these functions:</p>
<dl> 
<dt>my $watch_id = $self-&gt;add_handle( $fd, $events, $callback, $opaque, $ff )</dt> 
<dd>Registers $callback to be invoked for $events on $fd. Use &quot;_run_handle_callback&quot; to do the actual invocation from the event loop (see &quot;Callback helpers&quot; below). <p>Next to the events explicitly indicated by $events, &quot;Sys::Virt::Event::HANDLE_ERROR&quot; and &quot;Sys::Virt::Event::HANDLE_HANGUP&quot; should <i>always</i> trigger the callback.</p> <p>Returns a positive integer $watch_id or -1 on error.</p> </dd> 
<dt>$self-&gt;update_handle($watch_id, $events)</dt> 
<dd>Replaces the events currencly triggering $watch_id with $events.</dd> 
<dt>my $ret = $self-&gt;remove_handle($watch_id)</dt> 
<dd>Removes the $callback from the $fd. <p>Returns 0 on success or -1 on failure.</p> <p><b>IMPORTANT</b> This should also make sure that &quot;_free_callback_opaque&quot; is called <i>after</i> this function has been executed: not doing so will prevent the connection from being garbage collected.</p> </dd> 
<dt>my $timer_id = $self-&gt;add_timeout($frequency, $callback, $opaque, $ff)</dt> 
 
<dt>$self-&gt;update_timeout($timer_id, $frequency)</dt> 
<dd>Replaces the interval on the timer with $frequency.</dd> 
<dt>my $ret = $self-&gt;remove_timeout($timer_id)</dt> 
<dd>Discards the timer. <p>Returns 0 on success or -1 on failure.</p> <p><b>IMPORTANT</b> This should also make sure that &quot;_free_callback_opaque&quot; is called <i>after</i> this function has been executed: not doing so will prevent the connection from being garbage collected.</p> </dd>
</dl> <h3>Callback helpers</h3>
<dl> 
<dt>$self-&gt;_run_handle_callback($watch_id, $fd, $events, $cb, $opaque)</dt> 
<dd>A helper method for executing a callback in response to one of more $events on the file handle $fd. The $watch number is the unique identifier associated with the file descriptor. The $cb and $opaque parameters are the callback and data registered for the handle.</dd> 
<dt>$self-&gt;_run_timeout_callback($timer_id, $cb, $opaque)</dt> 
<dd>A helper method for executing a callback in response to the expiry of a timeout identified by $timer. The $cb and $opaque parameters are the callback and data registered for the timeout.</dd> 
<dt>$self-&gt;_free_callback_opaque($ff, $opaque)</dt> 
<dd>A helper method for freeing the data associated with a callback. The $ff and $opaque parameters are the callback and data registered for the handle/timeout. <p><b>IMPORTANT</b> This helper must be called outside of any callbacks; that is <i>after</i> the &quot;remove_handle&quot; or &quot;remove_timeout&quot; callbacks complete.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2009 Red Hat Copyright (C) 2006-2009 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, &quot;http://libvirt.org&quot;</p>
