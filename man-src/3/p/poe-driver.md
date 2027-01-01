---
title: "POE::Driver(3)"
name: "poe-driver"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-driver/"
description: "POE::Driver – an abstract interface for buffered, non-blocking I/O"
---

<p>POE::Driver – an abstract interface for buffered, non-blocking I/O</p> <h2>SYNOPSIS</h2>
<p>This is a contrived example of how POE::Filter and POE::Driver objects may be used in a stand-alone application.</p><pre><code>  my $driver = POE::Driver::SysRW-&gt;new();
  my $filter = POE::Filter::Line-&gt;new();
  my $list_of_octet_chunks = $filter-&gt;put("A line of text.");
  $driver-&gt;put( $list_of_octet_chunks );
  my $octets_remaining_in_buffer = $driver-&gt;flush($filehandle);
  die "couldn't flush everything" if $octets_remaining_in_buffer;
  while (1) {
    my $octets_list = $driver-&gt;get($filehandle);
    die $! unless defined $octets_list;
    $filter-&gt;get_one_start($octets_list);
    while (my $line = $filter-&gt;get_one()) {
      print "Input: $line\n";
    }
  }</code></pre><p>Most programs will use POE::Filter and POE::Driver objects as parameters to POE::Wheel constructors. See the synopses for particular classes for details.</p><h2>DESCRIPTION</h2>
<p>POE::Driver is a common API for I/O drivers that can read from and write to various files, sockets, pipes, and other devices.</p>
<p>POE &quot;drivers&quot; implement the specifics of reading and writing to devices. Drivers plug into POE::Wheel objects so that wheels may support a large number of device types without implementing a separate subclass for each.</p>
<p>As mentioned in the SYNOPSIS, POE::Driver objects may be used in stand-alone applications.</p> <h3>Public Driver Methods</h3>
<p>These methods are the generic Driver interface, and every driver must implement them. Specific drivers may have additional methods related to their particular tasks.</p>
<p><i>new</i></p>
<p><b>new()</b> creates, initializes, and returns a new driver. Specific drivers may have different constructor parameters. The default constructor parameters should configure the driver for the most common use case.</p>
<p><i>get FILEHANDLE</i></p>
<p><b>get()</b> immediately tries to read information from a FILEHANDLE. It returns an array reference on success---even if nothing was read from the FILEHANDLE. <b>get()</b> returns undef on error, and $! will be set to the reason why <b>get()</b> failed.</p>
<p>The returned arrayref will be empty if nothing was read from the FILEHANDLE.</p>
<p>In an EOF condition, <b>get()</b> returns undef with the numeric value of $! set to zero.</p>
<p>The arrayref returned by <b>get()</b> is suitable for passing to any POE::Filter's <b>get()</b> or <b>get_one_start()</b> method. Wheels do exactly this internally.</p>
<dl> 
<dt>put ARRAYREF</dt> 
<dd><b>put()</b> accepts an ARRAYREF of raw octet chunks. These octets are added to the driver's internal output queue or buffer. <b>put()</b> returns the number of octets pending output after the new octets are buffered. <p>Some drivers may flush data immediately from their <b>put()</b> methods.</p> </dd> 
<dt>flush FILEHANDLE</dt> 
<dd><b>flush()</b> attempts to write a driver's buffered data to a given FILEHANDLE. The driver should flush as much data as possible in a single <b>flush()</b> call. <p><b>flush()</b> returns the number of octets remaining in the driver's output queue or buffer after the maximum amount of data has been written.</p> <p><b>flush()</b> denotes success or failure by the value of $! after it returns. $! will always numerically equal zero on success. On failure, $! will contain the usual Errno value. In either case, <b>flush()</b> will return the number of octets in the driver's output queue.</p> </dd> 
<dt>get_out_messages_buffered</dt> 
<dd><b>get_out_messages_buffered()</b> returns the number of messages enqueued in the driver's output queue, rounded up to the nearest whole message. Some applications require the message count rather than the octet count. <p>Messages are raw octet chunks enqueued by <b>put()</b>. The following <b>put()</b> call enqueues two messages for a total of six octets:</p>  <pre>  $filter-&gt;put( [ &quot;one&quot;, &quot;two&quot; ] );
    </pre> <p>It is possible for a <b>flush()</b> call to write part of a message. A partial message still counts as one message.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>The SEE ALSO section in POE contains a table of contents covering the entire POE distribution.</p>
<p>POE::Wheel - A base class for POE::Session mix-ins.</p>
<p>POE::Filter - A base class for data parsers and serializers.</p>
<p>POE::Driver::SysRW - A driver that encapsulates <b>sysread()</b> and buffered <b>syswrite()</b>.</p> <h2>BUGS</h2>
<p>There is no POE::Driver::SendRecv, but nobody has needed one so far. <b>sysread()</b> and <b>syswrite()</b> manage to do almost everything people need.</p>
<p>In theory, drivers should be pretty much interchangeable. In practice, there seems to be an impermeable barrier between the different SOCK_* types.</p> <h2>AUTHORS &amp; COPYRIGHTS</h2>
<p>Please see POE for more information about authors and contributors.</p>
