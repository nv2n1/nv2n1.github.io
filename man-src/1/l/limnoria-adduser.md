---
title: "limnoria-adduser(1)"
name: "limnoria-adduser"
section: "1"
letter: "l"
url: "/docs/linux/man/1-limnoria-adduser/"
description: "limnoria-adduser – Adds a user to a Limnoria users.conf file"
---

<p>limnoria-adduser – Adds a user to a Limnoria users.conf file</p> <h2>SYNOPSIS</h2>
<pre><code>limnoria-adduser [options] users.conf</code></pre><h2>DESCRIPTION</h2>
<p><b>limnoria-adduser</b> adds a user to the specified users.conf file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-u</b> NAME<b>, --username=</b>NAME</dt> 
<dd>Specifies the username to use for the new user.</dd> 
<dt><b>-p</b> PASSWORD<b>, --password=</b>PASSWORD</dt> 
<dd>Specifies the password to use for the new user.</dd> 
<dt><b>-c</b> CAPABILITY<b>, --capability=</b>CAPABILITY</dt> 
<dd>Capability the user should have; this option may be given multiple times.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-python/">python</a></i>(1), <i>limnoria</i>(1), <i>limnoria-test</i>(1), <i>limnoria-botchk</i>(1), <i>limnoria-wizard</i>(1), <i>limnoria-plugin-doc</i>(1), <i>limnoria-plugin-create</i>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by James McCoy &lt;vega dot james at gmail dot com&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the Limnoria license, a BSD-style license.</p>
