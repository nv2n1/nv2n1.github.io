---
title: "nbddump(1)"
name: "nbddump"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbddump/"
description: "nbddump – hexdump the content of a disk over NBD"
---

<p>nbddump – hexdump the content of a disk over NBD</p> <h2>SYNOPSIS</h2>
<pre><code> nbddump [-n N|--length N] [-o N|--offset N] NBD</code></pre><p>"NBD" is an NBD URI or subprocess:</p><pre><code> NBD := nbd://... | nbd+unix:// (or other URI formats)
      | [ CMD ARGS ... ]
 nbddump --help
 nbddump --version</code></pre><h2>DESCRIPTION</h2>
<p>nbddump prints the content of a disk from an NBD server using the usual hexdump format:</p>

<pre> $ nbddump nbd://localhost
 0000: 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 │················│
 0010: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 │················│
 ☆
 0100: 68 65 6c 6c 6f 2c 20 77 6f 72 6c 64 21 00 00 00 │hello, world!···│
 0110: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 │················│
 ☆
 1000: 00 00 00 21                                     │···!            │
</pre> <h3>Output format</h3>
<p>The first field (before the &quot;:&quot;) is the offset within the file, in hexadecimal.</p>
<p>The second field shows the hex codes of bytes read from the file.</p>
<p>The third field shows the ASCII equivalent characters (if printable).</p>
<p>A splat character (&quot;☆&quot;) indicates lines of repeated output which have been squashed. (Note this is not just for lines of zero bytes, but any case where the next line shown would be the same as the previous line.)</p> <h3>Subprocess</h3>
<p>nbddump can also run an NBD server as a subprocess. This requires an NBD server which understands systemd socket activation, such as <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8) or <b>nbdkit</b>(1).</p>
<p>For example, to dump out a qcow2 file as raw data:</p>

<pre> $ nbddump -- [ qemu-nbd -r -f qcow2 file.qcow2 ]
</pre>
<p>To dump out an empty floppy disk created by <b>nbdkit-floppy-plugin</b>(1):</p>

<pre> $ mkdir /var/tmp/empty
 $ nbddump -- [ nbdkit floppy /var/tmp/empty ]
 0000: 00 00 00 4d 53 57 49 4e 34 2e 31 00 00 00 00 00 |...MSWIN4.1.....|
 0010: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 |................|
 ☆
 01b0: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 fe |................|
 01c0: ff ff 0c fe ff ff 00 08 00 00 80 00 00 00 00 00 |................|
</pre>
<p>To dump out some test data using <b>nbdkit-data-plugin</b>(1):</p>

<pre> $ nbddump -- [ nbdkit data ' @0x1000 &quot;hello!&quot; ' ]
 0000: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 │················│
 ☆
 1000: 68 65 6c 6c 6f 21                               │hello!          │
</pre>
<p>Note that &quot;[ ... ]&quot; are separate parameters, and must be surrounded by spaces. &quot;--&quot; separates nbddump parameters from subprocess parameters.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief command line help and exit.</dd> 
<dt><b>--color</b></dt> 
 
<dt><b>--colour</b></dt> 
 
<dt><b>--no-color</b></dt> 
 
<dt><b>--no-colour</b></dt> 
<dd>Enable or disable ANSI colours in output. By default we use colours if the output seems to be a terminal, and disable them if not.</dd> 
<dt><b>--length=</b>N</dt> 
 
<dt><b>--limit=</b>N</dt> 
 
<dt><b>-n</b> N</dt> 
<dd>Dump up to <i>N</i> bytes and then stop.</dd> 
<dt><b>--offset=</b>N</dt> 
 
<dt><b>--skip=</b>N</dt> 
 
<dt><b>-o</b> N</dt> 
<dd>Start the dump at offset <i>N</i> bytes.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the package name and version and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3), <b>nbdcopy</b>(1), <b>nbddiscard</b>(1), <b>nbdfuse</b>(1), <b>nbdinfo</b>(1), <b>nbdsh</b>(1), <b>nbdzero</b>(1), <b><a href="/docs/linux/man/1-hexdump/">hexdump</a></b>(1), <b><a href="/docs/linux/man/1-file/">file</a></b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b>nbdkit</b>(1), <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
