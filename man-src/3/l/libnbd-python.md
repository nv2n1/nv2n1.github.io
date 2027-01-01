---
title: "libnbd-python(3)"
name: "libnbd-python"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libnbd-python/"
description: "libnbd-python – how to use libnbd from Python"
---

<p>libnbd-python – how to use libnbd from Python</p> <h2>SYNOPSIS</h2>
<pre><code> #!/usr/bin/python3
 import nbd
 h = nbd.NBD()
 h.connect_uri("nbd://localhost")
 sector = h.pread(512, 0)</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents how to use libnbd to access Network Block Device (NBD) servers from the Python programming language. The Python bindings work very similarly to the C bindings so you should start by reading <b>libnbd</b>(3).</p>
<p>There is a convenient interactive command line shell called <b>nbdsh</b>(1) which makes it easier to play with the Python API.</p>
<p>Detailed documentation of the Python API is provided in the Python code. To read it, open <b>nbdsh</b>(1) and type:</p>

<pre> help(nbd)
</pre>
<p>There are some example Python scripts in the libnbd source repository under <i>python/examples</i> or see https://gitlab.com/nbdkit/libnbd/tree/master/python/examples.</p> <h2>HANDLES</h2>
<p>Create a libnbd handle by calling &quot;nbd.NBD()&quot;.</p>
<p>You can either close the handle explicitly with &quot;h.close()&quot; (added in libnbd 1.16), or it will be closed automatically when it goes out of scope.</p>
<p>Calling any method on a handle that has been closed will raise &quot;nbd.ClosedHandle&quot;.</p> <h2>ERRORS</h2>
<p>Errors from API calls are turned into the Python &quot;nbd.Error&quot; exception (derived from &quot;Exception&quot;). The &quot;nbd.Error&quot; object has three properties of interest:</p>
<dl> 
<dt>&quot;ex.string&quot;</dt> 
<dd>The full error message as a printable string. <p>Example: &quot;nbd_pread: invalid state: START: the handle must be connected with the server: Transport endpoint is not connected&quot;</p> </dd> 
<dt>&quot;ex.errnum&quot;</dt> 
<dd>The errno object (from the Python &quot;errno&quot; module), <i>if</i> this is available. Not all errors that are raised will have an errno. <p>Example: &quot;errno.EINVAL&quot;</p> <p>For common error codes see &quot;Errno&quot; in <b>libnbd</b>(3).</p> </dd> 
<dt>&quot;ex.errno&quot;</dt> 
<dd>The errno as a string (or &quot;None&quot; if this is not available). <p>Example: &quot;ENOTCONN&quot;</p> </dd>
</dl> <h2>BUFFERS</h2>
<p>Synchronous calls (eg. &quot;h.pwrite&quot;, &quot;h.pread&quot;) take and return normal Python &quot;bytearray&quot;s.</p>
<p>Asynchronous calls (eg. &quot;h.aio_pwrite&quot;, &quot;h.aio_pread&quot;) use the &quot;nbd.Buffer&quot; type, which is a persistent, modifiable, zero-copy buffer. The buffer also supports indexing and slicing. These are more complicated to use, and in particular the caller must ensure the buffer remains valid while the asynchronous operation is taking place.</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3), <b>nbdsh</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
