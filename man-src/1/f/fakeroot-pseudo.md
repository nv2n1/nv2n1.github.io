---
title: "fakeroot-pseudo(1)"
name: "fakeroot-pseudo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fakeroot-pseudo/"
description: "fakeroot – run a command in an environment faking root privileges for file manipulation"
---

<p>fakeroot – run a command in an environment faking root privileges for file manipulation</p> <h2>SYNOPSIS</h2>
<pre><code>fakeroot [-i|-s local-state-dir] [-h|--help ] [-v|--version ] [--] [command]</code></pre><h2>DESCRIPTION</h2>
<p><b>fakeroot</b> runs a command in an environment wherein it appears to have root privileges for file manipulation. This is useful for allowing users to create file system images, archives and packages (tar, ar, .deb etc.) with files in them with root permissions/ownership. Without <b>fakeroot</b> one would need to have root privileges to create the constituent files of the archives with the correct permissions and ownership, and then pack them up, or one would have to construct the archives directly, without using the archiver. This version of <b>fakeroot</b> uses pseudo(1) to replace the file manipulation library functions (<a href="/docs/linux/man/2-chmod/">chmod</a>(2), <a href="/docs/linux/man/2-stat/">stat</a>(2) etc.) by ones that simulate the effect the real library functions would have had, had the user really been root.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b><i> arg, <b>--lib </b><i>arg</i></i></dt> 
<dd>Does nothing, accepted for compatibility only.</dd> 
<dt><b>--faked</b><i> arg</i></dt> 
<dd>Does nothing, accepted for compatibility only.</dd> 
<dt><b>[--]</b><i> command</i></dt> 
<dd>Any command you want to be ran as fakeroot. Use ‘--’ if in the command you have other options that may confuse fakeroot's option parsing.</dd> 
<dt><b>-s</b><i> local-state-dir</i></dt> 
<dd>Keep the <i>pseudo</i> state directory on exit. This directory holds the <i>pseudo</i> database files and log files. See the <i>pseudo</i> documentation on the details on how this directory can be reused.</dd> 
<dt><b>-i</b><i> local-state-dir</i></dt> 
<dd>Load a <i>pseudo</i> environment previously saved using -s from the specified directory. Note that this does not implicitly save the direcotry, use -s instead for that behaviour. Using the same file for both -i and -s in a single <b>fakeroot</b> invocation is safe.</dd> 
<dt><b>-u</b>,</dt> 
<dd><b>--unknown-is-real</b> Does nothing, accepted for compatibility only.</dd> 
<dt><b>-b</b><i> fd</i></dt> 
<dd>Does nothing, accepted for compatibility only.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help.</dd> 
<dt><b>-v</b></dt> 
<dd>Display version.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Here is an example session with <b>fakeroot</b>. Notice that inside the fake root environment file manipulation that requires root privileges succeeds, but is not really happening.</p>

<pre>$  whoami
joost
$ fakeroot /bin/bash
#  whoami
root
# mknod hda3 b 3 1
# ls -ld hda3
brw-r--r--   1 root     root       3,   1 Jul  2 22:58 hda3
# chown joost:root hda3
# ls -ld hda3
brw-r--r--   1 joost    root       3,   1 Jul  2 22:58 hda3
# ls -ld /
drwxr-xr-x  20 root     root         1024 Jun 17 21:50 /
# chown joost:users /
# chmod a+w /
# ls -ld /
drwxrwxrwx  20 joost    users        1024 Jun 17 21:50 /
# exit
$ ls -ld /
drwxr-xr-x  20 root     root         1024 Jun 17 21:50 //
$ ls -ld hda3
-rw-r--r--   1 joost    users           0 Jul  2 22:58 hda3
</pre>
<p>Only the effects that user <b>joost</b> could do anyway happen for real.</p>
<p><b>fakeroot</b> was specifically written to enable users to create Debian GNU/Linux packages (in the <b><a href="/docs/linux/man/5-deb/">deb</a>(5)</b> format) without giving them root privileges. This can be done by commands like <b>dpkg-buildpackage -rfakeroot</b> or <b>debuild -rfakeroot</b> (actually, -rfakeroot is default in debuild nowadays, so you don't need that argument).</p> <h2>SECURITY ASPECTS</h2>
<p><b>fakeroot</b> is a regular, non-setuid program. It does not enhance a user's privileges, or decrease the system's security.</p> <h2>BUGS</h2>
<p>See <b>pseudo(1)</b> for the details on the bugs of the underlying fakeroot implementation.</p> <h2>COPYING</h2>
<p><b>fakeroot</b> wrapper for <b>pseudo</b> is distributed under the GNU General Public License version 3.0 or later. <b>pseudo</b> itself is distributed under the GNU Lesser General Public License version 2.1 or later.</p> <h2>AUTHORS</h2>
<p>The original <b>fakeroot</b> manual page has mostly been written by J.H.M. Dassen &lt;jdassen@debian.org&gt; with rather a lot modifications and additions by joost and Clint. It was later modified by Andrew Shadura for this fakeroot wrapper for <b>pseudo</b>.</p> <h2>SEE ALSO</h2>
<p><b>pseudo</b>(1), <b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1)</p>
