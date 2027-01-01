---
title: "mungekey(8)"
name: "mungekey"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mungekey/"
description: "mungekey – MUNGE key management utility"
---

<p>mungekey – MUNGE key management utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>mungekey [-c] [-b bits] [-f] [-k keyfile] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mungekey</b> executable is the key management utility for MUNGE. It should be run by the same user that starts the <b>munged</b> daemon.</p>
<p>If no options are specified, <b>mungekey</b> will attempt to create a new key using the default settings; this will fail if the keyfile already exists.</p>
<p>All <b>munged</b> daemons within a security realm must use the same key. In other words, all hosts within an administrative group (or cluster) using MUNGE for authentication must use the same key; this keyfile can be created on one host and then securely copied to all other hosts.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b, --bits </b><i>integer</i></dt> 
<dd>Specify the number of bits in the key being created [256-8192].</dd> 
<dt><b>-c, --create </b></dt> 
<dd>Create a new keyfile.</dd> 
<dt><b>-f, --force </b></dt> 
<dd>Force the keyfile to be overwritten if it already exists.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a summary of the command-line options.</dd> 
<dt><b>-k, --keyfile </b><i>path</i></dt> 
<dd>Specify the keyfile pathname.</dd> 
<dt><b>-L, --license</b></dt> 
<dd>Display license information.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information.  </dd>
</dl> <h2>FILES</h2>
<p><i>/etc/munge/munge.key</i></p>
<p>Contains the shared cryptographic key for hosts within the security realm.</p>
 <h2>AUTHOR</h2>
<p>Chris Dunlap &lt;cdunlap@llnl.gov&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2024 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2002-2007 The Regents of the University of California.</p>
<p>MUNGE is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Additionally for the MUNGE library (libmunge), you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-munge/">munge</a></b>(1), <b><a href="/docs/linux/man/1-remunge/">remunge</a></b>(1), <b><a href="/docs/linux/man/1-unmunge/">unmunge</a></b>(1), <b><a href="/docs/linux/man/3-munge/">munge</a></b>(3), <b><a href="/docs/linux/man/3-munge_ctx/">munge_ctx</a></b>(3), <b><a href="/docs/linux/man/3-munge_enum/">munge_enum</a></b>(3), <b><a href="/docs/linux/man/7-munge/">munge</a></b>(7), <b><a href="/docs/linux/man/8-munged/">munged</a></b>(8).</p>
<p><b>https://github.com/dun/munge</b></p>
