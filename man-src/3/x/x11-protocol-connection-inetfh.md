---
title: "X11::Protocol::Connection::INETFH(3)"
name: "x11-protocol-connection-inetfh"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-connection-inetfh/"
description: "X11::Protocol::Connection::INETFH – Perl module for FileHandle-based TCP/IP X11 connections"
---

<p>X11::Protocol::Connection::INETFH – Perl module for FileHandle-based TCP/IP X11 connections</p> <h2>SYNOPSIS</h2>
<pre><code>  use X11::Protocol;
  use X11::Protocol::Connection::INETFH;
  $conn = X11::Protocol::Connection::INETFH
    -&gt;open($host, $display_number);
  $x = X11::Protocol-&gt;new($conn);</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by X11::Protocol to establish a connection and communicate with a server over an internet-type TCP/IP socket connection, using the FileHandle module.</p> <h2>AUTHOR</h2>
<p>Stephen McCamant &lt;SMCCAM@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol, X11::Protocol::Connection::UNIXFH, X11::Protocol::Connection::FileHandle, FileHandle.</p>
