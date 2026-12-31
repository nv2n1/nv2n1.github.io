---

title: "virt-copy-in(1)"
name: "virt-copy-in"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-copy-in/"
description: "virt-copy-in – Copy files and directories into a virtual machine disk image."
---

<p>virt-copy-in – Copy files and directories into a virtual machine disk image.</p> <h2>SYNOPSIS</h2>
<pre><code> virt-copy-in -a disk.img file|dir [file|dir ...] /destination
 virt-copy-in -d domain file|dir [file|dir ...] /destination</code></pre><h2>WARNING</h2>
<p>Using &quot;virt-copy-in&quot; on live virtual machines, or concurrently with other disk editing tools, can be dangerous, potentially causing disk corruption. The virtual machine must be shut down before you use this command, and disk images must not be edited concurrently.</p> <h2>DESCRIPTION</h2>
<p>&quot;virt-copy-in&quot; copies files and directories from the local disk into a virtual machine disk image or named libvirt domain.</p>
<p>You can give one or more filenames and directories on the command line. Directories are copied in recursively. The final parameter must be the destination directory in the disk image which must be an absolute path starting with a <i>/</i> character.</p> <h2>EXAMPLES</h2>
<p>Update <i>/etc/resolv.conf</i> in a guest:</p>

<pre> virt-copy-in -d MyGuest resolv.conf /etc
</pre>
<p>Upload a home directory to a guest:</p>

<pre> virt-copy-in -d MyGuest skel /home
</pre> <h2>JUST A SHELL SCRIPT WRAPPER AROUND GUESTFISH</h2>
<p>This command is just a simple shell script wrapper around the <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) &quot;copy-in&quot; command. For anything more complex than a trivial copy, you are probably better off using guestfish directly.</p> <h2>OPTIONS</h2>
<p>Since the shell script just passes options straight to guestfish, read <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) to see the full list of options.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-out/">virt-copy-out</a></b>(1), <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar-in/">virt-tar-in</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar-out/">virt-tar-out</a></b>(1), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
