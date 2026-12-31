---

title: "faked-sysv(1)"
name: "faked-sysv"
section: "1"
letter: "f"
url: "/docs/linux/man/1-faked-sysv/"
description: "faked – daemon that remembers fake ownership/permissions of files manipulated by fakeroot processes."
---

<p>faked – daemon that remembers fake ownership/permissions of files manipulated by fakeroot processes.</p> <h2>SYNOPSIS</h2>
<pre><code>faked [--debug] [--foreground] [--cleanup] [--key msg-key] [--load] [--save-file save-file] [--port TCP-port]</code></pre><h2>DESCRIPTION</h2>
<p>If a fakeroot process wants to change the ownership of a file, then <b>faked</b> is the process that remembers that new owner. If later the same fakeroot process does a stat() for that filename, then the libfakeroot wrapped stat() call will first ask faked for the fake ownership etc. of that file, and then report it.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Print debugging information on stderr.</dd> 
<dt><b>--foreground</b></dt> 
<dd>Don't fork into the background.</dd> 
<dt><b>--cleanup</b><i> number</i></dt> 
<dd>Cleanup the semaphores.</dd> 
<dt><b>--key</b><i> key-number</i></dt> 
<dd>Don't allocate a new communication channel, but use channel specified by key. (If the specified channel doesn't exist, it's created).</dd> 
<dt><b>--save-file</b><i> save-file</i></dt> 
<dd>Save the environment to save-file on exit.</dd> 
<dt><b>--load</b></dt> 
<dd>Load a previously saved environment from the standard input.</dd> 
<dt><b>--unknown-is-real</b></dt> 
<dd>Use real ownership of previously-unknown files instead of setting them to root:root.</dd> 
<dt><b>--port</b><i> tcp-port</i></dt> 
<dd>Use TCP port tcp-port.  </dd>
</dl> <h2>BUGS</h2>
<p>None so far. Be warned, though: although I've written quite a few much larger (and smaller) programs, I've never written anything that was as tiny as <b>fakeroot</b>, had as many bugs as <b>fakeroot</b>, and still was as usable as, say, <b>fakeroot</b> version 0.0_3, the first version that could be used to build itself.</p> <h2>COPYING</h2>
<p><b>fakeroot</b> is distributed under the GNU General Public License. (GPL 2.0 or greater).</p> <h2>AUTHORS</h2>
<dl> 
<dt>joost witteveen</dt> 
<dd>&lt;<i>joostje@debian.org</i>&gt;</dd> 
<dt>Clint Adams</dt> 
<dd>&lt;<i>clint@debian.org</i>&gt;</dd> 
<dt>Timo Savola</dt> 

</dl> <h2>MANUAL PAGE</h2>
<p>mostly by J.H.M. Dassen &lt;<i>jdassen@debian.org</i>&gt; mods/additions by joost and Clint.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fakeroot/">fakeroot</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1), <b>debuild</b>(1), <b>/usr/share/doc/fakeroot/DEBUG</b></p>
