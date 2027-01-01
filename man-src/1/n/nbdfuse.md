---
title: "nbdfuse(1)"
name: "nbdfuse"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdfuse/"
description: "nbdfuse – mount a network block device in the local filesystem"
---

<p>nbdfuse – mount a network block device in the local filesystem</p> <h2>SYNOPSIS</h2>
<pre><code> nbdfuse [-C N|--connections N] [-d] [-o FUSE-OPTION] [-P PIDFILE]
         [-r] [-s] [-v|--verbose]
         MOUNTPOINT[/FILENAME] URI
 nbdfuse MOUNTPOINT[/FILENAME] [ CMD [ARGS ...] ]
 nbdfuse MOUNTPOINT[/FILENAME] --command CMD [ARGS ...]
 nbdfuse MOUNTPOINT[/FILENAME] --fd N
 nbdfuse MOUNTPOINT[/FILENAME] --tcp HOST PORT
 nbdfuse MOUNTPOINT[/FILENAME] --unix SOCKET
 nbdfuse MOUNTPOINT[/FILENAME] --vsock CID PORT</code></pre><p>To unmount:</p><pre><code> fusermount3 -u MOUNTPOINT</code></pre><p>Other options:</p><pre><code> nbdfuse --help
 nbdfuse --fuse-help
 nbdfuse -V|--version</code></pre><h2>DESCRIPTION</h2>
<p>nbdfuse is used to mount a Network Block Device (NBD) in the local filesystem. The NBD virtual file is mounted at <i>MOUNTPOINT/FILENAME</i> (defaulting to <i>MOUNTPOINT/nbd</i>). Reads and writes to the virtual file are turned into reads and writes to the NBD device.</p>
<p>In nbdfuse ≥ 1.6 you can also create a &quot;naked&quot; mountpoint by mounting over any regular file called <i>MOUNTPOINT</i> (the existing contents of the file do not matter).</p>
<p>The NBD server itself can be local or remote. The server can be specified as an NBD URI (like &quot;nbd://localhost&quot;), or as an NBD server running as a subprocess of nbdfuse (using &quot;[ ... ]&quot;), or in various other ways (see &quot;MODES&quot;).</p>
<p>Use &quot;fusermount3 -u MOUNTPOINT&quot; to unmount the filesystem after you have used it.</p> <h2>EXAMPLES</h2> <h3>Present a remote NBD server as a local file</h3>
<p>If there is a remote NBD server running on &quot;example.com&quot; at the default NBD port number (10809) then you can turn it into a local file by doing:</p>

<pre> $ mkdir dir
 $ nbdfuse dir nbd://example.com &amp;
 $ ls -l dir/
 total 0
 -rw-rw-rw-. 1 nbd nbd 1073741824 Jan  1 10:10 nbd
</pre>
<p>The file is called <i>dir/nbd</i> and you can read and write to it as if it is a normal file. Note that writes to the file will write to the remote NBD server. After using it, unmount it:</p>

<pre> $ fusermount3 -u dir
 $ rmdir dir
</pre> <h3>Use nbdkit to create a file backed by a temporary RAM disk</h3>
<p>Using &quot;[ ... ]&quot; you can run an NBD server as a subprocess. In this example <b>nbdkit</b>(1) is used to create a temporary file backed by a RAM disk:</p>

<pre> $ mkdir dir
 $ nbdfuse dir/ramdisk [ nbdkit --exit-with-parent memory 1G ] &amp;
 $ ls -l dir/
 total 0
 -rw-rw-rw-. 1 nbd nbd 1073741824 Jan  1 10:10 ramdisk
 $ dd if=/dev/urandom bs=1M count=100 of=mp/ramdisk conv=notrunc,nocreat
 100+0 records in
 100+0 records out
 104857600 bytes (105 MB, 100 MiB) copied, 2.08319 s, 50.3 MB/s
</pre>
<p>When you have finished with the RAM disk, you can unmount it as below which will cause nbdkit to exit and the RAM disk contents to be discarded:</p>

<pre> $ fusermount3 -u dir
 $ rmdir dir
</pre> <h3>Use qemu-nbd to read and modify a qcow2 file</h3>
<p>You can use <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8) as a subprocess to open any file format which qemu understands:</p>

<pre> $ mkdir dir
 $ nbdfuse dir/file.raw [ qemu-nbd -f qcow2 file.qcow2 ] &amp;
 $ ls -l dir/
 total 0
 -rw-rw-rw-. 1 nbd nbd 1073741824 Jan  1 10:10 file.raw
</pre>
<p>File <i>dir/file.raw</i> is in raw format, backed by <i>file.qcow2</i>. Any changes made to <i>dir/file.raw</i> are reflected into the qcow2 file. To unmount the file do:</p>

<pre> $ fusermount3 -u dir
 $ rmdir dir
</pre> <h3>Use nbdkit to create a local file from a file on a web server</h3>
<p><b>nbdkit</b>(1) is able to both access and transparently uncompress remote disk images on web servers, so you can convert them into virtual files:</p>

<pre> $ mkdir dir
 $ nbdfuse dir/disk.iso \
       [ nbdkit --exit-with-parent \
                curl --filter=xz \
                http://builder.libguestfs.org/fedora-30.xz ] &amp;
 $ ls -l dir/
 total 0
 -rw-rw-rw-. 1 nbd nbd 6442450944 Jan  1 10:10 disk.iso
 $ file dir/disk.iso
 dir/disk.iso: DOS/MBR boot sector
 $ qemu-system-x86_64 -m 4G \
       -drive file=dir/disk.iso,format=raw,if=virtio,snapshot=on
 $ fusermount3 -u dir
</pre>
<p>In this example we have used the virtual file to boot qemu, but qemu can much more efficiently access NBD servers directly so in the real world that would be the preferred method.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief command line help and exit.</dd> 
<dt><b>-C</b> N</dt> 
 
<dt><b>--connections</b> N</dt> 
<dd>If multi-conn is used, use N connections to the server. The default is 4. <p>Multi-conn is enabled by default when possible. Modes which run a subprocess, such as <i>--command</i> are not able to use multi-conn. Mode <i>--fd</i> also cannot use multi-conn. Also the server must advertise multi-conn (use <b>nbdinfo</b>(1) to query what the server supports).</p> <p>See &quot;THREAD MODEL&quot; below.</p> </dd> 
<dt><b>-C 1</b></dt> 
 
<dt><b>--connections 1</b></dt> 
<dd>Disable multi-conn. Only use a single connection to the NBD server. See &quot;THREAD MODEL&quot; below.</dd> 
<dt><b>--fuse-help</b></dt> 
<dd>Display FUSE options and exit. See <i>-o</i> below.</dd> 
<dt><b>-o</b> FUSE-OPTION</dt> 
<dd>Pass extra options to FUSE. To get a list of all the extra options supported by FUSE, use <i>--fuse-help</i>. <p>Some potentially useful FUSE options:</p> </dd>
</dl> <dl> 
<dt><b>-o</b> <b>allow_other</b></dt> 
<dd>Allow other users to see the filesystem. This option has no effect unless you enable it globally in <i>/etc/fuse.conf</i>.</dd> 
<dt><b>-o</b> <b>kernel_cache</b></dt> 
<dd>Allow the kernel to cache files (reduces the number of reads that have to go through the <b>libnbd</b>(3) API). This is generally a good idea if you can afford the extra memory usage.</dd> 
<dt><b>-o</b> <b>uid=</b>N</dt> 
 
<dt><b>-o</b> <b>gid=</b>N</dt> 
<dd>Use these options to map UIDs and GIDs.</dd>
</dl> 
<dl> 
<dt><b>-P</b> PIDFILE</dt> 
 
<dt><b>--pidfile</b> PIDFILE</dt> 
<dd>When nbdfuse is ready to serve, write the nbdfuse process ID (PID) to <i>PIDFILE</i>. This can be used in scripts to wait until nbdfuse is ready. Note you mustn't try to kill nbdfuse. Use &quot;fusermount3 -u&quot; to unmount the mountpoint which will cause nbdfuse to exit cleanly.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--readonly</b></dt> 
<dd>Access the network block device read-only. The virtual file will have read-only permissions, and any writes will return errors. <p>If the remote NBD server is read-only then this flag is added automatically. (Check &quot;is_read_only:&quot; field in the output of <b>nbdinfo</b>(1)).</p> </dd> 
<dt><b>-s</b></dt> 
<dd>Use single-threaded FUSE operations. See &quot;THREAD MODEL&quot; below.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
 
<dt><b>-d</b></dt> 
<dd>Enable verbose messages to stderr. This enables libnbd debugging and other messages. The <i>-d</i> option is an alias, used for compatibility with other FUSE programs.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the package name and version and exit.</dd>
</dl> <h2>MODES</h2>
<p>Modes are used to select the NBD server. Possible modes are:</p>
<dl> 
<dt>nbdfuse MOUNTPOINT URI</dt> 
<dd>This mode uses an NBD URI (see <b>nbd_connect_uri</b>(3) and https://github.com/NetworkBlockDevice/nbd/blob/master/doc/uri.md). For example this specifies a TLS-encrypted connection to &quot;example.com&quot; port 10809, with export name &quot;disk&quot;:  <pre> nbdfuse dir nbds://example.com/disk
    </pre> </dd> 
<dt>nbdfuse MOUNTPOINT <b>[</b> CMD [ARGS ...] <b>]</b></dt> 
<dd>Run an NBD server as a subprocess. In this mode an NBD server can be run directly from the command line with nbdfuse communicating with the server over a socket. This requires that the NBD server supports systemd socket activation. See &quot;EXAMPLES&quot; above and <b>nbd_connect_systemd_socket_activation</b>(3).</dd> 
<dt>nbdfuse MOUNTPOINT <b>--command</b> CMD [ARGS ...]</dt> 
<dd>Select command mode. In this mode an NBD server can be run directly from the command line with nbdfuse communicating with the server over the server’s stdin/stdout. Normally you would use this with &quot;nbdkit -s&quot;. See <b>nbd_connect_command</b>(3).</dd> 
<dt>nbdfuse MOUNTPOINT <b>--fd</b> N</dt> 
<dd>Select file descriptor mode. In this mode a connected socket is passed to nbdfuse. nbdfuse connects to the socket on the numbered file descriptor. See also <b>nbd_connect_socket</b>(3).</dd> 
<dt>nbdfuse MOUNTPOINT <b>--tcp</b> HOST PORT</dt> 
<dd>Select TCP mode. Connect to an NBD server on a host and port over an unencrypted TCP socket. See also <b>nbd_connect_tcp</b>(3).</dd> 
<dt>nbdfuse MOUNTPOINT <b>--unix</b> SOCKET</dt> 
<dd>Select Unix mode. Connect to an NBD server on a Unix domain socket. See also <b>nbd_connect_unix</b>(3).</dd> 
<dt>nbdfuse MOUNTPOINT <b>--vsock</b> CID PORT</dt> 
<dd>Select vsock mode. Connect to an NBD server on a &quot;AF_VSOCK&quot; socket. See also <b>nbd_connect_vsock</b>(3).</dd>
</dl> <h2>THREAD MODEL</h2>
<p>This section describes how the current version of nbdfuse works. Previous versions worked differently in the past, and future versions may work differently in the future.</p>
<p>nbdfuse is always multithreaded.</p>
<p>nbdfuse will try to open multiple network connections to the NBD server if possible (called &quot;multi-conn&quot;). This usually improves performance. Some things which <i>disable</i> multi-conn are:</p>
<ul> <li>using &quot;[ CMD ... ]&quot; or <i>--command</i> or <i>--fd</i> modes</li> <li>using <i>-C 1</i></li> <li>the NBD server does not advertise multi-conn (check using <b>nbdinfo</b>(1))</li>
</ul>
<p>You can control how many connections are made using the <i>-C</i> flag.</p>
<p>nbdfuse runs one thread per connection to service NBD commands (these are called &quot;operation threads&quot;). In addition, FUSE itself creates multiple threads to deal with requests coming from the <i>fuse.ko</i> kernel module. The number of threads that FUSE can create is described in the FUSE documentation, but with many parallel accesses to the virtual file there may be many more FUSE threads created than operation threads, and this should lead to good performance. FUSE requests (like read, write or trim) are multiplexed on to the operation threads (= connections) at random. Each operation thread can handle multiple requests in parallel.</p>
<p>Using the <i>-s</i> flag causes FUSE the only run a single thread, but there may still be multiple operation threads.</p> <h2>NOTES</h2> <h3>Loop mounting</h3>
<p>It is tempting (and possible) to loop mount the file. However this will be very slow and may sometimes deadlock. Better alternatives are to use <b><a href="/docs/linux/man/8-nbd-client/">nbd-client</a></b>(8) or <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8), or more securely <b>libguestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) or <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) which can all access NBD servers.</p> <h3>As a way to access NBD servers</h3>
<p>You can use this to access NBD servers, but it is usually better (and definitely much faster) to use <b>libnbd</b>(3) directly instead. To access NBD servers from the command line, look at <b>nbdsh</b>(1). To copy to and from an NBD server use <b>nbdcopy</b>(1).</p> <h2>COMPARISON TO OTHER TOOLS</h2> <h3>Compared to &quot;nbd-client&quot;</h3>
<p>This program is similar in concept to <b><a href="/docs/linux/man/8-nbd-client/">nbd-client</a></b>(8) (which turns NBD into <i>/dev/nbdX</i> device nodes), except:</p>
<ul> <li>nbd-client is faster because it uses a special kernel module</li> <li>nbd-client requires root, but nbdfuse can be used by any user</li> <li>nbdfuse virtual files can be mounted anywhere in the filesystem</li> <li>nbdfuse uses libnbd to talk to the NBD server</li> <li>nbdfuse requires FUSE support in the kernel</li>
</ul> <h3>Compared to &quot;qemu-nbd&quot;</h3>
<p><b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8) can also attach itself to <i>/dev/nbdX</i> device nodes. The differences from nbdfuse are similar to the list above.</p> <h2>SEE ALSO</h2>
<p><b>libnbd</b>(3), <b>nbdcopy</b>(1), <b>nbddiscard</b>(1), <b>nbddump</b>(1), <b>nbdinfo</b>(1), <b>nbdsh</b>(1), <b>nbdublk</b>(1), <b>nbdzero</b>(1), <b><a href="/docs/linux/man/1-fusermount3/">fusermount3</a></b>(1), <b><a href="/docs/linux/man/8-mount-fuse3/">mount.fuse3</a></b>(8), <b>nbd_connect_uri</b>(3), <b>nbd_connect_command</b>(3), <b>nbd_connect_socket</b>(3), <b>nbd_connect_systemd_socket_activation</b>(3), <b>nbd_connect_tcp</b>(3), <b>nbd_connect_unix</b>(3), <b>nbd_connect_vsock</b>(3), <b>libguestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1), <b>nbdkit</b>(1), <b>nbdkit-loop</b>(1), <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8), <b><a href="/docs/linux/man/8-nbd-client/">nbd-client</a></b>(8).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
