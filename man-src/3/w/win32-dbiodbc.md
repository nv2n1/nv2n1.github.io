---
title: "Win32::DBIODBC(3)"
name: "win32-dbiodbc"
section: "3"
letter: "w"
url: "/docs/linux/man/3-win32-dbiodbc/"
description: "Win32::DBIODBC – Win32::ODBC emulation layer for the DBI"
---

<p>Win32::DBIODBC – Win32::ODBC emulation layer for the DBI</p> <h2>SYNOPSIS</h2>
<pre><code>  use Win32::DBIODBC;     # instead of use Win32::ODBC</code></pre><h2>DESCRIPTION</h2>
<p>This is a <i>very</i> basic <i>very</i> alpha quality Win32::ODBC emulation for the DBI. To use it just replace</p>

<pre>        use Win32::ODBC;
</pre>
<p>in your scripts with</p>

<pre>        use Win32::DBIODBC;
</pre>
<p>or, while experimenting, you can pre-load this module without changing your scripts by doing</p>

<pre>        perl -MWin32::DBIODBC your_script_name
</pre> <h2>TO DO</h2>
<p>Error handling is virtually non-existent.</p> <h2>AUTHOR</h2>
<p>Tom Horen &lt;tho@melexis.com&gt;</p>
