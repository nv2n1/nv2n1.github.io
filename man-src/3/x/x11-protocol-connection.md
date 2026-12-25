---
title: "X11::Protocol::Connection(3)"
name: "x11-protocol-connection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-connection/"
description: "X11::Protocol::Connection – Perl module abstract base class for X11 client to server connections"
---

<p>X11::Protocol::Connection – Perl module abstract base class for X11 client to server connections</p> <h2>SYNOPSIS</h2>
<pre><code>  # In connection object module
  package X11::Protocol::Connection::CarrierPigeon;
  use X11::Protocol::Connection;
  @ISA = ('X11::Protocol::Connection');
  sub open { ... }
  sub give { ... }
  sub get { ... }
  sub fh { ... }
  ...
  # In program
  $connection = X11::Protocol::Connection::CarrierPigeon
    -&gt;open($host, $display_number);
  $x = X11::Protocol-&gt;new($connection);
  $connection-&gt;give($data);
  $reply = unpack("I", $connection-&gt;get(4));
  use IO::Select;
  $sel = IO::select-&gt;new($connection-&gt;fh);
  if ($sel-&gt;can_read == $connection-&gt;fh) ...</code></pre><h2>DESCRIPTION</h2>
<p>This module is an abstract base class for the various X11::Protocol::Connection::* modules that provide connections to X servers for the X11::Protocol module. It provides stubs for the following methods:</p> <h3>open</h3>
<pre>  $conn = X11::Protocol::Connection::Foo-&gt;open($host, $display_num)
</pre>
<p>Open a connection to the specified display (numbered from 0) on the specified $host.</p> <h3>give</h3>
<pre>  $conn-&gt;give($data)
</pre>
<p>Send the given data to the server. Normally, this method is used only by the protocol module itself.</p> <h3>get</h3>
<pre>  $data = $conn-&gt;get($n)
</pre>
<p>Read $n bytes of data from the server. Normally, this method is used only by the protocol module itself.</p> <h3>fh</h3>
<pre>  $filehandle = $conn-&gt;fh
</pre>
<p>Return an object suitable for use as a filehandle. This is mainly useful for doing <b>select()</b> and other such system calls.</p> <h2>AUTHOR</h2>
<p>Stephen McCamant &lt;SMCCAM@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol, X11::Protocol::Connection::Socket, X11::Protocol::Connection::FileHandle, X11::Protocol::Connection::INETSocket, X11::Protocol::Connection::UNIXSocket, X11::Protocol::Connection::INETFH, X11::Protocol::Connection::UNIXFH.</p>
