---
title: "Sys::Virt::Event(3)"
name: "sys-virt-event"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-event/"
description: "Sys::Virt::Event – Event loop access"
---

<p>Sys::Virt::Event – Event loop access</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::Event&quot; module represents the contract for integrating libvirt with an event loop. This package is abstract and intended to be subclassed to provide an actual implementation.</p> <h2>DEPRECATED FUNCTIONALITY</h2>
<p>Event loop implementations used to be required to be instances of sub-classes of &quot;Sys::Virt::Event&quot;. Instead, they are now required to inherit from &quot;Sys::Virt::EventImpl&quot;. For backward compatibility with versions 9.4 and older, inheriting from &quot;Sys::Virt::Event&quot; is still supported, but will be removed mid 2025.</p> <h2>METHODS</h2>
<dl> 
<dt><b>register_default()</b></dt> 
<dd>Register the default libvirt event loop implementation</dd> 
<dt><b>run_default()</b></dt> 
<dd>Run a single iteration of the default event loop implementation</dd> 
<dt>register($impl)</dt> 
<dd>Register an event loop implementation. The implementation should be a instance of a sub-class of the &quot;Sys::Virt::EventImpl&quot; package. See the section &quot;EVENT LOOP IMPLEMENTATION&quot; below for more information.</dd> 
<dt>my $watch = Sys::Virt::Event::add_handle($fd, $events, $coderef)</dt> 
<dd>Adds a watch on the file descriptor $fd for the events $events which is a mask of the FILE HANDLE EVENTS constants listed later. The $coderef parameter is a subroutine to invoke when an event is triggered. The subroutine will be passed three parameters, the watch identifier, the file descriptor and the event mask. This method returns the watch identifier which can be used to update or remove the watch</dd> 
<dt>Sys::Virt::Event::update_handle($watch, $events)</dt> 
<dd>Update the event mask for the file descriptor watch $watch to use the events $events.</dd> 
<dt>Sys::Virt::Event::remove_handle($watch)</dt> 
<dd>Remove the event mask for the file descriptor watch $watch.</dd> 
<dt>my $timer = Sys::Virt::Event::add_timeout($frequency, $coderef, $opaque)</dt> 
<dd>Adds a timeout to trigger with $frequency milliseconds interval. The $coderef parameter is a subroutine to invoke when an event is triggered. The subroutine will be passed one parameter, the timer identifier. This method returns the timer identifier which can be used to update or remove the timer</dd> 
<dt>Sys::Virt::Event::update_timeout($timer, $frequency)</dt> 
<dd>Update the timeout $timer to have the frequency $frequency milliseconds. The values 0 and -1 have special meaning. The value 0 wants the callback to be invoked on each event loop iteration, where -1 stops the callback from being invoked.</dd> 
<dt>Sys::Virt::Event::remove_timeout($timer)</dt> 
<dd>Remove the timeout $timer</dd>
</dl> <h2>CONSTANTS</h2> <h3>FILE HANDLE EVENTS</h3>
<p>When integrating with an event loop the following constants define the file descriptor events</p>
<dl> 
<dt>Sys::Virt::Event::HANDLE_READABLE</dt> 
<dd>The file descriptor has data available for read without blocking</dd> 
<dt>Sys::Virt::Event::HANDLE_WRITABLE</dt> 
<dd>The file descriptor has ability to write data without blocking</dd> 
<dt>Sys::Virt::Event::HANDLE_ERROR</dt> 
<dd>An error occurred on the file descriptor</dd> 
<dt>Sys::Virt::Event::HANDLE_HANGUP</dt> 
<dd>The remote end of the file descriptor closed</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2009 Red Hat Copyright (C) 2006-2009 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, &quot;http://libvirt.org&quot;</p>
