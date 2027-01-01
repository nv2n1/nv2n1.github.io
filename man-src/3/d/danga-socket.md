---
title: "Danga::Socket(3)"
name: "danga-socket"
section: "3"
letter: "d"
url: "/docs/linux/man/3-danga-socket/"
description: "Danga::Socket – Event loop and event-driven async socket base class"
---

<p>Danga::Socket – Event loop and event-driven async socket base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Socket
  use Danga::Socket;
  use base ('Danga::Socket');
  use fields ('my_attribute');
  sub new {
     my My::Socket $self = shift;
     $self = fields::new($self) unless ref $self;
     $self-&gt;SUPER::new( @_ );
     $self-&gt;{my_attribute} = 1234;
     return $self;
  }
  sub event_err { ... }
  sub event_hup { ... }
  sub event_write { ... }
  sub event_read { ... }
  sub close { ... }
  $my_sock-&gt;tcp_cork($bool);
  # write returns 1 if all writes have gone through, or 0 if there
  # are writes in queue
  $my_sock-&gt;write($scalar);
  $my_sock-&gt;write($scalarref);
  $my_sock-&gt;write(sub { ... });  # run when previous data written
  $my_sock-&gt;write(undef);        # kick-starts
  # read max $bytecount bytes, or undef on connection closed
  $scalar_ref = $my_sock-&gt;read($bytecount);
  # watch for writability.  not needed with -&gt;write().  write()
  # will automatically turn on watch_write when you wrote too much
  # and turn it off when done
  $my_sock-&gt;watch_write($bool);
  # watch for readability
  $my_sock-&gt;watch_read($bool);
  # if you read too much and want to push some back on
  # readable queue.  (not incredibly well-tested)
  $my_sock-&gt;push_back_read($buf); # scalar or scalar ref
  Danga::Socket-&gt;AddOtherFds(..);
  Danga::Socket-&gt;SetLoopTimeout($millisecs);
  Danga::Socket-&gt;DescriptorMap();
  Danga::Socket-&gt;WatchedSockets();  # count of DescriptorMap keys
  Danga::Socket-&gt;SetPostLoopCallback($code);
  Danga::Socket-&gt;EventLoop();</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract base class for objects backed by a socket which provides the basic framework for event-driven asynchronous IO, designed to be fast. Danga::Socket is both a base class for objects, and an event loop.</p>
<p>Callers subclass Danga::Socket. Danga::Socket's constructor registers itself with the Danga::Socket event loop, and invokes callbacks on the object for readability, writability, errors, and other conditions.</p>
<p>Because Danga::Socket uses the &quot;fields&quot; module, your subclasses must too.</p> <h2>MORE INFO</h2>
<p>For now, see servers using Danga::Socket for guidance. For example: perlbal, mogilefsd, or ddlockd.</p> <h2>API</h2>
<p>Note where &quot;&quot;CLASS&quot;&quot; is used below, normally you would call these methods as:</p>

<pre>  Danga::Socket-&gt;method(...);
</pre>
<p>However using a subclass works too.</p>
<p>The CLASS methods are all methods for the event loop part of Danga::Socket, whereas the object methods are all used on your subclasses.</p> <h3>&quot;CLASS-&gt;Reset()&quot;</h3>
<p>Reset all state</p> <h3>&quot;CLASS-&gt;HaveEpoll()&quot;</h3>
<p>Returns a true value if this class will use IO::Epoll for async IO.</p> <h3>&quot;CLASS-&gt;WatchedSockets()&quot;</h3>
<p>Returns the number of file descriptors which are registered with the global poll object.</p> <h3>&quot;CLASS-&gt;EnableProfiling()&quot;</h3>
<p>Turns profiling on, clearing current profiling data.</p> <h3>&quot;CLASS-&gt;DisableProfiling()&quot;</h3>
<p>Turns off profiling, but retains data up to this point</p> <h3>&quot;CLASS-&gt;ProfilingData()&quot;</h3>
<p>Returns reference to a hash of data in format:</p>

<pre>  ITEM =&gt; [ utime, stime, #calls ]
</pre> <h3>&quot;CLASS-&gt;ToClose()&quot;</h3>
<p>Return the list of sockets that are awaiting <b>close()</b> at the end of the current event loop.</p> <h3>&quot;CLASS-&gt;OtherFds( [%fdmap] )&quot;</h3>
<p>Get/set the hash of file descriptors that need processing in parallel with the registered Danga::Socket objects.</p> <h3>&quot;CLASS-&gt;AddOtherFds( [%fdmap] )&quot;</h3>
<p>Add fds to the OtherFds hash for processing.</p> <h3>&quot;CLASS-&gt;SetLoopTimeout( $timeout )&quot;</h3>
<p>Set the loop timeout for the event loop to some value in milliseconds.</p>
<p>A timeout of 0 (zero) means poll forever. A timeout of -1 means poll and return immediately.</p> <h3>&quot;CLASS-&gt;DebugMsg( $format, @args )&quot;</h3>
<p>Print the debugging message specified by the &quot;sprintf&quot;-style <i>format</i> and <i>args</i></p> <h3>&quot;CLASS-&gt;AddTimer( $seconds, $coderef )&quot;</h3>
<p>Add a timer to occur $seconds from now. $seconds may be fractional, but timers are not guaranteed to fire at the exact time you ask for.</p>
<p>Returns a timer object which you can call &quot;$timer-&gt;cancel&quot; on if you need to.</p> <h3>&quot;CLASS-&gt;DescriptorMap()&quot;</h3>
<p>Get the hash of Danga::Socket objects keyed by the file descriptor (fileno) they are wrapping.</p>
<p>Returns a hash in list context or a hashref in scalar context.</p> <h3>&quot;CLASS-&gt;EventLoop()&quot;</h3>
<p>Start processing IO events. In most daemon programs this never exits. See &quot;PostLoopCallback&quot; below for how to exit the loop.</p> <h3>&quot;CLASS-&gt;SetPostLoopCallback( CODEREF )&quot;</h3>
<p>Sets post loop callback function. Pass a subref and it will be called every time the event loop finishes.</p>
<p>Return 1 (or any true value) from the sub to make the loop continue, 0 or false and it will exit.</p>
<p>The callback function will be passed two parameters: \%DescriptorMap, \%OtherFds.</p> <h3>OBJECT METHODS</h3> <h3>&quot;CLASS-&gt;new( $socket )&quot;</h3>
<p>Create a new Danga::Socket subclass object for the given <i>socket</i> which will react to events on it during the &quot;EventLoop&quot;.</p>
<p>This is normally (always?) called from your subclass via:</p>

<pre>  $class-&gt;SUPER::new($socket);
</pre> <h3>&quot;$obj-&gt;tcp_cork( $boolean )&quot;</h3>
<p>Turn TCP_CORK on or off depending on the value of <i>boolean</i>.</p> <h3>&quot;$obj-&gt;steal_socket()&quot;</h3>
<p>Basically returns our socket and makes it so that we don't try to close it, but we do remove it from epoll handlers. THIS CLOSES $self. It is the same thing as calling close, except it gives you the socket to use.</p> <h3>&quot;$obj-&gt;close( [$reason] )&quot;</h3>
<p>Close the socket. The <i>reason</i> argument will be used in debugging messages.</p> <h3>&quot;$obj-&gt;sock()&quot;</h3>
<p>Returns the underlying IO::Handle for the object.</p> <h3>&quot;$obj-&gt;set_writer_func( CODEREF )&quot;</h3>
<p>Sets a function to use instead of &quot;syswrite()&quot; when writing data to the socket.</p> <h3>&quot;$obj-&gt;write( $data )&quot;</h3>
<p>Write the specified data to the underlying handle. <i>data</i> may be scalar, scalar ref, code ref (to run when there), or undef just to kick-start. Returns 1 if writes all went through, or 0 if there are writes in queue. If it returns 1, caller should stop waiting for 'writable' events)</p> <h3>&quot;$obj-&gt;push_back_read( $buf )&quot;</h3>
<p>Push back <i>buf</i> (a scalar or scalarref) into the read stream. Useful if you read more than you need to and want to return this data on the next &quot;read&quot;.</p> <h3>&quot;$obj-&gt;read( $bytecount )&quot;</h3>
<p>Read at most <i>bytecount</i> bytes from the underlying handle; returns scalar ref on read, or undef on connection closed. If you call read more than once and no more data available after the first call, a scalar ref to an empty string is returned.</p> <h3>(VIRTUAL) &quot;$obj-&gt;event_read()&quot;</h3>
<p>Readable event handler. Concrete derivatives of Danga::Socket should provide an implementation of this. The default implementation will die if called.</p> <h3>(VIRTUAL) &quot;$obj-&gt;event_err()&quot;</h3>
<p>Error event handler. Concrete derivatives of Danga::Socket should provide an implementation of this. The default implementation will die if called.</p> <h3>(VIRTUAL) &quot;$obj-&gt;event_hup()&quot;</h3>
<p>'Hangup' event handler. Concrete derivatives of Danga::Socket should provide an implementation of this. The default implementation will die if called.</p> <h3>&quot;$obj-&gt;event_write()&quot;</h3>
<p>Writable event handler. Concrete derivatives of Danga::Socket may wish to provide an implementation of this. The default implementation calls &quot;write()&quot; with an &quot;undef&quot;.</p> <h3>&quot;$obj-&gt;watch_read( $boolean )&quot;</h3>
<p>Turn 'readable' event notification on or off.</p> <h3>&quot;$obj-&gt;watch_write( $boolean )&quot;</h3>
<p>Turn 'writable' event notification on or off.</p> <h3>&quot;$obj-&gt;dump_error( $message )&quot;</h3>
<p>Prints to STDERR a backtrace with information about this socket and what lead up to the dump_error call.</p> <h3>&quot;$obj-&gt;debugmsg( $format, @args )&quot;</h3>
<p>Print the debugging message specified by the &quot;sprintf&quot;-style <i>format</i> and <i>args</i>.</p> <h3>&quot;$obj-&gt;peer_ip_string()&quot;</h3>
<p>Returns the string describing the peer's IP</p> <h3>&quot;$obj-&gt;peer_addr_string()&quot;</h3>
<p>Returns the string describing the peer for the socket which underlies this object in form &quot;ip:port&quot;</p> <h3>&quot;$obj-&gt;local_ip_string()&quot;</h3>
<p>Returns the string describing the local IP</p> <h3>&quot;$obj-&gt;local_addr_string()&quot;</h3>
<p>Returns the string describing the local end of the socket which underlies this object in form &quot;ip:port&quot;</p> <h3>&quot;$obj-&gt;as_string()&quot;</h3>
<p>Returns a string describing this socket.</p> <h2>AUTHORS</h2>
<p>Brad Fitzpatrick &lt;brad@danga.com&gt; - author</p>
<p>Michael Granger &lt;ged@danga.com&gt; - docs, testing</p>
<p>Mark Smith &lt;junior@danga.com&gt; - contributor, heavy user, testing</p>
<p>Matt Sergeant &lt;matt@sergeant.org&gt; - kqueue support, docs, timers, other bits</p> <h2>BUGS</h2>
<p>Not documented enough (but isn't that true of every project?).</p>
<p>tcp_cork only works on Linux for now. No BSD push/nopush support.</p> <h2>LICENSE</h2>
<p>License is granted to use and distribute this module under the same terms as Perl itself.</p>
