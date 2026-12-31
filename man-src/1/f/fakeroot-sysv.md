---

title: "fakeroot-sysv(1)"
name: "fakeroot-sysv"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fakeroot-sysv/"
description: "fakeroot – run a command in an environment faking root privileges for file manipulation"
---

<p>fakeroot – run a command in an environment faking root privileges for file manipulation</p> <h2>SYNOPSIS</h2>
<pre><code>fakeroot [-l|--lib library] [--faked faked-binary] [-i load-file] [-s save-file] [-u|--unknown-is-real] [-b|--fd-base] [-h|--help] [-v|--version] [--] [command]</code></pre><h2>DESCRIPTION</h2>
<p><b>fakeroot</b> runs a command in an environment wherein it appears to have root privileges for file manipulation. This is useful for allowing users to create archives (tar, ar, .deb etc.) with files in them with root permissions/ownership. Without <b>fakeroot</b> one would need to have root privileges to create the constituent files of the archives with the correct permissions and ownership, and then pack them up, or one would have to construct the archives directly, without using the archiver.</p>
<p><b>fakeroot</b> works by replacing the file manipulation library functions (<b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) etc.) by ones that simulate the effect the real library functions would have had, had the user really been root. These wrapper functions are in a shared library <b>/usr/lib/*/libfakeroot-*.so</b> or similar location on your platform. The shared object is loaded through the <b>LD_PRELOAD</b> mechanism of the dynamic loader. (See <b><a href="/docs/linux/man/8-ld-so/">ld.so</a></b>(8))</p>
<p>If you intend to build packages with <b>fakeroot</b>, please try building the fakeroot package first: the &quot;debian/rules build&quot; stage has a few tests (testing mostly for bugs in old fakeroot versions). If those tests fail (for example because you have certain libc5 programs on your system), other packages you build with fakeroot will quite likely fail too, but possibly in much more subtle ways.</p>
<p>Also, note that it's best not to do the building of the binaries themselves under fakeroot. Especially configure and friends don't like it when the system suddenly behaves differently from what they expect (or, they randomly unset some environment variables, some of which fakeroot needs).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b> <i>library</i>, <b>--lib</b> <i>library</i></dt> 
<dd>Specify an alternative wrapper library.</dd> 
<dt><b>--faked</b><i> binary</i></dt> 
<dd>Specify an alternative binary to use as faked.</dd> 
<dt><b>[--]</b><i> command</i></dt> 
<dd>Any command you want to be run as fakeroot. Use ‘--’ if in the command you have other options that may confuse fakeroot's option parsing.</dd> 
<dt><b>-s</b><i> save-file</i></dt> 
<dd>Save the fakeroot environment to save-file on exit. This file can be used to restore the environment later using -i. However, this file will leak and fakeroot will behave in odd ways unless you leave the files touched inside the fakeroot alone when outside the environment. Still, this can be useful. For example, it can be used with <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) to back up and restore whole directory trees complete with user, group and device information without needing to be root. See <i>/usr/share/doc/fakeroot/README.saving</i> for more details.</dd> 
<dt><b>-i</b><i> load-file</i></dt> 
<dd>Load a fakeroot environment previously saved using -s from load-file. Note that this does not implicitly save the file, use -s as well for that behaviour. Using the same file for both -i and -s in a single <b>fakeroot</b> invocation is safe.</dd> 
<dt><b>-u</b>, <b>--unknown-is-real</b></dt> 
<dd>Use the real ownership of files previously unknown to fakeroot instead of pretending they are owned by root:root.</dd> 
<dt><b>-b</b><i> fd</i></dt> 
<dd>Specify fd base (TCP mode only). fd is the minimum file descriptor number to use for TCP connections; this may be important to avoid conflicts with the file descriptors used by the programs being run under fakeroot.</dd> 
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
<p><b>fakeroot</b> was specifically written to enable users to create Debian GNU/Linux packages (in the <b><a href="/docs/linux/man/5-deb/">deb</a></b>(5) format) without giving them root privileges. This can be done by commands like <b>dpkg-buildpackage -rfakeroot</b> or <b>debuild -rfakeroot</b> (actually, -rfakeroot is default in debuild nowadays, so you don't need that argument).</p> <h2>SECURITY ASPECTS</h2>
<p><b>fakeroot</b> is a regular, non-setuid program. It does not enhance a user's privileges, or decrease the system's security.</p> <h2>FILES</h2>
<p><i>/usr/lib/*/libfakeroot-*.so</i> The shared library containing the wrapper functions.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>FAKEROOTKEY</dt> 
<dd>The key used to communicate with the fakeroot daemon. Any program started with the right <b>LD_PRELOAD</b> and a <b>FAKEROOTKEY</b> of a running daemon will automatically connect to that daemon, and have the same &quot;fake&quot; view of the file system's permissions/ownerships (assuming the daemon and connecting program were started by the same user).</dd> 
<dt>LD_LIBRARY_PATH</dt> 
 
<dt>LD_PRELOAD</dt> 
<dd>fakeroot is implemented by wrapping system calls. This is accomplished by setting LD_LIBRARY_PATH=/usr/lib/fakeroot and LD_PRELOAD=libfakeroot.so.0. That library is loaded before the system's C library, and so most of the library functions are intercepted by it. If you need to set either <b>LD_LIBRARY_PATH</b> or <b>LD_PRELOAD</b> from within a fakeroot environment, it should be set relative to the given paths, as in <b>LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/foo/bar/</b>  </dd>
</dl> <h2>LIMITATIONS</h2>
<dl> 
<dt>Library versions</dt> 
<dd>Every command executed within <b>fakeroot</b> needs to be linked to the same version of the C library as <b>fakeroot</b> itself.</dd> 
<dt>open()/create()</dt> 
<dd>fakeroot doesn't wrap open(), create(), etc. So, if user <b>joost</b> does either  <pre>touch foo
fakeroot
ls -al foo
    </pre> <p>or the other way around,</p>  <pre>fakeroot
touch foo
ls -al foo
    </pre> <p>fakeroot has no way of knowing that in the first case, the owner of foo really should be <b>joost</b> while the second case it should have been <b>root</b>. For the Debian packaging, defaulting to giving all &quot;unknown&quot; files uid=gid=0, is always OK. The real way around this is to wrap <b>open()</b> and <b>create()</b>, but that creates other problems, as demonstrated by the libtricks package. This package wrapped many more functions, and tried to do a lot more than <b>fakeroot .</b> It turned out that a minor upgrade of libc (from one where the <b>stat</b>() function didn't use <b>open</b>() to one with a <b>stat</b>() function that did (in some cases) use <b>open</b>() ), would cause unexplainable segfaults (that is, the libc6 <b>stat</b>() called the wrapped <b>open</b>() , which would then call the libc6 <b>stat</b>() , etc). Fixing them wasn't all that easy, but once fixed, it was just a matter of time before another function started to use open(), never mind trying to port it to a different operating system. Thus I decided to keep the number of functions wrapped by fakeroot as small as possible, to limit the likelihood of ‘collisions’.</p> </dd> 
<dt>GNU configure (and other such programs)</dt> 
<dd>fakeroot, in effect, is changing the way the system behaves. Programs that probe the system like GNU configure may get confused by this (or if they don't, they may stress fakeroot so much that fakeroot itself becomes confused). So, it's advisable not to run &quot;configure&quot; from within fakeroot. As configure should be called in the &quot;debian/rules build&quot; target, running &quot;dpkg-buildpackage -rfakeroot&quot; correctly takes care of this.</dd>
</dl> <h2>BUGS</h2>
<p>It doesn't wrap open(). This isn't bad by itself, but if a program does open(&quot;file&quot;, O_WRONLY, 000), writes to file &quot;file&quot;, closes it, and then again tries to open to read the file, then that open fails, as the mode of the file will be 000. The bug is that if root does the same, open() will succeed, as the file permissions aren't checked at all for root. I choose not to wrap open(), as open() is used by many other functions in libc (also those that are already wrapped), thus creating loops (or possible future loops, when the implementation of various libc functions slightly change).</p> <h2>COPYING</h2>
<p><b>fakeroot</b> is distributed under the GNU General Public License. (GPL 2.0 or greater).</p> <h2>AUTHORS</h2>
<dl> 
<dt>joost witteveen</dt> 
<dd>&lt;<i>joostje@debian.org</i>&gt;</dd> 
<dt>Clint Adams</dt> 
<dd>&lt;<i>clint@debian.org</i>&gt;</dd> 
<dt>Timo Savola</dt> 

</dl> <h2>MANUAL PAGE</h2>
<p>mostly by J.H.M. Dassen <b>&lt;</b><i>jdassen@debian.org</i><b>&gt;</b> with rather a lot of modsifications and additions by joost and Clint.</p> <h2>SEE ALSO</h2>
<p><b>debuild</b>(1), <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1), <b><a href="/docs/linux/man/1-faked/">faked</a></b>(1), <b>/usr/share/doc/fakeroot/DEBUG</b></p>
