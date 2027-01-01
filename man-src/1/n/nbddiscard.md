---
title: "nbddiscard(1)"
name: "nbddiscard"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbddiscard/"
description: "nbddiscard, nbdzero – discard or zero all data on a Network Block Device"
---

<p>nbddiscard, nbdzero – discard or zero all data on a Network Block Device</p> <h2>SYNOPSIS</h2>
<pre><code> nbddiscard [-c|--check] [-z|--zero] [--fast-zero]
            [-q|--quiet] [-v|--verbose] [-y|--yes]
            [-o|--offset OFFSET] [-l|--length LENGTH] NBD-URI
 nbddiscard -V|--version
 nbddiscard -h|--help
 nbdzero [-c|--check] [--fast-zero]
         [-q|--quiet] [-v|--verbose] [-y|--yes]
         [-o|--offset OFFSET] [-l|--length LENGTH] NBD-URI
 nbdzero -V|--version
 nbdzero -h|--help</code></pre><h2>DESCRIPTION</h2>
<p>nbddiscard discards all data on a Network Block Device (NBD) endpoint. If supported, this frees up the backing storage and makes the device completely sparse. For example, if an NBD server is running locally on port 10809 you could do:</p>

<pre> $ nbddiscard nbd://localhost
 PERMANENTLY ERASE everything on nbd://localhost bytes 0 - 1073741823
 (y/N)? y
</pre>
<p>nbdzero is the same, but the data is replaced by allocated, zeroed blocks.</p>
<p><b>All data in the discarded or zeroed region is PERMANENTLY ERASED.</b></p>
<p>For information about NBD URIs, see <b>nbd_connect_uri</b>(3).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
 
<dt><b>--check</b></dt> 
<dd>Rather than modify the disk, merely check whether it is already sparse, or with <i>-z</i> that it already reads as zero.</dd> 
<dt><b>--fast-zero</b></dt> 
<dd>Attempt fast zero (see <b>nbd_can_fast_zero</b>(3)), which implies <i>--zero</i>. <p>Not all servers support the fast zero flag, but those that do promise that an attempted fast zero operation will either complete more quickly than explicitly writing zeroes to the image, or that it will immediately fail because the operation is not inherently faster.</p> </dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display brief command line help and exit.</dd> 
<dt><b>-l</b> LENGTH</dt> 
 
<dt><b>--length</b> LENGTH</dt> 
<dd>Instead of discarding to the end of the disk, discard only length bytes. You can use the normal suffixes like &quot;K&quot;, &quot;M&quot; etc.</dd> 
<dt><b>-o</b> OFFSET</dt> 
 
<dt><b>--offset</b> OFFSET</dt> 
<dd>Instead of starting from the beginning of the disk, start at the given offset. You can use the normal suffixes like &quot;K&quot;, &quot;M&quot; etc.</dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Quiet mode, do not print any warnings.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose libnbd messages. This has the same effect as setting the environment variable &quot;LIBNBD_DEBUG=1&quot;</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the package name and version and exit.</dd> 
<dt><b>-y</b></dt> 
 
<dt><b>--yes</b></dt> 
<dd>Assume yes to all questions. This will proceed straight to erasing your data. Use this in scripts to avoid interactivity.</dd> 
<dt><b>-z</b></dt> 
 
<dt><b>--zero</b></dt> 
<dd>Zero, instead of discarding. nbdzero is just nbddiscard with <i>-z</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3), <b>libnbd-python</b>(3), <b>nbd_connect_uri</b>(3), <b>nbdcopy</b>(1), <b>nbddump</b>(1), <b>nbdfuse</b>(1), <b>nbdinfo</b>(1), <b>nbdsh</b>(1), <b>nbdublk</b>(1), <b><a href="/docs/linux/man/8-blkdiscard/">blkdiscard</a></b>(8), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
