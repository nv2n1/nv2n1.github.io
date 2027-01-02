---
title: "File::Util::Exception::Standard(3)"
name: "file-util-exception-standard"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-util-exception-standard/"
description: "File::Util::Exception::Standard – Standard (non-verbose) error messages"
---

<p>File::Util::Exception::Standard – Standard (non-verbose) error messages</p> <h2>VERSION</h2>
<p>version 4.201720</p> <h2>DESCRIPTION</h2>
<p>Provides error messages when things go wrong. Use the &quot;File::Util::Exception::Diagnostic&quot; module if you want more helpful error messages.</p>
<p>Standard use (without diagnostics):</p>

<pre>   use File::Util;
</pre>
<p>Debug/troubleshooting use (with diagnostics):</p>

<pre>   use File::Util qw( :diag );
</pre>
<p>Users, please don't use this module by itself (directly). It is for internal use only.</p>
