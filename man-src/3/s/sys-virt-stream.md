---
title: "Sys::Virt::Stream(3)"
name: "sys-virt-stream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-stream/"
description: "Sys::Virt::Stream – Represent & manage a libvirt stream"
---

<p>Sys::Virt::Stream – Represent &amp; manage a libvirt stream</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::Stream&quot; module represents a stream managed by the virtual machine monitor.</p> <h2>METHODS</h2>
<dl> 
<dt>my $st Sys::Virt::Stream-&gt;new($conn, $flags);</dt> 
<dd>Creates a new data stream, ready for use with a stream based API. The optional $flags parameter can be used to configure the stream as non-blocking</dd> 
<dt>$st-&gt;<b>abort()</b></dt> 
<dd>Abort I/O on the stream. Either this function or &quot;finish&quot; must be called on any stream which has been activated</dd> 
<dt>$st-&gt;<b>finish()</b></dt> 
<dd>Complete I/O on the stream. Either this function or &quot;abort&quot; must be called on any stream which has been activated</dd> 
<dt>$rv = $st-&gt;recv($data, $nbytes, $flags=0)</dt> 
<dd>Receive up to $nbytes worth of data, copying into $data. Returns the number of bytes read, or -3 if hole is reached and $flags contains RECV_STOP_AT_HOLE, or -2 if I/O would block, or -1 on error. The $flags parameter accepts the following flags:</dd>
</dl> <dl> 
<dt>Sys::Virt::Stream::RECV_STOP_AT_HOLE</dt> 
<dd>If this flag is set, the &quot;recv&quot; function will stop reading from stream if it has reached a hole. In that case, -3 is returned and &quot;recv_hole&quot; should be called to get the hole size.</dd>
</dl> 
<dl> 
<dt>$rv = $st-&gt;send($data, $nbytes)</dt> 
<dd>Send up to $nbytes worth of data, copying from $data. Returns the number of bytes sent, or -2 if I/O would block, or -1 on error.</dd> 
<dt>$rv = $st-&gt;recv_hole($flags=0)</dt> 
<dd>Determine the amount of the empty space (in bytes) to be created in a stream's target file when uploading or downloading sparsely populated files. This is the counterpart to &quot;send_hole&quot;. The optional $flags parameter is currently unused and defaults to zero if omitted.</dd> 
<dt>$st-&gt;send_hole($length, $flags=0)</dt> 
<dd>Rather than transmitting empty file space, this method directs the stream target to create $length bytes of empty space. This method would be used when uploading or downloading sparsely populated files to avoid the needless copy of empty file space. The optional $flags parameter is currently unused and defaults to zero if omitted.</dd> 
<dt>$st-&gt;recv_all($handler)</dt> 
<dd>Receive all data available from the stream, invoking $handler to process the data. The $handler parameter must be a function which expects three arguments, the $st stream object, a scalar containing the data received and a data byte count. The function should return the number of bytes processed, or -1 upon error.</dd> 
<dt>$st-&gt;send_all($handler)</dt> 
<dd>Send all data produced by $handler to the stream. The $handler parameter must be a function which expects three arguments, the $st stream object, a scalar which must be filled with data and a maximum data byte count desired. The function should return the number of bytes filled, 0 on end of file, or -1 upon error</dd> 
<dt>$st-&gt;sparse_recv_all($handler, $hole_handler)</dt> 
<dd>Receive all data available from the sparse stream, invoking $handler to process the data. The $handler parameter must be a function which expects three arguments, the $st stream object, a scalar containing the data received and a data byte count. The function should return the number of bytes processed, or -1 upon error. The second argument $hole_handler is a function which expects two arguments: the $st stream and a scalar, number describing the size of the hole in the stream (in bytes). The $hole_handler is expected to return a non-negative number on success (usually 0) and a negative number (usually -1) otherwise.</dd> 
<dt>$st-&gt;sparse_send_all($handler, $hole_handler, $skip_handler)</dt> 
<dd>Send all data produced by $handler to the stream. The $handler parameter must be a function which expects three arguments, the $st stream object, a scalar which must be filled with data and a maximum data byte count desired. The function should return the number of bytes filled, 0 on end of file, or -1 upon error. The second argument $hole_handler is a function expecting just one argument $st and returning an array of two elements ($in_data, $section_len) where $in_data has zero or non-zero value if underlying file is in a hole or data section respectively. The $section_len then is the number of remaining bytes in the current section in the underlying file. Finally, the third $skip_handler is a function expecting two arguments $st and $length which moves cursor in the underlying file for $length bytes. The $skip_handler is expected to return a non-negative number on success (usually 0) and a negative number (usually -1) otherwise.</dd> 
<dt>$st-&gt;add_callback($events, $coderef)</dt> 
<dd>Register a callback to be invoked whenever the stream has one or more events from $events mask set. The $coderef must be a subroutine that expects 2 parameters, the original $st object and the new $events mask</dd> 
<dt>$st-&gt;update_callback($events)</dt> 
<dd>Change the event mask for a previously registered callback to $events</dd> 
<dt>$st-&gt;<b>remove_callback()</b>;</dt> 
<dd>Remove a previously registered callback</dd>
</dl> <h2>CONSTANTS</h2>
<dl> 
<dt>Sys::Virt::Stream::NONBLOCK</dt> 
<dd>Create a stream which will not block when performing I/O</dd> 
<dt>Sys::Virt::Stream::EVENT_READABLE</dt> 
<dd>The stream has data available for read without blocking</dd> 
<dt>Sys::Virt::Stream::EVENT_WRITABLE</dt> 
<dd>The stream has ability to write data without blocking</dd> 
<dt>Sys::Virt::Stream::EVENT_ERROR</dt> 
<dd>An error occurred on the stream</dd> 
<dt>Sys::Virt::Stream::EVENT_HANGUP</dt> 
<dd>The remote end of the stream closed</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2009 Red Hat Copyright (C) 2006-2007 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>
