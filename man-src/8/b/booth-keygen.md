---
title: "booth-keygen(8)"
name: "booth-keygen"
section: "8"
letter: "b"
url: "/docs/linux/man/8-booth-keygen/"
description: "booth-keygen – generate authentication key"
---

<p>booth-keygen – generate authentication key</p> <h2>SYNOPSIS</h2>
<pre><code>booth-keygen [-h] [auth-file]</code></pre><h2>DESCRIPTION</h2>
<p>This program generates an authentication key suitable for <i>booth</i> using <i>/dev/urandom</i> as source.</p> <h2>PARAMETERS</h2>
<p><i>auth-file</i></p>
<p>The file to contain the generated key. Defaults to <i>/etc/booth/authkey</i>. Use absolute paths.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Print usage.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success.</p>
<p><b>!= 0</b></p>
<p>File already exists or some other error.</p> <h2>COPYING</h2>
<p>Copyright © 2015 Dejan Muhamedagic <i></i> &lt;dmuhamedagic@suse.com&gt;</p>
<p>Free use of this software is granted under the terms of the GNU General Public License (GPL) as of version 2 (see COPYING file) or later.</p>
