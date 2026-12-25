---
title: "X11::Protocol::Connection::UNIXFH(3)"
name: "x11-protocol-connection-unixfh"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-connection-unixfh/"
description: "X11::Protocol::Connection::UNIXFH – Perl module for FileHandle-based Unix-domain X11 connections"
---

<p>X11::Protocol::Connection::UNIXFH – Perl module for FileHandle-based Unix-domain X11 connections</p> <h2>SYNOPSIS</h2>
<pre><code>  use X11::Protocol;
  use X11::Protocol::Connection::UNIXFH;
  $conn = X11::Protocol::Connection::UNIXFH
    -&gt;open($host, $display_number);
  $x = X11::Protocol-&gt;new($conn);</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by X11::Protocol to establish a connection and communicate with a server over a local Unix-domain socket connection, using the FileHandle module. The host argument is ignored.</p> <h2>AUTHOR</h2>
<p>Stephen McCamant &lt;SMCCAM@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol, X11::Protocol::Connection::INETFH, X11::Protocol::Connection::FileHandle, FileHandle.</p>
