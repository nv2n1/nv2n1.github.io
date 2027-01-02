---
title: "nbdsh(1)"
name: "nbdsh"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdsh/"
description: "nbdsh – network block device (NBD) shell"
---

<p>nbdsh – network block device (NBD) shell</p> <h2>SYNOPSIS</h2>
<pre><code> $ nbdsh
 Welcome to nbdsh, the shell for interacting with
 Network Block Device (NBD) servers.
 The ‘nbd’ module has already been imported and there
 is an open NBD handle called ‘h’.
 nbd&gt; h.connect_command(["nbdkit", "-s", "memory", "1G"])
 nbd&gt; h.get_size()
 1073741824
 nbd&gt; buf = b"hello, world"
 nbd&gt; h.pwrite(buf, 0)
 nbd&gt; exit()</code></pre><h2>DESCRIPTION</h2>
<p>nbdsh is a Python-based interactive shell for accessing Network Block Device (NBD) servers.</p>
<p>For documentation about the libnbd API please open the shell and type:</p>

<pre> help(nbd)
</pre>
<p>For an introduction to using libnbd from Python see <b><a href="/docs/linux/man/3-libnbd-python/">libnbd-python</a></b>(3).</p> <h2>EXAMPLES</h2>
<p>There are other example scripts in the libnbd source repository under <i>sh/examples</i> or see https://gitlab.com/nbdkit/libnbd/tree/master/sh/examples.</p> <h3>Print the size of an NBD export</h3>
<p>The <i>-u</i> option connects to an NBD URI. The <i>-c</i> option lets you execute single Python statements from the command line. Combining these two options lets you print the size in bytes of an NBD export:</p>

<pre> $ nbdsh -u nbd://localhost -c 'print(h.get_size())'
 1073741824
</pre> <h3>Hexdump the boot sector of an NBD export</h3>
<p>Using <i>-c -</i> you can feed a whole Python program to the standard input of nbdsh:</p>

<pre> nbdsh -c - &lt;&lt;'EOF'
 from subprocess import *
 h.connect_uri(&quot;nbd://localhost&quot;)
 bootsect = h.pread(512, 0)
 p = Popen(&quot;hexdump -C&quot;, shell=True, stdin=PIPE)
 p.stdin.write(bootsect)
 EOF
</pre>
<p><b><a href="/docs/linux/man/1-nbddump/">nbddump</a></b>(1) is another tool for hexdumping NBD exports.</p> <h3>Overwrite part of the disk with a pattern</h3>
<p>Overwrite 2048 bytes, starting at offset 1024 (hex 0x400), with the repeating binary pattern 01010101 10101010. (This operation is destructive!)</p>

<pre> $ nbdkit memory 4096
 $ nbdsh -u nbd://localhost -c 'h.pwrite(b&quot;\x55\xAA&quot; * 1024, 0x400)'
 $ nbddump nbd://localhost
 0000: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 │················│
 ☆
 0400: 55 aa 55 aa 55 aa 55 aa 55 aa 55 aa 55 aa 55 aa │U·U·U·U·U·U·U·U·│
 ☆
 0c00: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 │················│
 ☆
 0ff0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 │················│
 $ killall nbdkit
</pre>
<p>The <i>-c</i> parameter contains a Python expression which builds a bytearray containing the two byte pattern repeated 1024 times (length 2048 bytes), and calls the Python binding of <b><a href="/docs/linux/man/3-nbd_pwrite/">nbd_pwrite</a></b>(3). The second parameter is the offset to start writing from. For information about nbdkit, see <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1) and <b><a href="/docs/linux/man/1-nbdkit-memory-plugin/">nbdkit-memory-plugin</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display brief command line help and exit.</dd> 
<dt><b>--base-allocation</b></dt> 
<dd>Request the use of the &quot;base:allocation&quot; meta context, which is the most common context used with <b><a href="/docs/linux/man/3-nbd_block_status_64/">nbd_block_status_64</a></b>(3). This is equivalent to calling &quot;h.set_meta_context(nbd.CONTEXT_BASE_ALLOCATION)&quot; in the shell prior to connecting, and works even when combined with &quot;--uri&quot; (while attempting the same with &quot;-c&quot; would be too late).</dd> 
<dt><b>-c</b> 'COMMAND ...'</dt> 
 
<dt><b>--command</b> 'COMMAND ...'</dt> 
<dd>Instead of starting an interactive shell, run a command. This option can be specified multiple times in order to run multiple commands.</dd> 
<dt><b>-c -</b></dt> 
 
<dt><b>--command -</b></dt> 
<dd>Read standard input and execute it as a command.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not create the implicit handle &quot;h&quot;.</dd> 
<dt><b>--opt-mode</b></dt> 
<dd>Request that option mode be enabled, which gives fine-grained control over option negotiation after initially contacting the server but prior to actually using the export. This is equivalent to calling &quot;h.set_opt_mode(True)&quot; in the shell prior to connecting, and works even when combined with &quot;--uri&quot; (while attempting the same with &quot;-c&quot; would be too late).</dd> 
<dt><b>-u</b> URI</dt> 
 
<dt><b>--uri</b> URI</dt> 
<dd>Connect to the given NBD URI. This is equivalent to the &quot;h.connect_uri(URI)&quot; command in the shell. <p>Note that the connection is created prior to processing any &quot;-c&quot; commands, which prevents the use of configuration commands such as &quot;h.add_meta_context(&quot;NAME&quot;)&quot; from the command line when mixed with this option. The options &quot;--opt-mode&quot; and &quot;--base-allocation&quot; can be used to make this situation easier to manage.</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose libnbd messages. This has the same effect as setting the environment variable &quot;LIBNBD_DEBUG=1&quot;</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the package name and version and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libnbd/">libnbd</a></b>(3), <b><a href="/docs/linux/man/3-libnbd-python/">libnbd-python</a></b>(3), <b><a href="/docs/linux/man/3-libnbd-security/">libnbd-security</a></b>(3), <b><a href="/docs/linux/man/1-nbdcopy/">nbdcopy</a></b>(1), <b><a href="/docs/linux/man/1-nbddiscard/">nbddiscard</a></b>(1), <b><a href="/docs/linux/man/1-nbddump/">nbddump</a></b>(1), <b><a href="/docs/linux/man/1-nbdfuse/">nbdfuse</a></b>(1), <b><a href="/docs/linux/man/1-nbdinfo/">nbdinfo</a></b>(1), <b>nbdublk</b>(1), <b><a href="/docs/linux/man/1-nbdzero/">nbdzero</a></b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b><a href="/docs/linux/man/1-nbdkit/">nbdkit</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
