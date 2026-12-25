---
title: "X11::Protocol::Connection::FileHandle(3)"
name: "x11-protocol-connection-filehandle"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-connection-filehandle/"
description: "X11::Protocol::Connection::FileHandle – Perl module base class for FileHandle-based X11 connections"
---

<p>X11::Protocol::Connection::FileHandle – Perl module base class for FileHandle-based X11 connections</p> <h2>SYNOPSIS</h2>
<pre><code>  package X11::Protocol::Connection::WeirdFH;
  use X11::Protocol::Connection::FileHandle;
  @ISA = ('X11::Protocol::Connection::FileHandle')</code></pre><h2>DESCRIPTION</h2>
<p>This module defines <b>get()</b>, <b>give()</b> and <b>fh()</b> methods common to X11::Protocol::Connection types that are based on the FileHandle package. They expect the object they are called with to be a reference to a FileHandle.</p> <h2>AUTHOR</h2>
<p>Stephen McCamant &lt;SMCCAM@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol, X11::Protocol::Connection::INETFH, X11::Protocol::Connection::UNIXFH, FileHandle.</p>
