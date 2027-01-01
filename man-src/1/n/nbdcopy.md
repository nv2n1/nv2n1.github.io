---
title: "nbdcopy(1)"
name: "nbdcopy"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdcopy/"
description: "nbdcopy – copy to and from an NBD server"
---

<p>nbdcopy – copy to and from an NBD server</p> <h2>SYNOPSIS</h2>
<pre><code> nbdcopy [--allocated] [--blkhash=DIGEST] [--blkhash-file=FILE]
         [-C N|--connections=N]
         [--destination-is-zero|--target-is-zero] [--flush]
         [--no-extents] [-p|--progress|--progress=FD]
         [--queue-size=N] [--request-size=N] [-R N|--requests=N]
         [-S N|--sparse=N] [--synchronous] [-T N|--threads=N]
         [-v|--verbose]
         SOURCE DESTINATION
 SOURCE, DESTINATION := - | FILE | DEVICE | NBD-URI | [ CMD ARGS ... ]
 DESTINATION += null:
 nbdcopy --help
 nbdcopy -V|--version</code></pre><h2>EXAMPLES</h2> <h3>nbdcopy nbd://example.com local.img</h3>
<p>This copies everything from the NBD server at &quot;example.com&quot; to a local file called <i>local.img</i>.</p> <h3>nbdcopy nbd://example.com - | file -</h3>
<p>This streams the first part of the disk on the NBD server at &quot;example.com&quot; into the <b><a href="/docs/linux/man/1-file/">file</a></b>(1) command. Note here that &quot;-&quot; means to stream to stdout (and therefore into the pipe to the file command).</p>
<p><b>nbdinfo</b>(1) is another way to detect the content on an NBD server.</p> <h3>nbdcopy -p /dev/sdX &quot;nbd+unix:///?socket=/tmp/unixsock&quot;</h3>
<p>Copy the full local hard disk &quot;/dev/sdX&quot; to the NBD server listening on the Unix domain socket <i>/tmp/unixsock</i>. Because of the <i>-p</i> option this will print a progress bar.</p> <h3>nbdcopy nbd://server1 nbd://server2</h3>
<p>Copy a full disk from one NBD server to another.</p> <h3>nbdcopy nbd://server1 nbd://server2 --blkhash</h3>
<p>Copy a full disk from one NBD server to another, computing the blkhash (similar to a checksum) of the disk and printing that.</p> <h3>nbdcopy -- [ qemu-nbd -r -f qcow2 https://example.com/disk.qcow2 ] -</h3>
<p>Run <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8) as a subprocess to open URL &quot;https://example.com/disk.qcow2&quot;, which is then streamed to stdout (&quot;-&quot;), converted to blocks of raw format data. Note &quot;--&quot; to prevent qemu-nbd flags from being interpreted as nbdcopy flags.</p> <h3>cat disk1 disk2 | nbdcopy -- - [ qemu-nbd -f qcow2 output.qcow2 ]</h3>
<p>Concatenate two raw-format disk images into the qcow2 file <i>output.qcow2</i>. The output file has to be precreated.</p> <h3>nbdcopy nbd://server null:</h3>
<p>Read the contents of the NBD server as fast as possible and throw it away (write it to a virtual null device). This is useful for benchmarking NBD servers and/or nbdcopy.</p> <h2>DESCRIPTION</h2>
<p>nbdcopy copies to and from an NBD server. It can upload a local file to an NBD server, or download the contents of an NBD server to a local file, device or stdin/stdout. It can also copy between NBD servers.</p>
<p>The local file can be a file, a block device (eg. &quot;/dev/cdrom&quot;), or &quot;-&quot; which means stream in from stdin or stream out to stdout.</p>
<p>The NBD server can be specified using an NBD URI (like &quot;nbd://localhost&quot;). The NBD server can be local or remote, and encryption can be used if libnbd was built with encryption support. Alternately you can use square brackets around a <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8) or <b>nbdkit</b>(1) command to run the NBD server as a subprocess of nbdcopy.</p>
<p>The destination may be the special word &quot;null:&quot; to throw away the output.</p>
<p>For more complex copying operations including converting between disk formats use &quot;qemu-img convert&quot;, see <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief command line help and exit.</dd> 
<dt><b>--allocated</b></dt> 
<dd>Normally nbdcopy tries to create sparse output (with holes) if the destination supports that. It does this in two ways: either using extent information from the source to copy holes (see <i>--no-extents</i>), or by detecting runs of zeroes (see <i>-S</i>). If you use <i>--allocated</i> then nbdcopy creates a fully allocated, non-sparse output on the destination.</dd> 
<dt><b>--blkhash</b></dt> 
 
<dt><b>--blkhash=md5</b></dt> 
 
<dt><b>--blkhash=md5/</b>SIZE</dt> 
 
<dt><b>--blkhash=sha1</b></dt> 
 
<dt><b>--blkhash=sha1/</b>SIZE</dt> 
 
<dt><b>--blkhash=sha256</b></dt> 
 
<dt><b>--blkhash=sha256/</b>SIZE</dt> 
 
<dt><b>--blkhash=sha512</b></dt> 
 
<dt><b>--blkhash=sha512/</b>SIZE</dt> 
<dd>Compute the blkhash of the disk image during the copy and print it at the end. Blkhash (https://gitlab.com/nirs/blkhash) is an algorithm similar to a checksum except that it can be computed in parallel. Note that it is not compatible with programs like <b><a href="/docs/linux/man/1-cksum/">cksum</a></b>(1) or <b><a href="/docs/linux/man/1-sha256sum/">sha256sum</a></b>(1). Using this option will make nbdcopy slower. <p>You can choose the digest function from &quot;md5&quot;, &quot;sha1&quot;, &quot;sha256&quot; (recommended), or &quot;sha512&quot;. You can also choose the block size, the default being &quot;64k&quot; (recommended).</p> <p>The <i>--blkhash</i> option without parameters selects sha256/64k.</p> <p>To compute the blkhash of a file without copying it, you can do:</p>  <pre> nbdcopy --blkhash -- disk.raw null:
    </pre> <p>or if the format is qcow2:</p>  <pre> nbdcopy --blkhash -- [ qemu-nbd -f qcow2 disk.qcow2 ] null:
    </pre> </dd> 
<dt><b>--blkhash-file=</b>FILE</dt> 
<dd>If <i>--blkhash</i> is selected, choose where to print the blkhash to. The default is stdout.</dd> 
<dt><b>-C</b> N</dt> 
 
<dt><b>--connections=</b>N</dt> 
<dd>Set the maximum number of NBD connections (&quot;multi-conn&quot;). By default nbdcopy will try to use multi-conn with up to 4 connections if the NBD server supports it. If copying between NBD servers then nbdcopy cannot use multi-conn if either of the servers does not support it.</dd> 
<dt><b>--destination-is-zero</b></dt> 
 
<dt><b>--target-is-zero</b></dt> 
<dd>Assume the destination is already zeroed. This allows nbdcopy to skip copying blocks of zeroes from the source to the destination. <p>This is not safe unless the destination device is already zeroed. <b>nbddiscard</b>(1) or <b>nbdzero</b>(1) can be used first.</p> <p>Alias <i>--target-is-zero</i> is provided for compatibility with <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1).</p> </dd> 
<dt><b>--flush</b></dt> 
<dd>Flush writes to ensure that everything is written to persistent storage before nbdcopy exits.</dd> 
<dt><b>--no-extents</b></dt> 
<dd>Normally nbdcopy uses extent metadata to skip over parts of the source disk which contain holes. If you use this flag, nbdcopy ignores extent information and reads everything, which is usually slower. You might use this flag in two situations: the source NBD server has incorrect metadata information; or the source has very slow extent querying so it's faster to simply read all of the data.</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--progress</b></dt> 
<dd>Display a progress bar.</dd> 
<dt><b>--progress=</b>FD</dt> 
<dd>Write a progress bar to the file descriptor &quot;FD&quot; (a number) in a format which is easily parsable by other programs. nbdcopy will periodically write the string &quot;N/100\n&quot; (where N is an integer between 0 and 100) to the file descriptor. <p>To get nbdcopy to write the progress bar to a file you can use the following shell commands:</p>  <pre> exec 3&gt;/tmp/progress
 nbdcopy --progress=3 ...
 exec 3&gt;&amp;-
    </pre> </dd> 
<dt><b>--queue-size=</b>N</dt> 
<dd>Set the maximum number of bytes to queue for in flight requests. The default value is 16 MiB, allowing up to 64 256k requests per NBD connection. If you use larger <b>--request-size</b> you may want to increase this value.</dd> 
<dt><b>--request-size=</b>N</dt> 
<dd>Set the maximum request size in bytes. The maximum value is 32 MiB, specified by the NBD protocol.</dd> 
<dt><b>-R</b> N</dt> 
 
<dt><b>--requests=</b>N</dt> 
<dd>Set the maximum number of requests in flight per NBD connection.</dd> 
<dt><b>-S</b> N</dt> 
 
<dt><b>--sparse=</b>N</dt> 
<dd>Detect all zero blocks of size N (bytes) and make them sparse on the output. You can also turn off sparse detection using <i>-S 0</i>. The default is 4096 bytes, or the destination preferred block size, whichever is larger.</dd> 
<dt><b>--synchronous</b></dt> 
<dd>Force synchronous copying using the <b>libnbd</b>(3) synchronous (&quot;high level&quot;) API. This is slow but may be necessary for some broken NBD servers which cannot handle multiple requests in flight. This mode is also used when streaming to and from stdio, pipes and sockets.</dd> 
<dt><b>-T</b> N</dt> 
 
<dt><b>--threads=</b>N</dt> 
<dd>Use up to N threads for copying. By default this is set to the number of processor cores available. <p>Note <i>--threads=0</i> means autodetect and <i>--threads=1</i> means use a single thread.</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Verbose output. This enables debug in libnbd (see <b>nbd_set_debug</b>(3)) as well as printing other useful information.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the package name and version and exit.</dd>
</dl> <h2>MULTI-CONN, THREADS, REQUESTS IN FLIGHT</h2>
<p>The three options <i>--connections</i>, <i>--threads</i> and <i>--requests</i> are related and control the amount of parallelism available. The defaults should ensure a reasonable amount of parallelism if possible and you don’t need to adjust them, but this section tries to describe what is going on.</p>
<p>Firstly if either side of the copy is streaming to or from stdio, a pipe, or a socket, or if you use the <i>--synchronous</i> option, then nbdcopy works in synchronous mode with no parallelism, and nothing else in this section applies.</p>
<p>The <i>--connections=N</i> option controls NBD multi-conn (see &quot;Multi-conn&quot; in <b>libnbd</b>(3)), opening up to N connections to the NBD server (or to both NBD servers if copying between NBD servers). This defaults to 4. The NBD servers must support and advertise multi-conn. For <b>nbdkit</b>(1) availability of multi-conn can depend on the plugin. You can use <b>nbdinfo</b>(1) to find out if a particular NBD server is advertising multi-conn. If the NBD server doesn’t advertise multi-conn then only one connection will be opened regardless of the <i>--connections</i> flag.</p>
<p>When copying between two NBD servers, the number of connections is limited to the minimum multi-conn supported on both sides. For the purposes of this calculation, you can consider local files and block devices as supporting infinite multi-conn.</p>
<p>When you run an NBD server as a subprocess (using the &quot;[ ... ]&quot; syntax) multi-conn cannot be used.</p>
<p>The <i>--threads=N</i> option allows nbdcopy to start up to N threads (defaulting to the number of cores). However nbdcopy cannot use more threads than the number of NBD connections.</p>
<p>The <i>--requests=N</i> option controls the maximum number of requests in flight on each NBD connection. This enables the NBD server to process requests in parallel even when multi-conn isn’t available or when using a single thread. The default is chosen to allow a reasonable amount of parallelism without using too much memory.</p>
<p>Because of this parallelism, nbdcopy does not read or write blocks in order. If for some reason you require that blocks are copied in strict order then you must use <i>--synchronous</i>.</p> <h2>RUNNING NBD SERVER AS A SUBPROCESS</h2>
<p>Instead of connecting to an already running server using an NBD URI, you can run an NBD server as a subprocess using:</p>

<pre> nbdcopy -- [ CMD ARGS ... ] ...
</pre>
<p>This requires the server to support systemd socket activation, which both <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8) and <b>nbdkit</b>(1) support (see also <b>nbd_connect_systemd_socket_activation</b>(3)).</p>
<p>&quot;[&quot; and &quot;]&quot; must be separate command line parameters. You will usually need to use &quot;--&quot; to stop nbdcopy from misinterpreting NBD server flags as nbdcopy flags. Both the source and destination may be subprocesses. nbdcopy cleans up the subprocess on exit.</p>
<p>Some examples follow.</p> <h3>nbdcopy -- [ qemu-nbd -f qcow2 disk.qcow2 ] - | hexdump -C</h3>
<p>In this example, <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8) is run as a subprocess. The subprocess opens <i>disk.qcow2</i> and exposes it as NBD to nbdcopy. nbdcopy streams this to stdout (&quot;-&quot;) into the pipe which is read by <b><a href="/docs/linux/man/1-hexdump/">hexdump</a></b>(1). (See also <b>nbddump</b>(1))</p> <h3>nbdcopy -- [ qemu-nbd -f qcow2 disk.qcow2 ] [ nbdkit memory 1G ]</h3>
<p>Two subprocesses are created, <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8) as the source and <b>nbdkit</b>(1) as the destination. The qcow2 file is converted to raw and stored temporarily in the RAM disk (<b>nbdkit-memory-plugin</b>(1)).</p>
<p>When nbdcopy exits both servers are killed and the RAM disk goes away, so this command has no overall effect, but is useful for testing.</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3), <b>nbddiscard</b>(1), <b>nbddump</b>(1), <b>nbdfuse</b>(1), <b>nbdinfo</b>(1), <b>nbdsh</b>(1), <b>nbdublk</b>(1), <b>nbdzero</b>(1), <b>nbdkit</b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), https://gitlab.com/nirs/blkhash, <b>blksum</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
