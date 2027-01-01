---
title: "p2v-building(1)"
name: "p2v-building"
section: "1"
letter: "p"
url: "/docs/linux/man/1-p2v-building/"
description: "p2v-building – How to build virt-p2v from source"
---

<p>p2v-building – How to build virt-p2v from source</p> <h2>DESCRIPTION</h2>
<p>This manual page describes how to build virt-p2v from source.</p>
<p>The main steps are:</p>
<ul> <li>Install the requirements.</li> <li>Build, either from the git repository or from a tarball.</li> <li>Run the tests.</li> <li>Run the tools from the source directory, or install.</li>
</ul> <h2>REQUIREMENTS</h2> <h3>Full list of requirements</h3>
<dl> 
<dt>qemu-img ≥ 2.2.0</dt> 
<dd><i>Required</i>.</dd> 
<dt>Gcc or Clang</dt> 
<dd><i>Required</i>. We use &quot;__attribute__((cleanup))&quot; which is a GCC extension also supported by Clang.</dd> 
<dt>Perl</dt> 
<dd><i>Required</i>. Various build steps and tests are written in Perl. Perl is not needed at runtime.</dd> 
<dt>Perl &quot;Pod::Man&quot;</dt> 
 
<dt>Perl &quot;Pod::Simple&quot;</dt> 
<dd><i>Required</i>. Part of Perl core.</dd> 
<dt>autoconf</dt> 
 
<dt>automake</dt> 
<dd><i>Required</i> if compiling from git. Optional if compiling from tarball.</dd> 
<dt>Perl-compatible Regular Expressions (PCRE2) library</dt> 
<dd><i>Required</i>.</dd> 
<dt>libxml2</dt> 
<dd><i>Required</i>.</dd> 
<dt>xz</dt> 
<dd><i>Required</i>.</dd> 
<dt>nbdkit</dt> 
<dd>Optional. <p><b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1) requires nbdkit, but it only needs to be present on the virt-p2v ISO, it does not need to be installed at compile time.</p> </dd> 
<dt>Glib ≥ 2.56</dt> 
<dd><i>Required</i>.</dd> 
<dt>Gtk ≥ 3.22</dt> 
<dd><i>Required</i>.</dd> 
<dt>D-Bus</dt> 
<dd>Optional. <p>If the D-Bus low level C API is available, virt-p2v can send a D-Bus message to logind to inhibit power saving (sleep, suspend, etc) during P2V conversions.</p> <p>If this API is not available at build time, then very long conversions might be interrupted if the physical machine goes to sleep.</p> </dd> 
<dt>valgrind</dt> 
<dd>Optional. For testing memory problems.</dd> 
<dt>bash-completion</dt> 
<dd>Optional. For tab-completion of commands in bash.</dd>
</dl> <h2>BUILDING FROM GIT</h2>
<p>You will need to install additional dependencies &quot;autoconf&quot;, and &quot;automake&quot; when building from git.</p>

<pre> git clone https://github.com/libguestfs/virt-p2v
 cd virt-p2v
 autoreconf -i
 ./configure
 make
</pre> <h2>BUILDING FROM TARBALLS</h2>
<p>Tarballs are downloaded from http://download.libguestfs.org/. Stable tarballs are signed with the GnuPG key for &quot;rich@annexia.org&quot;, see https://pgp.mit.edu/pks/lookup?op=vindex&amp;search=0x91738F73E1B768A0. The fingerprint is &quot;F777 4FB1 AD07 4A7E 8C87 67EA 9173 8F73 E1B7 68A0&quot;.</p>
<p>Download and unpack the tarball.</p>

<pre> cd virt-p2v-1.xx.yy
 ./configure
 make
</pre> <h2>RUNNING THE TESTS</h2>
<p><b>DO NOT run the tests as root!</b> Virt-p2v can be built and tested as non-root. Running the tests as root could even be dangerous, don't do it.</p>
<p>To run the tests, do:</p>

<pre> make check
</pre>
<p>There are many more tests you can run. See <b>p2v-hacking</b>(1) for details.</p> <h2>INSTALLING</h2>
<p><b>DO NOT use </b><b>&quot;make install&quot;</b><b>!</b> You'll end up with conflicting versions of virt-p2v installed, and this causes constant headaches for users. See the next section for how to use the <i>./run</i> script instead.</p>
<p>Distro packagers can use:</p>

<pre> make DESTDIR=[temp-build-dir] install
</pre> <h2>THE ./run SCRIPT</h2>
<p>You can test <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1) and the other tools without needing to install them by using the <i>./run</i> script in the top directory. This script works by setting several environment variables.</p>
<p>For example:</p>

<pre> ./run virt-p2v-make-disk [usual virt-p2v-make-disk args ...]
</pre>
<p>The <i>./run</i> script adds every virt-p2v binary to the $PATH, so the above example run virt-p2v-make-disk from the build directory (not the globally installed virt-p2v-make-disk if there is one).</p> <h2>SELECTED ./configure SETTINGS</h2>
<p>There are many &quot;./configure&quot; options. Use:</p>

<pre> ./configure --help
</pre>
<p>to list them all. This section covers some of the more important ones.</p>
<dl> 
<dt><b>--enable-werror</b></dt> 
<dd>This turns compiler warnings into errors (ie. &quot;-Werror&quot;). Use this for development, especially when submitting patches. It should generally <i>not</i> be used for production or distro builds.</dd> 
<dt><b>--with-extra=&quot;</b><i>distroname</i>=<i>version</i>,...<b>&quot;</b></dt> 
 
<dt><b>--with-extra=&quot;local&quot;</b></dt> 
<dd>This option appends a text to the version of the virt-p2v tools. It is a free text field, but a good idea is to encode a comma-separated list of facts such as the distro name and version, and anything else that may help with debugging problems raised by users. <p>For custom and/or local builds, this can be set to &quot;local&quot; to indicate this is <i>not</i> a distro build.</p> </dd>
</dl> <h2>USING CLANG (LLVM) INSTEAD OF GCC</h2>
<pre> export CC=clang
 ./configure
 make
</pre> <h2>BUILDING i686 32 BIT VIRT-P2V</h2>
<p><i>(This section only applies on the x86-64 architecture.)</i></p>
<p>Building a 32 bit virt-p2v (i686) binary improves compatibility with older hardware. See <b><a href="/docs/linux/man/1-virt-p2v-make-disk/">virt-p2v-make-disk</a></b>(1) for details. Although virt-p2v is a simple Gtk application, it is not especially easy to build just virt-p2v as a 32 bit application on a 64 bit host. Usually the simplest way is to use a 32 bit chroot or even a 32 bit virtual machine to build virt-p2v.</p>
<p>On Fedora you can use the <b><a href="/docs/linux/man/1-mock/">mock</a></b>(1) tool. For example:</p>

<pre> fedpkg mockbuild --root fedora-23-i386
</pre>
<p>This will result in a <i>virt-v2v-*.i686.rpm</i> file which can be unpacked to extract the 32 bit virt-p2v binary.</p>
<p>The binary may be compressed to either <i>virt-p2v.i686.xz</i>, or <i>$libdir</i><i>/virt-p2v/virt-p2v.i686.xz</i> or <i></i><i>$VIRT_P2V_DATA_DIR</i><i>/virt-p2v.i686.xz</i> as appropriate. This enables the <b><a href="/docs/linux/man/1-virt-p2v-make-disk/">virt-p2v-make-disk</a></b>(1) <i>--arch</i> option.</p> <h2>SEE ALSO</h2>
<p><b>p2v-hacking</b>(1), <b>p2v-release-notes</b>(1), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2019 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this program. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs (which include virt-p2v), use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of virt-p2v.</li> <li>Where you got virt-p2v (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li>
</ul>
