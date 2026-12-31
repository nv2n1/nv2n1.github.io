---

title: "unmunge(1)"
name: "unmunge"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unmunge/"
description: "unmunge – MUNGE credential decoder"
---

<p>unmunge – MUNGE credential decoder</p>
 <h2>SYNOPSIS</h2>
<pre><code>unmunge [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>unmunge</b> program validates a MUNGE credential (e.g., one created by the <b>munge</b> program).</p>
<p>By default, the credential is read from stdin and the metadata and payload are written to stdout. When the metadata and payload are written to the same stream, they are separated by a blank line.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a summary of the command-line options.</dd> 
<dt><b>-L, --license</b></dt> 
<dd>Display license information.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-i, --input </b><i>path</i></dt> 
<dd>Input the credential from the specified file.</dd> 
<dt><b>-n, --no-output</b></dt> 
<dd>Discard all output, both metadata and payload.</dd> 
<dt><b>-m, --metadata </b><i>path</i></dt> 
<dd>Output metadata to the specified file.</dd> 
<dt><b>-o, --output </b><i>path</i></dt> 
<dd>Output the payload to the specified file.</dd> 
<dt><b>-k, --keys </b><i>string</i></dt> 
<dd>Specify a subset of metadata keys to output. The keys are case-insensitive and delimited by whitespace, commas, semicolons, or periods -- as long as the string is treated as a single argument by the shell (e.g., enclosed by quotes). Invalid keys are ignored. If a subset is not specified, all available keys are selected by default.</dd> 
<dt><b>-K, --list-keys</b></dt> 
<dd>Display a list of metadata keys.</dd> 
<dt><b>-N, --numeric</b></dt> 
<dd>Display metadata values numerically. This omits conversions from IP addresses to hostnames, seconds to date and time strings, UIDs to user names, GIDs to group names, and cipher/mac/zip type lookups.</dd> 
<dt><b>-S, --socket </b><i>path</i></dt> 
<dd>Specify the local socket for connecting with <b>munged</b>.  </dd>
</dl> <h2>METADATA KEYS</h2>
<p>The following metadata keys are supported.</p>
<dl> 
<dt><b>STATUS</b></dt> 
<dd>The status of the credential decode operation.</dd> 
<dt><b>ENCODE_HOST</b></dt> 
<dd>The address of the host on which the credential was encoded.</dd> 
<dt><b>ENCODE_TIME</b></dt> 
<dd>The time at which the credential was encoded (according to the local clock of the host that encoded it).</dd> 
<dt><b>DECODE_TIME</b></dt> 
<dd>The time at which the credential was decoded (according to the local clock of the host that decoded it).</dd> 
<dt><b>TTL</b></dt> 
<dd>The time-to-live value (in seconds) placed within the credential.</dd> 
<dt><b>CIPHER</b></dt> 
<dd>The cipher type used to encode the credential.</dd> 
<dt><b>MAC</b></dt> 
<dd>The MAC type used to encode the credential.</dd> 
<dt><b>ZIP</b></dt> 
<dd>The compression type used to encode the credential.</dd> 
<dt><b>UID</b></dt> 
<dd>The user ID of the process that encoded the credential.</dd> 
<dt><b>GID</b></dt> 
<dd>The group ID of the process that encoded the credential.</dd> 
<dt><b>UID_RESTRICTION</b></dt> 
<dd>The user ID restriction placed within the credential.</dd> 
<dt><b>GID_RESTRICTION</b></dt> 
<dd>The group ID restriction placed within the credential.</dd> 
<dt><b>LENGTH</b></dt> 
<dd>The length (in bytes) of the payload.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <b>unmunge</b> program returns an exit code corresponding to the return code of <b>munge_decode</b>(). On success, it returns a zero exit code which signifies the credential is valid. On error, it prints an error message to stderr and returns a non-zero exit code.</p>
 <h2>AUTHOR</h2>
<p>Chris Dunlap &lt;cdunlap@llnl.gov&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2024 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2002-2007 The Regents of the University of California.</p>
<p>MUNGE is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Additionally for the MUNGE library (libmunge), you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-munge/">munge</a></b>(1), <b><a href="/docs/linux/man/1-remunge/">remunge</a></b>(1), <b><a href="/docs/linux/man/3-munge/">munge</a></b>(3), <b><a href="/docs/linux/man/3-munge_ctx/">munge_ctx</a></b>(3), <b><a href="/docs/linux/man/3-munge_enum/">munge_enum</a></b>(3), <b><a href="/docs/linux/man/7-munge/">munge</a></b>(7), <b><a href="/docs/linux/man/8-munged/">munged</a></b>(8), <b>mungekey</b>(8).</p>
<p><b>https://github.com/dun/munge</b></p>
