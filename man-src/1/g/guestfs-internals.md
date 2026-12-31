---

title: "guestfs-internals(1)"
name: "guestfs-internals"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guestfs-internals/"
description: "guestfs-internals – architecture and internals of libguestfs"
---

<p>guestfs-internals – architecture and internals of libguestfs</p> <h2>DESCRIPTION</h2>
<p>This manual page is for hackers who want to understand how libguestfs works internally. This is just a description of how libguestfs works now, and it may change at any time in the future.</p> <h2>ARCHITECTURE</h2>
<p>Internally, libguestfs is implemented by running an appliance (a special type of small virtual machine) using <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1). Qemu runs as a child process of the main program.</p>

<pre> ┌───────────────────┐
 │ main program      │
 │                   │
 │                   │           child process / appliance
 │                   │          ┌──────────────────────────┐
 │                   │          │ qemu                     │
 ├───────────────────┤   RPC    │      ┌─────────────────┐ │
 │ libguestfs  ◀╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍╍▶ guestfsd        │ │
 │                   │          │      ├─────────────────┤ │
 └───────────────────┘          │      │ Linux kernel    │ │
                                │      └────────┬────────┘ │
                                └───────────────│──────────┘
                                                │
                                                │ virtio-scsi
                                         ┌──────┴──────┐
                                         │  Device or  │
                                         │  disk image │
                                         └─────────────┘
</pre>
<p>The library, linked to the main program, creates the child process and hence the appliance in the &quot;guestfs_launch&quot; in <b>guestfs</b>(3) function.</p>
<p>Inside the appliance is a Linux kernel and a complete stack of userspace tools (such as LVM and ext2 programs) and a small controlling daemon called &quot;guestfsd&quot;. The library talks to &quot;guestfsd&quot; using remote procedure calls (RPC). There is a mostly one-to-one correspondence between libguestfs API calls and RPC calls to the daemon. Lastly the disk image(s) are attached to the qemu process which translates device access by the appliance’s Linux kernel into accesses to the image.</p>
<p>A common misunderstanding is that the appliance &quot;is&quot; the virtual machine. Although the disk image you are attached to might also be used by some virtual machine, libguestfs doesn't know or care about this. (But you will care if both libguestfs’s qemu process and your virtual machine are trying to update the disk image at the same time, since these usually results in massive disk corruption).</p> <h2>STATE MACHINE</h2>
<p>libguestfs uses a state machine to model the child process:</p>

<pre>                         |
          guestfs_create / guestfs_create_flags
                         |
                         |
                     ____V_____
                    /          \
                    |  CONFIG  |
                    \__________/
                       ^   ^  \
                       |    \  \ guestfs_launch
                       |    _\__V______
                       |   /           \
                       |   | LAUNCHING |
                       |   \___________/
                       |       /
                       |  guestfs_launch
                       |     /
                     __|____V
                    /        \
                    | READY  |
                    \________/
</pre>
<p>The normal transitions are (1) CONFIG (when the handle is created, but there is no child process), (2) LAUNCHING (when the child process is booting up), (3) READY meaning the appliance is up, actions can be issued to, and carried out by, the child process.</p>
<p>The guest may be killed by &quot;guestfs_kill_subprocess&quot; in <b>guestfs</b>(3), or may die asynchronously at any time (eg. due to some internal error), and that causes the state to transition back to CONFIG.</p>
<p>Configuration commands for qemu such as &quot;guestfs_set_path&quot; in <b>guestfs</b>(3) can only be issued when in the CONFIG state.</p>
<p>The API offers one call that goes from CONFIG through LAUNCHING to READY. &quot;guestfs_launch&quot; in <b>guestfs</b>(3) blocks until the child process is READY to accept commands (or until some failure or timeout). &quot;guestfs_launch&quot; in <b>guestfs</b>(3) internally moves the state from CONFIG to LAUNCHING while it is running.</p>
<p>API actions such as &quot;guestfs_mount&quot; in <b>guestfs</b>(3) can only be issued when in the READY state. These API calls block waiting for the command to be carried out. There are no non-blocking versions, and no way to issue more than one command per handle at the same time.</p>
<p>Finally, the child process sends asynchronous messages back to the main program, such as kernel log messages. You can register a callback to receive these messages.</p> <h2>INTERNALS</h2> <h3>APPLIANCE BOOT PROCESS</h3>
<p>This process has evolved and continues to evolve. The description here corresponds only to the current version of libguestfs and is provided for information only.</p>
<p>In order to follow the stages involved below, enable libguestfs debugging (set the environment variable &quot;LIBGUESTFS_DEBUG=1&quot;).</p>
<dl> 
<dt>Create the appliance</dt> 
<dd>&quot;supermin --build&quot; is invoked to create the kernel, a small initrd and the appliance. <p>The appliance is cached in <i>/var/tmp/.guestfs-&lt;UID&gt;</i> (or in another directory if &quot;LIBGUESTFS_CACHEDIR&quot; or &quot;TMPDIR&quot; are set).</p> <p>For a complete description of how the appliance is created and cached, read the <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1) man page.</p> </dd> 
<dt>Start qemu and boot the kernel</dt> 
<dd>qemu is invoked to boot the kernel.</dd> 
<dt>Run the initrd</dt> 
<dd>&quot;supermin --build&quot; builds a small initrd. The initrd is not the appliance. The purpose of the initrd is to load enough kernel modules in order that the appliance itself can be mounted and started. <p>The initrd is a cpio archive called <i>/var/tmp/.guestfs-&lt;UID&gt;/appliance.d/initrd</i>.</p> <p>When the initrd has started you will see messages showing that kernel modules are being loaded, similar to this:</p>  <pre> supermin: ext2 mini initrd starting up
 supermin: mounting /sys
 supermin: internal insmod libcrc32c.ko
 supermin: internal insmod crc32c-intel.ko
    </pre> </dd> 
<dt>Find and mount the appliance device</dt> 
<dd>The appliance is a sparse file containing an ext2 filesystem which contains a familiar (although reduced in size) Linux operating system. It would normally be called <i>/var/tmp/.guestfs-&lt;UID&gt;/appliance.d/root</i>. <p>The regular disks being inspected by libguestfs are the first devices exposed by qemu (eg. as <i>/dev/vda</i>).</p> <p>The last disk added to qemu is the appliance itself (eg. <i>/dev/vdb</i> if there was only one regular disk).</p> <p>Thus the final job of the initrd is to locate the appliance disk, mount it, and switch root into the appliance, and run <i>/init</i> from the appliance.</p> <p>If this works successfully you will see messages such as:</p>  <pre> supermin: picked /sys/block/vdb/dev as root device
 supermin: creating /dev/root as block special 252:16
 supermin: mounting new root on /root
 supermin: chroot
 Starting /init script ...
    </pre> <p>Note that &quot;Starting /init script ...&quot; indicates that the appliance's init script is now running.</p> </dd> 
<dt>Initialize the appliance</dt> 
<dd>The appliance itself now initializes itself. This involves starting certain processes like &quot;udev&quot;, possibly printing some debug information, and finally running the daemon (&quot;guestfsd&quot;).</dd> 
<dt>The daemon</dt> 
<dd>Finally the daemon (&quot;guestfsd&quot;) runs inside the appliance. If it runs you should see:  <pre> verbose daemon enabled
    </pre> <p>The daemon expects to see a named virtio-serial port exposed by qemu and connected on the other end to the library.</p> <p>The daemon connects to this port (and hence to the library) and sends a four byte message &quot;GUESTFS_LAUNCH_FLAG&quot;, which initiates the communication protocol (see below).</p> </dd>
</dl> <h3>COMMUNICATION PROTOCOL</h3>
<p>Don’t rely on using this protocol directly. This section documents how it currently works, but it may change at any time.</p>
<p>The protocol used to talk between the library and the daemon running inside the qemu virtual machine is a simple RPC mechanism built on top of XDR (RFC 1014, RFC 1832, RFC 4506).</p>
<p>The detailed format of structures is in <i>common/protocol/guestfs_protocol.x</i> (note: this file is automatically generated).</p>
<p>There are two broad cases, ordinary functions that don’t have any &quot;FileIn&quot; and &quot;FileOut&quot; parameters, which are handled with very simple request/reply messages. Then there are functions that have any &quot;FileIn&quot; or &quot;FileOut&quot; parameters, which use the same request and reply messages, but they may also be followed by files sent using a chunked encoding.</p>
<p><i>ORDINARY FUNCTIONS (NO FILEIN/FILEOUT PARAMS)</i></p>
<p>For ordinary functions, the request message is:</p>

<pre> total length (header + arguments,
      but not including the length word itself)
 struct guestfs_message_header (encoded as XDR)
 struct guestfs_&lt;foo&gt;_args (encoded as XDR)
</pre>
<p>The total length field allows the daemon to allocate a fixed size buffer into which it slurps the rest of the message. As a result, the total length is limited to &quot;GUESTFS_MESSAGE_MAX&quot; bytes (currently 4MB), which means the effective size of any request is limited to somewhere under this size.</p>
<p>Note also that many functions don’t take any arguments, in which case the &quot;guestfs_<i>foo</i>_args&quot; is completely omitted.</p>
<p>The header contains the procedure number (&quot;guestfs_proc&quot;) which is how the receiver knows what type of args structure to expect, or none at all.</p>
<p>For functions that take optional arguments, the optional arguments are encoded in the &quot;guestfs_<i>foo</i>_args&quot; structure in the same way as ordinary arguments. A bitmask in the header indicates which optional arguments are meaningful. The bitmask is also checked to see if it contains bits set which the daemon does not know about (eg. if more optional arguments were added in a later version of the library), and this causes the call to be rejected.</p>
<p>The reply message for ordinary functions is:</p>

<pre> total length (header + ret,
      but not including the length word itself)
 struct guestfs_message_header (encoded as XDR)
 struct guestfs_&lt;foo&gt;_ret (encoded as XDR)
</pre>
<p>As above the &quot;guestfs_<i>foo</i>_ret&quot; structure may be completely omitted for functions that return no formal return values.</p>
<p>As above the total length of the reply is limited to &quot;GUESTFS_MESSAGE_MAX&quot;.</p>
<p>In the case of an error, a flag is set in the header, and the reply message is slightly changed:</p>

<pre> total length (header + error,
      but not including the length word itself)
 struct guestfs_message_header (encoded as XDR)
 struct guestfs_message_error (encoded as XDR)
</pre>
<p>The &quot;guestfs_message_error&quot; structure contains the error message as a string.</p>
<p><i>FUNCTIONS THAT HAVE FILEIN PARAMETERS</i></p>
<p>A &quot;FileIn&quot; parameter indicates that we transfer a file <i>into</i> the guest. The normal request message is sent (see above). However this is followed by a sequence of file chunks.</p>

<pre> total length (header + arguments,
      but not including the length word itself,
      and not including the chunks)
 struct guestfs_message_header (encoded as XDR)
 struct guestfs_&lt;foo&gt;_args (encoded as XDR)
 sequence of chunks for FileIn param #0
 sequence of chunks for FileIn param #1 etc.
</pre>
<p>The &quot;sequence of chunks&quot; is:</p>

<pre> length of chunk (not including length word itself)
 struct guestfs_chunk (encoded as XDR)
 length of chunk
 struct guestfs_chunk (encoded as XDR)
   ...
 length of chunk
 struct guestfs_chunk (with data.data_len == 0)
</pre>
<p>The final chunk has the &quot;data_len&quot; field set to zero. Additionally a flag is set in the final chunk to indicate either successful completion or early cancellation.</p>
<p>At time of writing there are no functions that have more than one FileIn parameter. However this is (theoretically) supported, by sending the sequence of chunks for each FileIn parameter one after another (from left to right).</p>
<p>Both the library (sender) <i>and</i> the daemon (receiver) may cancel the transfer. The library does this by sending a chunk with a special flag set to indicate cancellation. When the daemon sees this, it cancels the whole RPC, does <i>not</i> send any reply, and goes back to reading the next request.</p>
<p>The daemon may also cancel. It does this by writing a special word &quot;GUESTFS_CANCEL_FLAG&quot; to the socket. The library listens for this during the transfer, and if it gets it, it will cancel the transfer (it sends a cancel chunk). The special word is chosen so that even if cancellation happens right at the end of the transfer (after the library has finished writing and has started listening for the reply), the &quot;spurious&quot; cancel flag will not be confused with the reply message.</p>
<p>This protocol allows the transfer of arbitrary sized files (no 32 bit limit), and also files where the size is not known in advance (eg. from pipes or sockets). However the chunks are rather small (&quot;GUESTFS_MAX_CHUNK_SIZE&quot;), so that neither the library nor the daemon need to keep much in memory.</p>
<p><i>FUNCTIONS THAT HAVE FILEOUT PARAMETERS</i></p>
<p>The protocol for FileOut parameters is exactly the same as for FileIn parameters, but with the roles of daemon and library reversed.</p>

<pre> total length (header + ret,
      but not including the length word itself,
      and not including the chunks)
 struct guestfs_message_header (encoded as XDR)
 struct guestfs_&lt;foo&gt;_ret (encoded as XDR)
 sequence of chunks for FileOut param #0
 sequence of chunks for FileOut param #1 etc.
</pre>
<p><i>INITIAL MESSAGE</i></p>
<p>When the daemon launches it sends an initial word (&quot;GUESTFS_LAUNCH_FLAG&quot;) which indicates that the guest and daemon is alive. This is what &quot;guestfs_launch&quot; in <b>guestfs</b>(3) waits for.</p>
<p><i>PROGRESS NOTIFICATION MESSAGES</i></p>
<p>The daemon may send progress notification messages at any time. These are distinguished by the normal length word being replaced by &quot;GUESTFS_PROGRESS_FLAG&quot;, followed by a fixed size progress message.</p>
<p>The library turns them into progress callbacks (see &quot;GUESTFS_EVENT_PROGRESS&quot; in <b>guestfs</b>(3)) if there is a callback registered, or discards them if not.</p>
<p>The daemon self-limits the frequency of progress messages it sends (see &quot;daemon/proto.c:notify_progress&quot;). Not all calls generate progress messages.</p> <h3>FIXED APPLIANCE</h3>
<p>When libguestfs (or libguestfs tools) are run, they search a path looking for an appliance. The path is built into libguestfs, or can be set using the &quot;LIBGUESTFS_PATH&quot; environment variable.</p>
<p>Normally a supermin appliance is located on this path (see &quot;SUPERMIN APPLIANCE&quot; in <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1)). libguestfs reconstructs this into a full appliance by running &quot;supermin --build&quot;.</p>
<p>However, a simpler &quot;fixed appliance&quot; can also be used. libguestfs detects this by looking for a directory on the path containing all the following files:</p>
<ul> <li><i>kernel</i></li> <li><i>initrd</i></li> <li><i>root</i></li> <li><i>README.fixed</i> (note that it <b>must</b> be present as well)</li>
</ul>
<p>If the fixed appliance is found, libguestfs skips supermin entirely and just runs the virtual machine (using qemu or the current backend, see &quot;BACKEND&quot; in <b>guestfs</b>(3)) with the kernel, initrd and root disk from the fixed appliance.</p>
<p>Thus the fixed appliance can be used when a platform or a Linux distribution does not support supermin. You build the fixed appliance on a platform that does support supermin using <b>libguestfs-make-fixed-appliance</b>(1), copy it over, and use that to run libguestfs.</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfs-hacking/">guestfs-hacking</a></b>(1), <b>guestfs-examples</b>(3), <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1), <b>libguestfs-make-fixed-appliance</b>(1), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
