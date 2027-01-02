---
title: "autopkgtest-virt-unshare(1)"
name: "autopkgtest-virt-unshare"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autopkgtest-virt-unshare/"
description: "autopkgtest-virt-unshare – autopkgtest using unshare user namespaces"
---

<p>autopkgtest-virt-unshare – autopkgtest using unshare user namespaces</p> <h2>SYNOPSIS</h2>
<pre><code>autopkgtest [...] -- unshare [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>autopkgtest-virt-unshare</b> provides an autopkgtest by using a rootfs tarball and the unshare command to create a chroot as a normal user. By default it searches for tarballs in <i>~/.cache/sbuild</i> to reuse the those created for <b>sbuild</b>. In case no tarball was found it tries to create on on the fly by using <b>mmdebstrap</b>.</p>
<p><b>autopkgtest-virt-unshare</b> requires the <b><a href="/docs/linux/man/1-unshare/">unshare</a></b>(1) executable from util-linux version 2.38 or later. For distribution versions where that is not available system-wide, such as Debian 11, Ubuntu 22.04 and older releases, a locally-installed copy of the <b>unshare</b> executable in a directory prepended to the <b>PATH</b> is sufficient.</p>
<p>Normally <b>autopkgtest-virt-unshare</b> will be invoked by <b>autopkgtest</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> | <b>--arch</b> <i>ARCHITECTURE</i></dt> 
<dd>Debian name of the architecture.  </dd> 
<dt><b>-b</b> | <b>--bind</b> <i>OUTSIDE</i> <i>INSIDE</i></dt> 
<dd>Bind mount a file or directory from the outside to a mountpoint inside. <i>OUTSIDE</i> needs to be an existing file or directory in the local filesystem. <i>INSIDE</i> needs to be an absolute path in the new chroot and will be created if it does not exist.  </dd> 
<dt><b>--bootstrapcmd</b> <i>CMD</i></dt> 
<dd>Set alternative chroot bootstrap command (including command line options).  </dd> 
<dt><b>-p</b> | <b>--prefix</b> <i>PREFIX</i></dt> 
<dd>Prefix for the temporary unpack directory (passed to <b>mkdtemp</b> ).  </dd> 
<dt><b>-m</b> | <b>--mirror</b> <i>MIRROR</i></dt> 
<dd>Mirror to use for bootstrap (will be appended to bootstrapcmd).  </dd> 
<dt><b>-r</b> | <b>--release</b> <i>RELEASE</i></dt> 
<dd>The distribution to use Mnemonic: the r is the first letter in &quot;release&quot;.  </dd> 
<dt><b>-t</b> | <b>--tarball</b> <i>/path/to/tarball</i></dt> 
<dd>Path to a rootfs tarball.  </dd> 
<dt><b>-u</b> | <b>--unpack-dir</b> <i>/path/for/new/rootfs</i></dt> 
<dd>Specifies a directory where the rootfs tarball should be extracted. By default <b>mkdtemp</b> is used to create a temporary directory.  </dd> 
<dt><b>-d</b> | <b>--debug</b></dt> 
<dd>Enables debugging output. Probably not hugely interesting.  </dd>
</dl> <h2>INPUT, OUTPUT AND EXIT STATUS</h2>
<p>The behaviour of <b>autopkgtest-virt-unshare</b> is as described by the AutomatedTesting virtualisation regime specification.</p>
 <h2>EXAMPLES</h2> <pre>autopkgtest hello -- unshare -r unstable
</pre>  <h2>SEE ALSO</h2>
<p><b>autopkgtest</b>(1), <b>autopkgtest-chroot</b>(1), <b>/usr/share/doc/autopkgtest/</b>.</p>
 <h2>AUTHORS AND COPYRIGHT</h2>
<p>This manpage is part of autopkgtest, a tool for testing Debian binary packages. autopkgtest is Copyright (C) 2006-2007 Canonical Ltd and others.</p>
<p>See <b>/usr/share/doc/autopkgtest/CREDITS</b> for the list of contributors and full copying conditions.</p>
