---

title: "guestunmount(1)"
name: "guestunmount"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guestunmount/"
description: "guestunmount – Unmount a guestmounted filesystem"
---

<p>guestunmount – Unmount a guestmounted filesystem</p> <h2>SYNOPSIS</h2>
<pre><code> guestunmount mountpoint
 guestunmount --fd=&lt;FD&gt; mountpoint</code></pre><h2>DESCRIPTION</h2>
<p>guestunmount is a utility to clean up mounted filesystems automatically. <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) mounts filesystems using libguestfs. This program unmounts the filesystem when a program or script has finished with it.</p>
<p>guestunmount is a wrapper around the FUSE <b><a href="/docs/linux/man/1-fusermount/">fusermount</a></b>(1) program, which must exist on the current &quot;PATH&quot;.</p>
<p>There are two ways to use guestunmount. When called as:</p>

<pre> guestunmount mountpoint
</pre>
<p>it unmounts &quot;mountpoint&quot; immediately.</p>
<p>When called as:</p>

<pre> guestunmount --fd=FD mountpoint
</pre>
<p>it waits until the pipe &quot;FD&quot; is closed. This can be used to monitor another process and clean up its mountpoint when that process exits, as described below.</p> <h3>FROM PROGRAMS</h3>
<p>You can just call &quot;guestunmount mountpoint&quot; from the program, but a more sophisticated way to use guestunmount is to have it monitor your program so it can clean up the mount point if your program exits unexpectedly.</p>
<p>In the program, create a pipe (eg. by calling <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2)). Let &quot;FD&quot; be the file descriptor number of the read side of the pipe (ie. &quot;pipefd[0]&quot;).</p>
<p>After mounting the filesystem with <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) (on &quot;mountpoint&quot;), fork and run guestunmount like this:</p>

<pre> guestunmount --fd=FD mountpoint
</pre>
<p>Close the read side of the pipe in the parent process.</p>
<p>Now, when the write side of the pipe (ie. &quot;pipefd[1]&quot;) is closed for any reason, either explicitly or because the parent process exits, guestunmount notices and unmounts the mountpoint.</p>
<p>If your operating system supports it, you should set the &quot;FD_CLOEXEC&quot; flag on the write side of the pipe. This is so that other child processes don't inherit the file descriptor and keep it open.</p>
<p>Guestunmount never daemonizes itself.</p> <h3>FROM SHELL SCRIPTS</h3>
<p>Since bash doesn't provide a way to create an unnamed pipe, use a trap to call guestunmount on exit like this:</p>

<pre> trap &quot;guestunmount mountpoint&quot; EXIT INT QUIT TERM
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--fd=FD</b></dt> 
<dd>Specify the pipe file descriptor to monitor, and delay cleanup until that pipe is closed.</dd> 
<dt><b>--help</b></dt> 
<dd>Display brief help and exit.</dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Don’t display error messages from fusermount. The return status is still set (see &quot;EXIT STATUS&quot; below).</dd> 
<dt><b>--no-retry</b></dt> 
 
<dt><b>--retry=N</b></dt> 
<dd>By default, guestunmount will retry the fusermount operation up to 5 times (that is, it will run it up to 6 times = 1 try + 5 retries). <p>Use <i>--no-retry</i> to make guestunmount run fusermount only once.</p> <p>Use <i>--retry=N</i> to make guestunmount retry &quot;N&quot; times instead of 5.</p> <p>guestunmount performs an exponential back-off between retries, waiting 1 second, 2 seconds, 4 seconds, etc before each retry.</p> </dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the program version and exit.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;PATH&quot;</dt> 
<dd>The <b><a href="/docs/linux/man/1-fusermount/">fusermount</a></b>(1) program (supplied by FUSE) must be available on the current &quot;PATH&quot;.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>This program returns 0 if successful, or one of the following error codes:</p>
<dl> 
<dt>1</dt> 
<dd>Program error, eg. could not allocate memory, could not run fusermount. See the error message printed for more information.</dd> 
<dt>2</dt> 
<dd>The mount point could not be unmounted even after retrying. See the error message printed for the underlying fusermount error.</dd> 
<dt>3</dt> 
<dd>The mount point is not mounted.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1), <b><a href="/docs/linux/man/1-fusermount/">fusermount</a></b>(1), <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2), &quot;MOUNT LOCAL&quot; in <b>guestfs</b>(3), http://libguestfs.org/, http://fuse.sf.net/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
