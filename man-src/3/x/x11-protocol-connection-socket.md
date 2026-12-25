---
title: "X11::Protocol::Connection::Socket(3)"
name: "x11-protocol-connection-socket"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-connection-socket/"
description: "X11::Protocol::Connection::Socket – Perl module base class for IO::Socket-based X11 connections"
---

<p>X11::Protocol::Connection::Socket – Perl module base class for IO::Socket-based X11 connections</p> <h2>SYNOPSIS</h2>
<pre><code>  package X11::Protocol::Connection::WeirdSocket;
  use X11::Protocol::Connection::Socket;
  @ISA = ('X11::Protocol::Connection::Socket')</code></pre><h2>DESCRIPTION</h2>
<p>This module defines <b>get()</b>, <b>give()</b> and <b>fh()</b> methods common to X11::Protocol::Connection types that are based on IO::Socket. They expect the object they are called with to be a reference to an IO::Socket.</p> <h2>AUTHOR</h2>
<p>Stephen McCamant &lt;SMCCAM@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol, X11::Protocol::Connection::INETSocket, X11::Protocol::Connection::UNIXSocket, IO::Socket.</p>
