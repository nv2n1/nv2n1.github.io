---

title: "virt-tar-out(1)"
name: "virt-tar-out"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-tar-out/"
description: "virt-tar-out – Pack a virtual machine disk image directory into a tarball."
---

<p>virt-tar-out – Pack a virtual machine disk image directory into a tarball.</p> <h2>SYNOPSIS</h2>
<pre><code> virt-tar-out -a disk.img /dir files.tar
 virt-tar-out -d domain /dir files.tar
 virt-tar-out -d domain /dir - | gzip --best &gt; files.tar.gz</code></pre><h2>DESCRIPTION</h2>
<p>&quot;virt-tar-out&quot; packs a virtual machine disk image directory into a tarball.</p>
<p>The first parameter is the absolute path of the virtual machine directory. The second parameter is the tar file to write. Use &quot;-&quot; to write to standard output.</p> <h2>EXAMPLES</h2>
<p>Download the home directories from a guest:</p>

<pre> virt-tar-out -d MyGuest /home - | gzip --best &gt; homes.tar.gz
</pre> <h2>JUST A SHELL SCRIPT WRAPPER AROUND GUESTFISH</h2>
<p>This command is just a simple shell script wrapper around the <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) &quot;tar-out&quot; command. For anything more complex than a trivial copy, you are probably better off using guestfish directly.</p> <h2>OPTIONS</h2>
<p>Since the shell script just passes options straight to guestfish, read <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) to see the full list of options.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-in/">virt-copy-in</a></b>(1), <b><a href="/docs/linux/man/1-virt-copy-out/">virt-copy-out</a></b>(1), <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1), <b><a href="/docs/linux/man/1-virt-tar-in/">virt-tar-in</a></b>(1), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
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
