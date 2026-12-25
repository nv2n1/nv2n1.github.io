---
title: "load(7)"
name: "load"
section: "7"
letter: "l"
url: "/docs/linux/man/7-load/"
description: "load – load a shared library file"
---

<p>LOAD – load a shared library file</p> <h2>SYNOPSIS</h2>
<pre><code>LOAD 'filename'</code></pre><h2>DESCRIPTION</h2>
<p>This command loads a shared library file into the PostgreSQL server's address space. If the file has been loaded already, the command does nothing. Shared library files that contain C functions are automatically loaded whenever one of their functions is called. Therefore, an explicit <b>LOAD</b> is usually only needed to load a library that modifies the server's behavior through “hooks” rather than providing a set of functions.</p>
<p>The library file name is typically given as just a bare file name, which is sought in the server's library search path (set by dynamic_library_path). Alternatively it can be given as a full path name. In either case the platform's standard shared library file name extension may be omitted. See Section 36.10.1 for more information on this topic.</p>
<p>Non-superusers can only apply <b>LOAD</b> to library files located in $libdir/plugins/ — the specified <i>filename</i> must begin with exactly that string. (It is the database administrator's responsibility to ensure that only “safe” libraries are installed there.)</p> <h2>COMPATIBILITY</h2>
<p><b>LOAD</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7))</p>
