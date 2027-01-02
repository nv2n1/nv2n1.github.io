---
title: "dnsjit.core.file(3)"
name: "dnsjit-core-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-file/"
description: "dnsjit.core.file – OS file operations"
---

<p>dnsjit.core.file – OS file operations</p> <h2>SYNOPSIS</h2>
<pre><code>require("dnsjit.core.file")
local ffi = require("ffi")
if ffi.C.core_file_exists("path/file") == 0 then
...
end</code></pre><h2>DESCRIPTION</h2>
<p>Module that exposes some file operations that are missing from Lua.</p> <h3>C functions</h3>
<dl> 
<dt>core_file_exists(path/filename)</dt> 
<dd>Function that takes a string and uses <b>stat()</b> to check if that path/filename exists. Returns zero if it exists.</dd>
</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
