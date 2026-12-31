---

title: "munge(1)"
name: "munge"
section: "1"
letter: "m"
url: "/docs/linux/man/1-munge/"
description: "munge – MUNGE credential encoder"
---

<p>munge – MUNGE credential encoder</p>
 <h2>SYNOPSIS</h2>
<pre><code>munge [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>munge</b> program creates an MUNGE credential containing the UID and GID of the calling process. Additional payload data can be encapsulated in as well. The returned credential can be passed to another process which can validate its contents (e.g., via the <b>unmunge</b> program). This allows an unrelated and potentially remote process to ascertain the identity of the calling process.</p>
<p>By default, payload input is read from stdin and the credential is written to stdout.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a summary of the command-line options.</dd> 
<dt><b>-L, --license</b></dt> 
<dd>Display license information.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-n, --no-input</b></dt> 
<dd>Discard all input for the payload.</dd> 
<dt><b>-s, --string </b><i>string</i></dt> 
<dd>Input payload from the specified string.</dd> 
<dt><b>-i, --input </b><i>path</i></dt> 
<dd>Input payload from the specified file.</dd> 
<dt><b>-o, --output </b><i>path</i></dt> 
<dd>Output the credential to the specified file.</dd> 
<dt><b>-c, --cipher </b><i>string</i></dt> 
<dd>Specify the cipher type, either by name or number.</dd> 
<dt><b>-C, --list-ciphers</b></dt> 
<dd>Display a list of supported cipher types.</dd> 
<dt><b>-m, --mac </b><i>string</i></dt> 
<dd>Specify the MAC type, either by name or number.</dd> 
<dt><b>-M, --list-macs</b></dt> 
<dd>Display a list of supported MAC types.</dd> 
<dt><b>-z, --zip </b><i>string</i></dt> 
<dd>Specify the compression type, either by name or number.</dd> 
<dt><b>-Z, --list-zips</b></dt> 
<dd>Display a list of supported compression types.</dd> 
<dt><b>-u, --restrict-uid </b><i>uid</i></dt> 
<dd>Specify the user name or UID allowed to decode the credential. This will be matched against the effective user ID of the process requesting the credential decode.</dd> 
<dt><b>-U, --uid </b><i>uid</i></dt> 
<dd>Specify the user name or UID under which to request the credential. This requires root privileges or the CAP_SETUID capability.</dd> 
<dt><b>-g, --restrict-gid </b><i>gid</i></dt> 
<dd>Specify the group name or GID allowed to decode the credential. This will be matched against the effective group ID of the process requesting the credential decode, as well as each supplementary group of which the effective user ID of that process is a member.</dd> 
<dt><b>-G, --gid </b><i>gid</i></dt> 
<dd>Specify the group name or GID under which to request the credential. This requires root privileges or the CAP_SETGID capability.</dd> 
<dt><b>-t, --ttl </b><i>seconds</i></dt> 
<dd>Specify the time-to-live (in seconds). This controls how long the credential is valid once it has been encoded. A value of 0 selects the default TTL. A value of -1 selects the maximum allowed TTL. Note that <b>munged</b> can impose a maximum allowable TTL for all credentials which may be smaller than this value.</dd> 
<dt><b>-S, --socket </b><i>path</i></dt> 
<dd>Specify the local socket for connecting with <b>munged</b>.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <b>munge</b> program returns a zero exit code when the credential is successfully created and returned. On error, it prints an error message to stderr and returns a non-zero exit code.</p>
 <h2>AUTHOR</h2>
<p>Chris Dunlap &lt;cdunlap@llnl.gov&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2024 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2002-2007 The Regents of the University of California.</p>
<p>MUNGE is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Additionally for the MUNGE library (libmunge), you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-remunge/">remunge</a></b>(1), <b><a href="/docs/linux/man/1-unmunge/">unmunge</a></b>(1), <b><a href="/docs/linux/man/3-munge/">munge</a></b>(3), <b><a href="/docs/linux/man/3-munge_ctx/">munge_ctx</a></b>(3), <b><a href="/docs/linux/man/3-munge_enum/">munge_enum</a></b>(3), <b><a href="/docs/linux/man/7-munge/">munge</a></b>(7), <b><a href="/docs/linux/man/8-munged/">munged</a></b>(8), <b>mungekey</b>(8).</p>
<p><b>https://github.com/dun/munge</b></p>
