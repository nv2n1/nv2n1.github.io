---

title: "guestfs-building(1)"
name: "guestfs-building"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guestfs-building/"
description: "guestfs-building – How to build libguestfs from source"
---

<p>guestfs-building – How to build libguestfs from source</p> <h2>DESCRIPTION</h2>
<p>This manual page describes how to build libguestfs from source.</p>
<p>The main steps are:</p>
<ul> <li>Install the requirements.</li> <li>Build, either from the git repository or from a tarball.</li> <li>Run the tests.</li> <li>Run the tools from the source directory, or install.</li>
</ul> <h2>REQUIREMENTS</h2> <h3>Short cut for Fedora or Red Hat Enterprise Linux (RHEL) users</h3>
<p>On Fedora, use <b><a href="/docs/linux/man/8-dnf/">dnf</a></b>(8) to install all the requirements:</p>

<pre> dnf builddep libguestfs
 dnf install autoconf automake libtool gettext-devel
</pre>
<p>On systems still using <b><a href="/docs/linux/man/8-yum/">yum</a></b>(8), do:</p>

<pre> yum-builddep libguestfs
 yum install autoconf automake libtool gettext-devel
</pre> <h3>Short cut for Debian or Ubuntu users</h3>
<p>Use APT to install all the requirements:</p>

<pre> apt-get build-dep libguestfs
 apt-get install autoconf automake libtool-bin gettext
</pre>
<p>If that command doesn't work, take a look at the Debian source package http://packages.debian.org/source/libguestfs, at the list of &quot;build-depends&quot; and &quot;build-depends-indep&quot;, and install everything listed there.</p> <h3>Full list of requirements</h3>
<dl> 
<dt><i>appliance/packagelist.in</i></dt> 
<dd>Install as many package names found in this file as possible. (It is not strictly required to install all of them). <p><i>Note</i>: If you build libguestfs followed by installing appliance packages, the build will not pick them up automatically, even if you do &quot;make clean&quot;. You have to do this command to clean the old supermin appliance and force a new one to be prepared:</p>  <pre> make -C appliance clean-supermin-appliance
    </pre> </dd> 
<dt>qemu ≥ 7.2.0</dt> 
<dd><i>Required</i>.</dd> 
<dt>qemu-img ≥ 7.2.0</dt> 
<dd><i>Required</i>.</dd> 
<dt>kernel ≥ 2.6.34</dt> 
<dd><i>Required</i>. The following features must be enabled: &quot;virtio-pci&quot;, &quot;virtio-serial&quot;, &quot;virtio-block&quot;, &quot;virtio-net&quot;.</dd> 
<dt>supermin ≥ 5.1.18</dt> 
<dd><i>Required</i>. For alternatives, see &quot;USING A PREBUILT BINARY APPLIANCE&quot; below.</dd> 
<dt>XDR (tirpc, glibc or other)</dt> 
<dd><i>Required</i>. We use the XDR implementation from &quot;&lt;rpc/xdr.h&gt;&quot;, which may come from glibc, tirpc or another library. <p>The &quot;rpcgen&quot; tool is optional, except if you want to compile from git and/or patch libguestfs with new APIs.</p> </dd> 
<dt>Gcc or Clang</dt> 
<dd><i>Required</i>. We use &quot;__attribute__((cleanup))&quot; which is a GCC extension also supported by Clang.</dd> 
<dt>Perl</dt> 
<dd><i>Required</i>. Various build steps and tests are written in Perl. Perl is not needed at runtime except if you need to run a small number of virt tools which are still written in Perl.</dd> 
<dt>Perl &quot;Pod::Man&quot;</dt> 
 
<dt>Perl &quot;Pod::Simple&quot;</dt> 
<dd><i>Required</i>. Part of Perl core.</dd> 
<dt>OCaml ≥ 4.08</dt> 
 
<dt>OCaml findlib</dt> 
<dd><i>Required</i>.</dd> 
<dt>autoconf</dt> 
 
<dt>automake</dt> 
 
<dt>gettext</dt> 
<dd><i>Required</i> if compiling from git. Optional if compiling from tarball.</dd> 
<dt>cpio</dt> 
<dd><i>Required</i>.</dd> 
<dt>gperf</dt> 
<dd><i>Required</i>.</dd> 
<dt>realpath</dt> 
<dd><i>Required</i>.</dd> 
<dt>Perl-compatible Regular Expressions (PCRE2) library</dt> 
<dd><i>Required</i>.</dd> 
<dt>xorriso, genisoimage or mkisofs</dt> 
<dd>One of these is <i>Required</i>.</dd> 
<dt>libxml2</dt> 
<dd><i>Required</i>.</dd> 
<dt>ncurses</dt> 
<dd><i>Required</i>.</dd> 
<dt>augeas ≥ 1.2.0</dt> 
<dd><i>Required</i>.</dd> 
<dt>ocaml-augeas</dt> 
<dd><i>Required</i>. These are the OCaml bindings for Augeas, found at: http://people.redhat.com/~rjones/augeas/</dd> 
<dt>xz</dt> 
<dd><i>Required</i>.</dd> 
<dt>zstd</dt> 
<dd><i>Required</i>.</dd> 
<dt>json-c ≥ 0.14</dt> 
<dd><i>Required</i>.</dd> 
<dt>po4a</dt> 
<dd><i>Required</i> if compiling from git. Optional if compiling from tarball.</dd> 
<dt>hivex ≥ 1.2.7</dt> 
 
<dt>ocaml-hivex</dt> 
<dd><i>Required</i>. ocaml-hivex is the OCaml binding for hivex, which is required when building the daemon.</dd> 
<dt>libvirt ≥ 11.10.0</dt> 
<dd>Optional. Always use the latest possible version of libvirt.</dd> 
<dt>xmllint</dt> 
<dd>Optional. Used only for tests.</dd> 
<dt>libconfig</dt> 
<dd>Optional. Used to parse libguestfs’s own config files, eg. <i>/etc/libguestfs-tools.conf</i>.</dd> 
<dt>libselinux</dt> 
<dd>Optional. Used by the libvirt backend to securely confine the appliance (sVirt).</dd> 
<dt>readline</dt> 
<dd>Optional. For nicer command line editing in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd> 
<dt>acl</dt> 
<dd>Optional. Library and programs for handling POSIX ACLs.</dd> 
<dt>libcap</dt> 
<dd>Optional. Library and programs for handling Linux capabilities.</dd> 
<dt>libldm</dt> 
<dd>Optional. Library and <b><a href="/docs/linux/man/1-ldmtool/">ldmtool</a></b>(1) for handling Windows Dynamic Disks.</dd> 
<dt>sd-journal</dt> 
<dd>Optional. Library for accessing systemd journals.</dd> 
<dt>gdisk</dt> 
<dd>Optional. GPT disk support.</dd> 
<dt>netpbm</dt> 
<dd>Optional. Render icons from guests.</dd> 
<dt>icoutils</dt> 
<dd>Optional. Render icons from Windows guests.</dd> 
<dt>librpm</dt> 
<dd>Optional. To parse the list of applications from RPM-based guests.</dd> 
<dt>Perl &quot;Expect&quot;</dt> 
<dd>Optional. Perl module used to test <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1).</dd> 
<dt>FUSE</dt> 
<dd>Optional. <b><a href="/docs/linux/man/1-fusermount/">fusermount</a></b>(1), libfuse and kernel module are all needed if you want <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) and/or mount-local support.</dd> 
<dt>static glibc</dt> 
<dd>Optional. Used only for testing.</dd> 
<dt>qemu-nbd</dt> 
<dd>Optional. qemu-nbd is used for testing.</dd> 
<dt>Perl &quot;Module::Build&quot; ≥ 0.19</dt> 
 
<dt>Perl &quot;Test::More&quot;</dt> 
<dd>Optional. Used to build and test the Perl bindings.</dd> 
<dt>Python ≥ 3.6</dt> 
<dd>Optional. Used to build the Python bindings. Python 2 support was removed in libguestfs 1.42.1.</dd> 
<dt>Python &quot;unittest&quot;</dt> 
<dd>Optional. Used to run the Python testsuite.</dd> 
<dt>Ruby</dt> 
 
<dt>rake</dt> 
 
<dt>rubygem-minitest</dt> 
 
<dt>rubygem-rdoc</dt> 
<dd>Optional. Used to build the Ruby bindings.</dd> 
<dt>Java ≥ 1.6</dt> 
<dd>Optional. Java, JNI and jpackage-utils are needed for building Java bindings.</dd> 
<dt>GHC</dt> 
<dd>Optional. Used to build the Haskell bindings.</dd> 
<dt>PHP</dt> 
 
<dt>phpize</dt> 
<dd>Optional. Used to build the PHP bindings.</dd> 
<dt>LUA</dt> 
<dd>Optional. Used to build the LUA bindings.</dd> 
<dt>Erlang ≥ 23</dt> 
 
<dt>ei</dt> 
<dd>Optional. Used to build the Erlang bindings. Note that Erlang ≤ 22 will not work unless you use libguestfs ≤ 1.42.</dd> 
<dt>golang ≥ 1.1.1</dt> 
<dd>Optional. Used to build the Go bindings.</dd> 
<dt>valgrind</dt> 
<dd>Optional. For testing memory problems.</dd> 
<dt>libvirt-python</dt> 
<dd>Optional. For testing Python libvirt/libguestfs interactions.</dd> 
<dt>Perl &quot;libintl&quot;</dt> 
<dd>Optional.</dd> 
<dt>bash-completion</dt> 
<dd>Optional. For tab-completion of commands in bash.</dd> 
<dt>libtsk</dt> 
<dd>Optional. Library for filesystem forensics analysis.</dd> 
<dt>yara ≥ 4.0.0</dt> 
<dd>Optional. Tool for categorizing files based on their content.</dd>
</dl> <h2>BUILDING FROM GIT</h2>
<p>You will need to install additional dependencies &quot;autoconf&quot;, &quot;automake&quot;, &quot;gettext&quot;, OCaml findlib and po4a when building from git.</p>

<pre> git clone https://github.com/libguestfs/libguestfs
 cd libguestfs
 git submodule update --init
 autoreconf -i
 ./configure
 make
</pre> <h2>BUILDING FROM TARBALLS</h2>
<p>Tarballs are downloaded from http://download.libguestfs.org/. Stable tarballs are signed with the GnuPG key for &quot;rich@annexia.org&quot;, see https://pgp.mit.edu/pks/lookup?op=vindex&amp;search=0x91738F73E1B768A0. The fingerprint is &quot;F777 4FB1 AD07 4A7E 8C87 67EA 9173 8F73 E1B7 68A0&quot;.</p>
<p>Download and unpack the tarball.</p>

<pre> cd libguestfs-1.xx.yy
 ./configure
 make
</pre> <h2>RUNNING THE TESTS</h2>
<p><b>DO NOT run the tests as root!</b> Libguestfs can be built and tested as non-root. Running the tests as root could even be dangerous, don't do it.</p>
<p>To sanity check that the build worked, do:</p>

<pre> make quickcheck
</pre>
<p>To run the basic tests, do:</p>

<pre> make check
</pre>
<p>There are many more tests you can run. See <b><a href="/docs/linux/man/1-guestfs-hacking/">guestfs-hacking</a></b>(1) for details.</p> <h2>INSTALLING</h2>
<p><b>DO NOT use </b><b>&quot;make install&quot;</b><b>!</b> You'll end up with conflicting versions of libguestfs installed, and this causes constant headaches for users. See the next section for how to use the <i>./run</i> script instead.</p>
<p>Distro packagers can use:</p>

<pre> make INSTALLDIRS=vendor DESTDIR=[temp-build-dir] install
</pre> <h2>THE ./run SCRIPT</h2>
<p>You can run <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) and the virt tools without needing to install them by using the <i>./run</i> script in the top directory. This script works by setting several environment variables.</p>
<p>For example:</p>

<pre> ./run guestfish [usual guestfish args ...]
 ./run virt-inspector [usual virt-inspector args ...]
</pre>
<p>The <i>./run</i> script adds every libguestfs binary to the $PATH, so the above examples run guestfish and virt-inspector from the build directory (not the globally installed guestfish if there is one).</p>
<p>You can use the script from any directory. If you wanted to run your own libguestfs-using program, then the following command will also work:</p>

<pre> /path/to/libguestfs/run ./my_program [...]
</pre>
<p>You can also run the C programs under valgrind like this:</p>

<pre> ./run valgrind [valgrind opts...] virt-cat [virt-cat opts...]
</pre>
<p>or under gdb:</p>

<pre> ./run gdb --args virt-cat [virt-cat opts...]
</pre>
<p>This also works with sudo (eg. if you need root access for libvirt or to access a block device):</p>

<pre> sudo ./run virt-cat -d LinuxGuest /etc/passwd
</pre>
<p>To set environment variables, you can either do:</p>

<pre> LIBGUESTFS_HV=/my/qemu ./run guestfish
</pre>
<p>or:</p>

<pre> ./run env LIBGUESTFS_HV=/my/qemu guestfish
</pre> <h2><i>local*</i> FILES</h2>
<p>Files in the top source directory that begin with the prefix <i>local*</i> are ignored by git. These files can contain local configuration or scripts that you need to build libguestfs.</p>
<p>I have a file called <i>localconfigure</i> which is a simple wrapper around <i>configure</i> containing local configure customizations that I need. It looks like this:</p>

<pre> . localenv
 ./configure.sh \
     -C \
     --enable-werror \
     &quot;$@&quot;
</pre>
<p>So I can use this to build libguestfs:</p>

<pre> ./localconfigure &amp;&amp; make
</pre>
<p>If there is a file in the top build directory called <i>localenv</i>, then it will be sourced by &quot;make&quot;. This file can contain any local environment variables needed, eg. for skipping tests:</p>

<pre> # Skip this test, it is broken.
 export SKIP_TEST_BTRFS_FSCK=1
</pre>
<p>Note that <i>localenv</i> is included by the top Makefile (so it’s a Makefile fragment). But if it is also sourced by your <i>localconfigure</i> script then it is used as a shell script.</p> <h2>SELECTED ./configure SETTINGS</h2>
<p>There are many &quot;./configure&quot; options. Use:</p>

<pre> ./configure --help
</pre>
<p>to list them all. This section covers some of the more important ones.</p>
<dl> 
<dt><b>--disable-appliance --disable-daemon</b></dt> 
<dd>See &quot;USING A PREBUILT BINARY APPLIANCE&quot; below.</dd> 
<dt><b>--disable-erlang</b></dt> 
 
<dt><b>--disable-golang</b></dt> 
 
<dt><b>--disable-haskell</b></dt> 
 
<dt><b>--disable-lua</b></dt> 
 
<dt><b>--disable-ocaml</b></dt> 
 
<dt><b>--disable-perl</b></dt> 
 
<dt><b>--disable-php</b></dt> 
 
<dt><b>--disable-python</b></dt> 
 
<dt><b>--disable-ruby</b></dt> 
<dd>Disable specific language bindings, even if &quot;./configure&quot; finds all the necessary libraries are installed so that they could be compiled. <p>Note that disabling OCaml (bindings) or Perl will have the knock-on effect of disabling parts of the test suite and some tools.</p> <p>OCaml is required to build libguestfs and this requirement cannot be removed. Using <i>--disable-ocaml</i> only disables the bindings.</p> </dd> 
<dt><b>--disable-fuse</b></dt> 
<dd>Disable FUSE support in the API and the <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) tool.</dd> 
<dt><b>--disable-static</b></dt> 
<dd>Don’t build a static linked version of the libguestfs library.</dd> 
<dt><b>--enable-install-daemon</b></dt> 
<dd>Normally <b>guestfsd</b>(8) is not installed by &quot;make install&quot;, since that wouldn't be useful (instead it is &quot;installed&quot; inside the supermin appliance). However if packagers are building &quot;libguestfs live&quot; then they should use this option.</dd> 
<dt><b>--enable-werror</b></dt> 
<dd>This turns compiler warnings into errors (ie. &quot;-Werror&quot;). Use this for development, especially when submitting patches. It should generally <i>not</i> be used for production or distro builds.</dd> 
<dt><b>--with-default-backend=libvirt</b></dt> 
<dd>This controls the default method that libguestfs uses to run qemu (see &quot;BACKEND&quot; in <b>guestfs</b>(3)). If not specified, the default backend is &quot;direct&quot;, which means libguestfs runs qemu directly. <p>Fedora and Red Hat Enterprise Linux (RHEL) ≥ 7 use this flag to change the default backend to &quot;libvirt&quot;, because (especially in RHEL) the policy is not to allow any program to run qemu except via libvirt.</p> <p>Note that despite this setting, all backends are built into libguestfs, and you can override the backend at runtime by setting the $LIBGUESTFS_BACKEND environment variable (or using API methods).</p> </dd> 
<dt><b>--with-distro=REDHAT|DEBIAN|...</b></dt> 
<dd>Libguestfs needs to know which Linux distro is in use so it can choose package names for the appliance correctly (see for example <i>appliance/packagelist.in</i>). It normally does this automatically. <p>However if you can building or packaging libguestfs on a new distro then you can use <i>--with-distro</i> to specify that the distro is similar to an existing one (eg. <i>--with-distro=REDHAT</i> if the distro is a new Red Hat or CentOS derivative).</p> <p>Note that if your distro is completely new then it may still require upstream modifications.</p> </dd> 
<dt><b>--with-extra=&quot;</b><i>distroname</i>=<i>version</i>,libvirt,...<b>&quot;</b></dt> 
 
<dt><b>--with-extra=&quot;local&quot;</b></dt> 
<dd>This option controls the &quot;extra&quot; field returned by &quot;guestfs_version&quot; in <b>guestfs</b>(3) and also printed by virt tools' <i>--version</i> option. It is a free text field, but a good idea is to encode a comma-separated list of facts such as the distro name and version, whether libvirt is the default backend, and anything else that may help with debugging problems raised by users. <p>For custom and/or local builds, this can be set to &quot;local&quot; to indicate this is <i>not</i> a distro build.</p> </dd> 
<dt><b>--without-libvirt</b></dt> 
<dd>Compile libguestfs without libvirt support, even if libvirt development libraries are installed.</dd> 
<dt><b>--with-qemu=&quot;</b>bin1 bin2 ...<b>&quot;</b></dt> 
<dd>Provide an alternate qemu binary (or list of binaries). This can be overridden at runtime by setting the &quot;LIBGUESTFS_HV&quot; environment variable.</dd> 
<dt><b>--with-supermin-packager-config=</b><i>yum.conf</i></dt> 
<dd>This passes the <i>--packager-config</i> option to <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1). <p>The most common use for this is to build the appliance using an alternate repository (instead of using the installed yum/dnf/apt/etc configuration to find and download packages). You might need to use this if you want to build libguestfs without having a network connection. Examples of using this can be found in the Fedora &quot;libguestfs.spec&quot; file (see &quot;BUILDING A PACKAGE FOR FEDORA&quot; below for resources).</p> </dd> 
<dt><b>--with-supermin-extra-options=&quot;</b>--opt1 --opt2 ...<b>&quot;</b></dt> 
<dd>Pass additional options to <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1). See <i>appliance/make.sh.in</i> to understand precisely what this does.</dd> 
<dt><b>PYTHON</b></dt> 
<dd>This environment variable may be set to point to a python binary (eg. &quot;python3&quot;). When &quot;./configure&quot; runs, it inspects this python binary to find the version of Python, the location of Python libraries and so on.</dd> 
<dt><b>SUPERMIN</b></dt> 
<dd>This environment variable can be set to choose an alternative <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1) binary. This might be used, for example, if you want to use a newer upstream version of supermin than is packaged for your distro, or if supermin is not packaged at all. On RHEL 7, you must set &quot;SUPERMIN=/usr/bin/supermin5&quot; when compiling libguestfs.</dd>
</dl> <h2>NOTES ABOUT QEMU AND KVM</h2>
<p>A common problem is with broken or incompatible qemu releases.</p>
<p>Different versions of qemu have problems booting the appliance for different reasons. This varies between versions of qemu, and Linux distributions which add their own patches.</p>
<p>If you find a problem, you could try using your own qemu built from source (qemu is very easy to build from source), with a &quot;qemu wrapper&quot;. See &quot;QEMU WRAPPERS&quot; in <b>guestfs</b>(3).</p>
<p>By default the configure script will look for qemu-kvm (KVM support). KVM is much faster than using plain qemu.</p>
<p>You may also need to enable KVM support for non-root users, by following these instructions: http://www.linux-kvm.org/page/FAQ#How_can_I_use_kvm_with_a_non-privileged_user.3F</p>
<p>On some systems, this will work too:</p>

<pre> chmod 0666 /dev/kvm
</pre>
<p>On some systems, the chmod will not survive a reboot, and you will need to make edits to the udev configuration.</p> <h2>USING CLANG (LLVM) INSTEAD OF GCC</h2>
<pre> export CC=clang
 ./configure
 make
</pre> <h2>USING A PREBUILT BINARY APPLIANCE</h2>
<p>To understand what the libguestfs appliance means, see <b><a href="/docs/linux/man/1-guestfs-internals/">guestfs-internals</a></b>(1).</p>
<p>If you are using non-Linux, or a Linux distribution that does not have <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1) support, or simply if you don't want to build your own libguestfs appliance, then you can use one of the prebuilt binary appliances that we supply: http://libguestfs.org/download/binaries/appliance</p>
<p>Build libguestfs like this:</p>

<pre> ./configure --disable-appliance --disable-daemon
 make
</pre>
<p>Set $LIBGUESTFS_PATH to the path where you unpacked the appliance tarball, eg:</p>

<pre> export LIBGUESTFS_PATH=/usr/local/lib/guestfs/appliance
</pre>
<p>and run the libguestfs programs and virt tools in the normal way, eg. using the <i>./run</i> script (see above).</p> <h2>BUILDING A PACKAGE FOR FEDORA</h2>
<p>The Fedora spec file is stored under: http://pkgs.fedoraproject.org/cgit/rpms/libguestfs.git/</p>
<p>Libguestfs is built in Fedora using the ordinary Fedora build system (Koji).</p> <h2>BUILDING A PACKAGE FOR RED HAT ENTERPRISE LINUX</h2>
<p>Red Hat Enterprise Linux (RHEL) builds of libguestfs are heavily patched. There are broadly two types of patches we apply:</p>
<ul> <li>We disable many features that we do not wish to support for RHEL customers. For example, the &quot;libguestfs live&quot; feature is disabled.</li> <li>We backport upstream features.</li>
</ul>
<p>The patches we apply to RHEL releases are available publicly in the upstream git repository, in a branch called &quot;rhel-x.y&quot;</p>
<p>For example, the RHEL 7.3 patches are available here: https://github.com/libguestfs/libguestfs/commits/rhel-7.3</p>
<p>The sources and spec files for RHEL versions of libguestfs are available on https://git.centos.org/project/rpms, and see also https://wiki.centos.org/Sources.</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b>guestfs-examples</b>(3), <b><a href="/docs/linux/man/1-guestfs-hacking/">guestfs-hacking</a></b>(1), <b><a href="/docs/linux/man/1-guestfs-internals/">guestfs-internals</a></b>(1), <b><a href="/docs/linux/man/1-guestfs-performance/">guestfs-performance</a></b>(1), <b><a href="/docs/linux/man/1-guestfs-release-notes/">guestfs-release-notes</a></b>(1), <b><a href="/docs/linux/man/1-guestfs-testing/">guestfs-testing</a></b>(1), <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1), <b>libguestfs-make-fixed-appliance</b>(1), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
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
