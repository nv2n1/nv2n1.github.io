---
title: "libguestfs-make-fixed-appliance(1)"
name: "libguestfs-make-fixed-appliance"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libguestfs-make-fixed-appliance/"
description: "libguestfs-make-fixed-appliance – Make a \"fixed appliance\" for libguestfs"
---

<p>libguestfs-make-fixed-appliance – Make a &quot;fixed appliance&quot; for libguestfs</p> <h2>SYNOPSIS</h2>
<pre><code> libguestfs-make-fixed-appliance [--options] OUTPUTDIR
 libguestfs-make-fixed-appliance [--options] --xz</code></pre><h2>DESCRIPTION</h2>
<p>libguestfs-make-fixed-appliance lets you make a pre-built binary appliance for libguestfs.</p>
<p><b>Note that ordinary users should not need to run this tool</b>.</p>
<p>Some reasons why you <i>might</i> want to use this include:</p>
<ul> <li>You want to make a self-contained libguestfs appliance that can be copied to another machine or platform that doesn't support <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1).</li> <li>You have multiple users on the same machine and want to avoid the storage duplication and start-up overhead of having multiple cached copies of the appliance.</li> <li>You want to have very predictable performance from libguestfs (see <b><a href="/docs/linux/man/1-guestfs-performance/">guestfs-performance</a></b>(1)).</li>
</ul>
<p>For deeper understanding of why you might need this tool, read &quot;FIXED APPLIANCE&quot; in <b><a href="/docs/linux/man/1-guestfs-internals/">guestfs-internals</a></b>(1).</p>
<p>Instead of running this tool, you can download fixed appliances from http://libguestfs.org/download/binaries/appliance/. These appliances were made using this tool.</p>
<p>There are two ways to use this tool.</p>
<ul> <li>Specify an output directory, for example:  <pre> libguestfs-make-fixed-appliance /usr/local/lib/guestfs/appliance
    </pre> <p>The output directory is created if it does not exist. Four files are created in this directory:</p>  <pre> &lt;OUTPUTDIR&gt;/kernel
 &lt;OUTPUTDIR&gt;/initrd
 &lt;OUTPUTDIR&gt;/root
 &lt;OUTPUTDIR&gt;/README.fixed
    </pre> <p>Note that &quot;<i>OUTPUTDIR</i>/root&quot; is a sparse file, so take care when copying it.</p> <p>You can then run libguestfs (possibly after copying this directory to another machine) by setting the environment variable LIBGUESTFS_PATH to &quot;OUTPUTDIR&quot;.</p> </li> <li>The alternative method is to use the <i>--xz</i> option to create a compressed tarball:  <pre> libguestfs-make-fixed-appliance --xz
    </pre> <p>This creates a tarball in the <i>current</i> directory called:</p>  <pre> appliance-&lt;VERSION&gt;.tar.xz
    </pre> <p>(where &quot;VERSION&quot; is the version of libguestfs). The tarball contains the four files:</p>  <pre> appliance/kernel
 appliance/initrd
 appliance/root
 appliance/README.fixed
    </pre> <p>Note that &quot;appliance/root&quot; is a sparse file, so take care when copying it.</p> </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display short usage information and exit.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the version number and exit.</dd> 
<dt><b>--xz</b></dt> 
<dd>Instead of creating the appliance in an output directory, create a compressed tarball of the appliance in the current directory called <i>appliance-VERSION.tar.xz</i> where &quot;VERSION&quot; is the version of libguestfs. <p>Using <i>--xz</i> can take some time. If working normally, the tool is completely silent when it is running.</p> </dd>
</dl> <h2>LICENSING</h2>
<p>The fixed appliance is a complete Linux binary distro. If you distribute it, you may need to distribute corresponding source files to remain in legal compliance with the licenses of the software in the appliance (such as the GNU General Public License).</p> <h2>EXIT STATUS</h2>
<p>libguestfs-make-fixed-appliance returns <i>0</i> if the appliance was built without errors.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>For the full list of environment variables which may affect libguestfs, please see the <b>guestfs</b>(3) manual page.</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1), <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), http://libguestfs.org/, http://qemu.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
