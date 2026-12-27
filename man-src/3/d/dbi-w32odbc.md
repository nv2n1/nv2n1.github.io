---
title: "DBI::W32ODBC(3)"
name: "dbi-w32odbc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-w32odbc/"
description: "DBI::W32ODBC – An experimental DBI emulation layer for Win32::ODBC"
---

<p>DBI::W32ODBC – An experimental DBI emulation layer for Win32::ODBC</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBI::W32ODBC;
  # apart from the line above everything is just the same as with
  # the real DBI when using a basic driver with few features.</code></pre><h2>DESCRIPTION</h2>
<p>This is an experimental pure perl DBI emulation layer for Win32::ODBC</p>
<p>If you can improve this code I'd be interested in hearing about it. If you are having trouble using it please respect the fact that it's very experimental. Ideally fix it yourself and send me the details.</p> <h3>Some Things Not Yet Implemented</h3>
<pre>        Most attributes including PrintError &amp; RaiseError.
        type_info and table_info
</pre>
<p>Volunteers welcome!</p>
