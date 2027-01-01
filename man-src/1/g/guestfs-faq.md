---

title: "guestfs-faq(1)"
name: "guestfs-faq"
section: "1"
letter: "g"
url: "/docs/linux/man/1-guestfs-faq/"
description: "guestfs-faq – libguestfs Frequently Asked Questions (FAQ)"
---

<p>guestfs-faq – libguestfs Frequently Asked Questions (FAQ)</p> <h2>ABOUT LIBGUESTFS</h2> <h3>What is libguestfs?</h3>
<p>libguestfs is a way to create, access and modify disk images. You can look inside disk images, modify the files they contain, create them from scratch, resize them, and much more. It’s especially useful from scripts and programs and from the command line.</p>
<p>libguestfs is a C library (hence &quot;lib-&quot;), and a set of tools built on this library, and bindings for many common programming languages.</p>
<p>For more information about what libguestfs can do read the introduction on the home page (http://libguestfs.org).</p> <h3>What are the virt tools?</h3>
<p>Virt tools (website: http://virt-tools.org) are a whole set of virtualization management tools aimed at system administrators. Some of them come from libguestfs, some from libvirt and many others from other open source projects. So virt tools is a superset of libguestfs. However libguestfs comes with many important tools. See http://libguestfs.org for a full list.</p> <h3>Does libguestfs need { libvirt / KVM / Red Hat / Fedora }?</h3>
<p>No!</p>
<p>libvirt is not a requirement for libguestfs.</p>
<p>libguestfs works with any disk image, including ones created in VMware, KVM, qemu, VirtualBox, Xen, and many other hypervisors, and ones which you have created from scratch.</p>
<p>Red Hat sponsors (ie. pays for) development of libguestfs and a huge number of other open source projects. But you can run libguestfs and the virt tools on many different Linux distros and Mac OS X. We try our best to support all Linux distros as first-class citizens. Some virt tools have been ported to Windows.</p> <h3>How does libguestfs compare to other tools?</h3>
<dl> 
<dt><i>vs. kpartx</i></dt> 
<dd>Libguestfs takes a different approach from kpartx. kpartx needs root, and mounts filesystems on the host kernel (which can be insecure - see <b><a href="/docs/linux/man/1-guestfs-security/">guestfs-security</a></b>(1)). Libguestfs isolates your host kernel from guests, is more flexible, scriptable, supports LVM, doesn't require root, is isolated from other processes, and cleans up after itself. Libguestfs is more than just file access because you can use it to create images from scratch.</dd> 
<dt><i>vs. vdfuse</i></dt> 
<dd>vdfuse is like kpartx but for VirtualBox images. See the kpartx comparison above. You can use libguestfs on the partition files exposed by vdfuse, although it’s not necessary since libguestfs can access VirtualBox images directly.</dd> 
<dt><i>vs. qemu-nbd</i></dt> 
<dd>NBD (Network Block Device) is a protocol for exporting block devices over the network. qemu-nbd is an NBD server which can handle any disk format supported by qemu (eg. raw, qcow2). You can use libguestfs and qemu-nbd or nbdkit together to access block devices over the network, for example: &quot;guestfish -a nbd://remote&quot;</dd> 
<dt><i>vs. mounting filesystems in the host</i></dt> 
<dd>Mounting guest filesystems in the host is insecure and should be avoided completely for untrusted guests. Use libguestfs to provide a layer of protection against filesystem exploits. See also <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1).</dd> 
<dt><i>vs. parted</i></dt> 
<dd>Libguestfs supports LVM. Libguestfs uses parted and provides most parted features through the libguestfs API.</dd>
</dl> <h2>GETTING HELP AND REPORTING BUGS</h2> <h3>How do I know what version I'm using?</h3>
<p>The simplest method is:</p>

<pre> guestfish --version
</pre>
<p>Libguestfs development happens along an unstable branch and we periodically create a stable branch which we backport stable patches to. To find out more, read &quot;LIBGUESTFS VERSION NUMBERS&quot; in <b>guestfs</b>(3).</p> <h3>How can I get help?</h3> <h3>What mailing lists or chat rooms are available?</h3>
<p>If you are a Red Hat customer using Red Hat Enterprise Linux, please contact Red Hat Support: http://redhat.com/support</p>
<p>There is a mailing list, mainly for development, but users are also welcome to ask questions about libguestfs and the virt tools: https://lists.libguestfs.org</p>
<p>You can also talk to us on IRC channel &quot;#guestfs&quot; on Libera Chat. We're not always around, so please stay in the channel after asking your question and someone will get back to you.</p>
<p>For other virt tools (not ones supplied with libguestfs) there is a general virt tools mailing list: https://www.redhat.com/mailman/listinfo/virt-tools-list</p> <h3>How do I report bugs?</h3>
<p>Please use the following link to enter a bug in Bugzilla:</p>
<p>https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>Include as much detail as you can and a way to reproduce the problem.</p>
<p>Include the full output of <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1).</p> <h2>COMMON PROBLEMS</h2>
<p>See also &quot;LIBGUESTFS GOTCHAS&quot; in <b>guestfs</b>(3) for some &quot;gotchas&quot; with using the libguestfs API.</p> <h3>&quot;Could not allocate dynamic translator buffer&quot;</h3>
<p>This obscure error is in fact an SELinux failure. You have to enable the following SELinux boolean:</p>

<pre> setsebool -P virt_use_execmem=on
</pre>
<p>For more information see https://bugzilla.redhat.com/show_bug.cgi?id=806106.</p> <h3>&quot;child process died unexpectedly&quot;</h3>
<p>[This error message was changed in libguestfs 1.21.18 to something more explanatory.]</p>
<p>This error indicates that qemu failed or the host kernel could not boot. To get further information about the failure, you have to run:</p>

<pre> libguestfs-test-tool
</pre>
<p>If, after using this, you still don’t understand the failure, contact us (see previous section).</p> <h3>libguestfs: error: cannot find any suitable libguestfs supermin, fixed or old-style appliance on LIBGUESTFS_PATH</h3> <h3>febootstrap-supermin-helper: ext2: parent directory not found</h3> <h3>supermin-helper: ext2: parent directory not found</h3>
<p>[This issue is fixed permanently in libguestfs ≥ 1.26.]</p>
<p>If you see any of these errors on Debian/Ubuntu, you need to run the following command:</p>

<pre> sudo update-guestfs-appliance
</pre> <h3>&quot;Permission denied&quot; when running libguestfs as root</h3>
<p>You get a permission denied error when opening a disk image, even though you are running libguestfs as root.</p>
<p>This is caused by libvirt, and so only happens when using the libvirt backend. When run as root, libvirt decides to run the qemu appliance as user &quot;qemu.qemu&quot;. Unfortunately this usually means that qemu cannot open disk images, especially if those disk images are owned by root, or are present in directories which require root access.</p>
<p>There is a bug open against libvirt to fix this: https://bugzilla.redhat.com/show_bug.cgi?id=1045069</p>
<p>You can work around this by one of the following methods:</p>
<ul> <li>Switch to the direct backend:  <pre> export LIBGUESTFS_BACKEND=direct
    </pre> </li> <li>Don’t run libguestfs as root.</li> <li>Chmod the disk image and any parent directories so that the qemu user can access them.</li> <li>(Nasty) Edit <i>/etc/libvirt/qemu.conf</i> and change the &quot;user&quot; setting.</li>
</ul> <h3>execl: /init: Permission denied</h3>
<p><b>Note:</b> If this error happens when you are using a distro package of libguestfs (eg. from Fedora, Debian, etc) then file a bug against the distro. This is not an error which normal users should ever see if the distro package has been prepared correctly.</p>
<p>This error happens during the supermin boot phase of starting the appliance:</p>

<pre> supermin: mounting new root on /root
 supermin: chroot
 execl: /init: Permission denied
 supermin: debug: listing directory /
 [...followed by a lot of debug output...]
</pre>
<p>This is a complicated bug related to <b><a href="/docs/linux/man/1-supermin/">supermin</a></b>(1) appliances. The appliance is constructed by copying files like <i>/bin/bash</i> and many libraries from the host. The file &quot;hostfiles&quot; lists the files that should be copied from the host into the appliance. If some files don't exist on the host then they are missed out, but if these files are needed in order to (eg) run <i>/bin/bash</i> then you'll see the above error.</p>
<p>Diagnosing the problem involves studying the libraries needed by <i>/bin/bash</i>, ie:</p>

<pre> ldd /bin/bash
</pre>
<p>comparing that with &quot;hostfiles&quot;, with the files actually available in the host filesystem, and with the debug output printed in the error message. Once you've worked out which file is missing, install that file using your package manager and try again.</p>
<p>You should also check that files like <i>/init</i> and <i>/bin/bash</i> (in the appliance) are executable. The debug output shows file modes.</p> <h2>DOWNLOADING, INSTALLING, COMPILING LIBGUESTFS</h2> <h3>Where can I get the latest binaries for ...?</h3>
<dl> 
<dt>Fedora ≥ 11</dt> 
<dd>Use:  <pre> yum install '*guestf*'
    </pre> <p>For the latest builds, see: http://koji.fedoraproject.org/koji/packageinfo?packageID=8391</p> </dd> 
<dt>Red Hat Enterprise Linux</dt> 

</dl> <dl> 
<dt>RHEL 6</dt> 
 
<dt>RHEL 7</dt> 
<dd>It is part of the default install. On RHEL 6 and 7 (only) you have to install &quot;libguestfs-winsupport&quot; to get Windows guest support.</dd>
</dl> 
<dl> 
<dt>Debian and Ubuntu</dt> 
<dd>For libguestfs &lt; 1.26, after installing libguestfs you need to do:  <pre> sudo update-guestfs-appliance
    </pre> <p>(This script has been removed on Debian/Ubuntu with libguestfs ≥ 1.26 and instead the appliance is built on demand.)</p> <p>On Ubuntu only:</p>  <pre> sudo chmod 0644 /boot/vmlinuz*
    </pre> <p>You may need to add yourself to the &quot;kvm&quot; group:</p>  <pre> sudo usermod -a -G kvm yourlogin
    </pre> </dd>
</dl> <dl> 
<dt>Debian Squeeze (6)</dt> 
<dd>Hilko Bengen has built libguestfs in squeeze backports: http://packages.debian.org/search?keywords=guestfs&amp;searchon=names&amp;section=all&amp;suite=squeeze-backports</dd> 
<dt>Debian Wheezy and later (7+)</dt> 
<dd>Hilko Bengen supports libguestfs on Debian. Official Debian packages are available: http://packages.debian.org/search?keywords=libguestfs</dd> 
<dt>Ubuntu</dt> 
<dd>We don’t have a full time Ubuntu maintainer, and the packages supplied by Canonical (which are outside our control) are sometimes broken. <p>Canonical decided to change the permissions on the kernel so that it's not readable except by root. This is completely stupid, but they won't change it (https://bugs.launchpad.net/ubuntu/+source/linux/+bug/759725). So every user should do this:</p>  <pre> sudo chmod 0644 /boot/vmlinuz*
    </pre> </dd>
</dl> <dl> 
<dt>Ubuntu 12.04</dt> 
<dd>libguestfs in this version of Ubuntu works, but you need to update febootstrap and seabios to the latest versions. <p>You need febootstrap ≥ 3.14-2 from: http://packages.ubuntu.com/precise/febootstrap</p> <p>After installing or updating febootstrap, rebuild the appliance:</p>  <pre> sudo update-guestfs-appliance
    </pre> <p>You need seabios ≥ 0.6.2-0ubuntu2.1 or ≥ 0.6.2-0ubuntu3 from: http://packages.ubuntu.com/precise-updates/seabios or http://packages.ubuntu.com/quantal/seabios</p> <p>Also you need to do (see above):</p>  <pre> sudo chmod 0644 /boot/vmlinuz*
    </pre> </dd>
</dl>  
<dl> 
<dt>Gentoo</dt> 
<dd>Libguestfs was added to Gentoo in 2012-07 by Andreis Vinogradovs (libguestfs) and Maxim Koltsov (mainly hivex). Do:  <pre> emerge libguestfs
    </pre> </dd> 
<dt>Mageia</dt> 
<dd>Libguestfs was added to Mageia in 2013-08. Do:  <pre> urpmi libguestfs
    </pre> </dd> 
<dt>SuSE</dt> 
<dd>Libguestfs was added to SuSE in 2012 by Olaf Hering.</dd> 
<dt>ArchLinux</dt> 
<dd>Libguestfs was added to the AUR in 2010.</dd> 
<dt>Other Linux distro</dt> 
<dd>Compile from source (next section).</dd> 
<dt>Other non-Linux distro</dt> 
<dd>You'll have to compile from source, and port it.</dd>
</dl> <h3>How can I compile and install libguestfs from source?</h3>
<p>You can compile libguestfs from git or a source tarball. Read the README file before starting.</p>
<p>Git: https://github.com/libguestfs/libguestfs Source tarballs: http://libguestfs.org/download</p>
<p>Don’t run &quot;make install&quot;! Use the &quot;./run&quot; script instead (see README).</p> <h3>How can I compile and install libguestfs if my distro doesn't have new enough qemu/supermin/kernel?</h3>
<p>Libguestfs needs supermin 5. If supermin 5 hasn't been ported to your distro, then see the question below.</p>
<p>First compile qemu, supermin and/or the kernel from source. You do <i>not</i> need to &quot;make install&quot; them.</p>
<p>In the libguestfs source directory, create two files. &quot;localconfigure&quot; should contain:</p>

<pre> source localenv
 #export PATH=/tmp/qemu/x86_64-softmmu:$PATH
 ./configure --prefix /usr &quot;$@&quot;
</pre>
<p>Make &quot;localconfigure&quot; executable.</p>
<p>&quot;localenv&quot; should contain:</p>

<pre> #export SUPERMIN=/tmp/supermin/src/supermin
 #export LIBGUESTFS_HV=/tmp/qemu/x86_64-softmmu/qemu-system-x86_64
 #export SUPERMIN_KERNEL=/tmp/linux/arch/x86/boot/bzImage
 #export SUPERMIN_KERNEL_VERSION=4.XX.0
 #export SUPERMIN_MODULES=/tmp/lib/modules/4.XX.0
</pre>
<p>Uncomment and adjust these lines as required to use the alternate programs you have compiled.</p>
<p>Use &quot;./localconfigure&quot; instead of &quot;./configure&quot;, but otherwise you compile libguestfs as usual.</p>
<p>Don’t run &quot;make install&quot;! Use the &quot;./run&quot; script instead (see README).</p> <h3>How can I compile and install libguestfs without supermin?</h3>
<p>If supermin 5 supports your distro, but you don’t happen to have a new enough supermin installed, then see the previous question.</p>
<p>If supermin 5 doesn't support your distro at all, you will need to use the &quot;fixed appliance method&quot; where you use a pre-compiled binary appliance. To build libguestfs without supermin, you need to pass &quot;--disable-appliance --disable-daemon&quot; to either <i>./configure</i> or <i>./configure</i> (depending whether you are building respectively from git or from tarballs). Then, when using libguestfs, you <b>must</b> set the &quot;LIBGUESTFS_PATH&quot; environment variable to the directory of a pre-compiled appliance, as also described in &quot;FIXED APPLIANCE&quot; in <b><a href="/docs/linux/man/1-guestfs-internals/">guestfs-internals</a></b>(1).</p>
<p>For pre-compiled appliances, see also: http://libguestfs.org/download/binaries/appliance/.</p>
<p>Patches to port supermin to more Linux distros are welcome.</p> <h3>How can I add support for sVirt?</h3>
<p><b>Note for Fedora/RHEL users:</b> This configuration is the default starting with Fedora 18 and RHEL 7. If you find any problems, please let us know or file a bug.</p>
<p>SVirt provides a hardened appliance using SELinux, making it very hard for a rogue disk image to &quot;escape&quot; from the confinement of libguestfs and damage the host (it's fair to say that even in standard libguestfs this would be hard, but sVirt provides an extra layer of protection for the host and more importantly protects virtual machines on the same host from each other).</p>
<p>Currently to enable sVirt you will need libvirt ≥ 0.10.2 (1.0 or later preferred), libguestfs ≥ 1.20, and the SELinux policies from recent Fedora. If you are not running Fedora 18+, you will need to make changes to your SELinux policy - contact us on the mailing list.</p>
<p>Once you have the requirements, do:</p>

<pre> ./configure --with-default-backend=libvirt       # libguestfs &gt;= 1.22
 ./configure --with-default-attach-method=libvirt # libguestfs &lt;= 1.20
 make
</pre>
<p>Set SELinux to Enforcing mode, and sVirt should be used automatically.</p>
<p>All, or almost all, features of libguestfs should work under sVirt. There is one known shortcoming: <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1) will not use libvirt (hence sVirt), but falls back to direct launch of qemu. So you won't currently get the benefit of sVirt protection when using virt-rescue.</p>
<p>You can check if sVirt is being used by enabling libvirtd logging (see <i>/etc/libvirt/libvirtd.log</i>), killing and restarting libvirtd, and checking the log files for &quot;Setting SELinux context on ...&quot; messages.</p>
<p>In theory sVirt should support AppArmor, but we have not tried it. It will almost certainly require patching libvirt and writing an AppArmor policy.</p> <h3>Libguestfs has a really long list of dependencies!</h3>
<p>The base library doesn't depend on very much, but there are three causes of the long list of other dependencies:</p>
<dl> 
<dt>1.</dt> 
<dd>Libguestfs has to be able to read and edit many different disk formats. For example, XFS support requires XFS tools.</dd> 
<dt>2.</dt> 
<dd>There are language bindings for many different languages, all requiring their own development tools. All language bindings (except C) are optional.</dd> 
<dt>3.</dt> 
<dd>There are some optional library features which can be disabled.</dd>
</dl>
<p>Since libguestfs ≥ 1.26 it is possible to split up the appliance dependencies (item 1 in the list above) and thus have (eg) &quot;libguestfs-xfs&quot; as a separate subpackage for processing XFS disk images. We encourage downstream packagers to start splitting the base libguestfs package into smaller subpackages.</p> <h3>Errors during launch on Fedora ≥ 18, RHEL ≥ 7</h3>
<p>In Fedora ≥ 18 and RHEL ≥ 7, libguestfs uses libvirt to manage the appliance. Previously (and upstream) libguestfs runs qemu directly:</p>

<pre> ┌──────────────────────────────────┐
 │ libguestfs                       │
 ├────────────────┬─────────────────┤
 │ direct backend │ libvirt backend │
 └────────────────┴─────────────────┘
        ↓                  ↓
    ┌───────┐         ┌──────────┐
    │ qemu  │         │ libvirtd │
    └───────┘         └──────────┘
                           ↓
                       ┌───────┐
                       │ qemu  │
                       └───────┘
 
    upstream          Fedora 18+
    non-Fedora         RHEL 7+
    non-RHEL
</pre>
<p>The libvirt backend is more sophisticated, supporting SELinux/sVirt (see above) and more. It is, however, more complex and so less robust.</p>
<p>If you have permissions problems using the libvirt backend, you can switch to the direct backend by setting this environment variable:</p>

<pre> export LIBGUESTFS_BACKEND=direct
</pre>
<p>before running any libguestfs program or virt tool.</p> <h3>How can I switch to a fixed / prebuilt appliance?</h3>
<p>This may improve the stability and performance of libguestfs on Fedora and RHEL.</p>
<p>Any time after installing libguestfs, run the following commands as root:</p>

<pre> mkdir -p /usr/local/lib/guestfs/appliance
 libguestfs-make-fixed-appliance /usr/local/lib/guestfs/appliance
 ls -l /usr/local/lib/guestfs/appliance
</pre>
<p>Now set the following environment variable before using libguestfs or any virt tool:</p>

<pre> export LIBGUESTFS_PATH=/usr/local/lib/guestfs/appliance
</pre>
<p>Of course you can change the path to any directory you want. You can share the appliance across machines that have the same architecture (eg. all x86-64), but note that libvirt will prevent you from sharing the appliance across NFS because of permissions problems (so either switch to the direct backend or don't use NFS).</p> <h3>How can I speed up libguestfs builds?</h3>
<p>By far the most important thing you can do is to install and properly configure Squid. Note that the default configuration that ships with Squid is rubbish, so configuring it is not optional.</p>
<p>A very good place to start with Squid configuration is here: https://fedoraproject.org/wiki/Extras/MockTricks#Using_Squid_to_Speed_Up_Mock_package_downloads</p>
<p>Make sure Squid is running, and that the environment variables $http_proxy and $ftp_proxy are pointing to it.</p>
<p>With Squid running and correctly configured, appliance builds should be reduced to a few minutes.</p>
<p><i>How can I speed up libguestfs builds (Debian)?</i></p>
<p>Hilko Bengen suggests using &quot;approx&quot; which is a Debian archive proxy (http://packages.debian.org/approx). This tool is documented on Debian in the <b>approx</b>(8) manual page.</p> <h2>SPEED, DISK SPACE USED BY LIBGUESTFS</h2>
<p><b>Note:</b> Most of the information in this section has moved: <b><a href="/docs/linux/man/1-guestfs-performance/">guestfs-performance</a></b>(1).</p> <h3>Upload or write seem very slow.</h3>
<p>If the underlying disk is not fully allocated (eg. sparse raw or qcow2) then writes can be slow because the host operating system has to do costly disk allocations while you are writing. The solution is to use a fully allocated format instead, ie. non-sparse raw, or qcow2 with the &quot;preallocation=metadata&quot; option.</p> <h3>Libguestfs uses too much disk space!</h3>
<p>libguestfs caches a large-ish appliance in:</p>

<pre> /var/tmp/.guestfs-&lt;UID&gt;
</pre>
<p>If the environment variable &quot;TMPDIR&quot; is defined, then <i>$TMPDIR</i><i>/.guestfs-&lt;UID&gt;</i> is used instead.</p>
<p>It is safe to delete this directory when you are not using libguestfs.</p> <h3>virt-sparsify seems to make the image grow to the full size of the virtual disk</h3>
<p>If the input to <b><a href="/docs/linux/man/1-virt-sparsify/">virt-sparsify</a></b>(1) is raw, then the output will be raw sparse. Make sure you are measuring the output with a tool which understands sparseness such as &quot;du -sh&quot;. It can make a huge difference:</p>

<pre> $ ls -lh test1.img
 -rw-rw-r--. 1 rjones rjones 100M Aug  8 08:08 test1.img
 $ du -sh test1.img
 3.6M   test1.img
</pre>
<p>(Compare the apparent size <b>100M</b> vs the actual size <b>3.6M</b>)</p>
<p>If all this confuses you, use a non-sparse output format by specifying the <i>--convert</i> option, eg:</p>

<pre> virt-sparsify --convert qcow2 disk.raw disk.qcow2
</pre> <h3>Why doesn't virt-resize work on the disk image in-place?</h3>
<p>Resizing a disk image is very tricky -- especially making sure that you don't lose data or break the bootloader. The current method effectively creates a new disk image and copies the data plus bootloader from the old one. If something goes wrong, you can always go back to the original.</p>
<p>If we were to make virt-resize work in-place then there would have to be limitations: for example, you wouldn't be allowed to move existing partitions (because moving data across the same disk is most likely to corrupt data in the event of a power failure or crash), and LVM would be very difficult to support (because of the almost arbitrary mapping between LV content and underlying disk blocks).</p>
<p>Another method we have considered is to place a snapshot over the original disk image, so that the original data is untouched and only differences are recorded in the snapshot. You can do this today using &quot;qemu-img create&quot; + &quot;virt-resize&quot;, but qemu currently isn't smart enough to recognize when the same block is written back to the snapshot as already exists in the backing disk, so you will find that this doesn't save you any space or time.</p>
<p>In summary, this is a hard problem, and what we have now mostly works so we are reluctant to change it.</p> <h3>Why doesn't virt-sparsify work on the disk image in-place?</h3>
<p>In libguestfs ≥ 1.26, virt-sparsify can now work on disk images in place. Use:</p>

<pre> virt-sparsify --in-place disk.img
</pre>
<p>But first you should read &quot;IN-PLACE SPARSIFICATION&quot; in <b><a href="/docs/linux/man/1-virt-sparsify/">virt-sparsify</a></b>(1).</p> <h2>PROBLEMS OPENING DISK IMAGES</h2> <h3>Remote libvirt guests cannot be opened.</h3>
<p>Opening remote libvirt guests is not supported at this time. For example this won't work:</p>

<pre> guestfish -c qemu://remote/system -d Guest
</pre>
<p>To open remote disks you have to export them somehow, then connect to the export. For example if you decided to use NBD:</p>

<pre> remote$ qemu-nbd -t -p 10809 guest.img
  local$ guestfish -a nbd://remote:10809 -i
</pre>
<p>Other possibilities include ssh (if qemu is recent enough), NFS or iSCSI. See &quot;REMOTE STORAGE&quot; in <b>guestfs</b>(3).</p> <h3>How can I open this strange disk source?</h3>
<p>You have a disk image located inside another system that requires access via a library / HTTP / REST / proprietary API, or is compressed or archived in some way. (One example would be remote access to OpenStack glance images without actually downloading them.)</p>
<p>We have a sister project called nbdkit (https://github.com/libguestfs/nbdkit). This project lets you turn any disk source into an NBD server. Libguestfs can access NBD servers directly, eg:</p>

<pre> guestfish -a nbd://remote
</pre>
<p>nbdkit is liberally licensed, so you can link it to or include it in proprietary libraries and code. It also has a simple, stable plugin API so you can easily write plugins against the API which will continue to work in future.</p> <h3>Error opening VMDK disks: &quot;uses a vmdk feature which is not supported by this qemu version: VMDK version 3&quot;</h3>
<p>Qemu (and hence libguestfs) only supports certain VMDK disk images. Others won't work, giving this or similar errors.</p>
<p>Ideally someone would fix qemu to support the latest VMDK features, but in the meantime you have three options:</p>
<dl> 
<dt>1.</dt> 
<dd>If the guest is hosted on a live, reachable ESX server, then locate and download the disk image called <i>somename-flat.vmdk</i>. Despite the name, this is a raw disk image, and can be opened by anything. <p>If you have a recent enough version of qemu and libguestfs, then you may be able to access this disk image remotely using either HTTPS or ssh. See &quot;REMOTE STORAGE&quot; in <b>guestfs</b>(3).</p> </dd> 
<dt>2.</dt> 
<dd>Use VMware’s proprietary vdiskmanager tool to convert the image to raw format.</dd> 
<dt>3.</dt> 
<dd>Use nbdkit with the proprietary VDDK plugin to live export the disk image as an NBD source. This should allow you to read and write the VMDK file.</dd>
</dl> <h3>UFS disks (as used by BSD) cannot be opened.</h3>
<p>The UFS filesystem format has many variants, and these are not self-identifying. The Linux kernel has to be told which variant of UFS it has to use, which libguestfs cannot know.</p>
<p>You have to pass the right &quot;ufstype&quot; mount option when mounting these filesystems.</p>
<p>See https://www.kernel.org/doc/Documentation/filesystems/ufs.txt</p> <h3>Windows ReFS</h3>
<p>Windows ReFS is Microsoft’s ZFS/Btrfs copy. This filesystem has not yet been reverse engineered and implemented in the Linux kernel, and therefore libguestfs doesn't support it. At the moment it seems to be very rare &quot;in the wild&quot;.</p> <h3>Non-ASCII characters don’t appear on VFAT filesystems.</h3>
<p>Typical symptoms of this problem:</p>
<ul> <li>You get an error when you create a file where the filename contains non-ASCII characters, particularly non 8-bit characters from Asian languages (Chinese, Japanese, etc). The filesystem is VFAT.</li> <li>When you list a directory from a VFAT filesystem, filenames appear as question marks.</li>
</ul>
<p>This is a design flaw of the GNU/Linux system.</p>
<p>VFAT stores long filenames as UTF-16 characters. When opening or returning filenames, the Linux kernel has to translate these to some form of 8 bit string. UTF-8 would be the obvious choice, except for Linux users who persist in using non-UTF-8 locales (the user’s locale is not known to the kernel because it’s a function of libc).</p>
<p>Therefore you have to tell the kernel what translation you want done when you mount the filesystem. The two methods are the &quot;iocharset&quot; parameter (which is not relevant to libguestfs) and the &quot;utf8&quot; flag.</p>
<p>So to use a VFAT filesystem you must add the &quot;utf8&quot; flag when mounting. From guestfish, use:</p>

<pre> &gt;&lt;fs&gt; mount-options utf8 /dev/sda1 /
</pre>
<p>or on the guestfish command line:</p>

<pre> guestfish [...] -m /dev/sda1:/:utf8
</pre>
<p>or from the API:</p>

<pre> guestfs_mount_options (g, &quot;utf8&quot;, &quot;/dev/sda1&quot;, &quot;/&quot;);
</pre>
<p>The kernel will then translate filenames to and from UTF-8 strings.</p>
<p>We considered adding this mount option transparently, but unfortunately there are several problems with doing that:</p>
<ul> <li>On some Linux systems, the &quot;utf8&quot; mount option doesn't work. We don't precisely understand what systems or why, but this was reliably reported by one user.</li> <li>It would prevent you from using the &quot;iocharset&quot; parameter because it is incompatible with &quot;utf8&quot;. It is probably not a good idea to use this parameter, but we don't want to prevent it.</li>
</ul> <h3>Non-ASCII characters appear as underscore (_) on ISO9660 filesystems.</h3>
<p>The filesystem was not prepared correctly with mkisofs or genisoimage. Make sure the filesystem was created using Joliet and/or Rock Ridge extensions. libguestfs does not require any special mount options to handle the filesystem.</p> <h3>Cannot open Windows guests which use NTFS.</h3>
<p>You see errors like:</p>

<pre> mount: unknown filesystem type 'ntfs'
</pre>
<p>On Red Hat Enterprise Linux or CentOS &lt; 7.2, you have to install the libguestfs-winsupport package. In RHEL ≥ 7.2, &quot;libguestfs-winsupport&quot; is part of the base RHEL distribution, but see the next question.</p> <h3>&quot;mount: unsupported filesystem type&quot; with NTFS in RHEL ≥ 7.2</h3>
<p>In RHEL 7.2 we were able to add &quot;libguestfs-winsupport&quot; to the base RHEL distribution, but we had to disable the ability to use it for opening and editing filesystems. It is only supported when used with <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1). If you try to use <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) or <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) or some other programs on an NTFS filesystem, you will see the error:</p>

<pre> mount: unsupported filesystem type
</pre>
<p>This is not a supported configuration, and it will not be made to work in RHEL. Don't bother to open a bug about it, as it will be immediately &quot;CLOSED -&gt; WONTFIX&quot;.</p>
<p>You may compile your own libguestfs removing this restriction, but that won't be endorsed or supported by Red Hat.</p> <h3>Cannot open or inspect RHEL 7 guests.</h3> <h3>Cannot open Linux guests which use XFS.</h3>
<p>RHEL 7 guests, and any other guests that use XFS, can be opened by libguestfs, but you have to install the &quot;libguestfs-xfs&quot; package.</p> <h2>USING LIBGUESTFS IN YOUR OWN PROGRAMS</h2> <h3>The API has hundreds of methods, where do I start?</h3>
<p>We recommend you start by reading the API overview: &quot;API OVERVIEW&quot; in <b>guestfs</b>(3).</p>
<p>Although the API overview covers the C API, it is still worth reading even if you are going to use another programming language, because the API is the same, just with simple logical changes to the names of the calls:</p>

<pre>                  C  guestfs_ln_sf (g, target, linkname);
             Python  g.ln_sf (target, linkname);
              OCaml  g#ln_sf target linkname;
               Perl  $g-&gt;ln_sf (target, linkname);
  Shell (guestfish)  ln-sf target linkname
                PHP  guestfs_ln_sf ($g, $target, $linkname);
</pre>
<p>Once you're familiar with the API overview, you should look at this list of starting points for other language bindings: &quot;USING LIBGUESTFS WITH OTHER PROGRAMMING LANGUAGES&quot; in <b>guestfs</b>(3).</p> <h3>Can I use libguestfs in my proprietary / closed source / commercial program?</h3>
<p>In general, yes. However this is not legal advice - read the license that comes with libguestfs, and if you have specific questions contact a lawyer.</p>
<p>In the source tree the license is in the file &quot;COPYING.LIB&quot; (LGPLv2+ for the library and bindings) and &quot;COPYING&quot; (GPLv2+ for the standalone programs).</p> <h2>DEBUGGING LIBGUESTFS</h2> <h3>Help, it’s not working!</h3>
<p>If no libguestfs program seems to work at all, run the program below and paste the <b>complete, unedited</b> output into an email to &quot;guestfs@lists.libguestfs.org&quot;:</p>

<pre> libguestfs-test-tool
</pre>
<p>If a particular operation fails, supply all the information in this checklist, in an email to &quot;libguestfs&quot; @ &quot;redhat.com&quot;:</p>
<dl> 
<dt>1.</dt> 
<dd>What are you trying to do?</dd> 
<dt>2.</dt> 
<dd>What exact command(s) did you run?</dd> 
<dt>3.</dt> 
<dd>What was the precise error or output of these commands?</dd> 
<dt>4.</dt> 
<dd>Enable debugging, run the commands again, and capture the <b>complete</b> output. <b>Do not edit the output.</b>  <pre> export LIBGUESTFS_DEBUG=1
 export LIBGUESTFS_TRACE=1
    </pre> </dd> 
<dt>5.</dt> 
<dd>Include the version of libguestfs, the operating system version, and how you installed libguestfs (eg. from source, &quot;yum install&quot;, etc.)</dd>
</dl> <h3>How do I debug when using any libguestfs program or tool (eg. virt-customize or virt-df)?</h3>
<p>There are two &quot;LIBGUESTFS_*&quot; environment variables you can set in order to get more information from libguestfs.</p>
<dl> 
<dt>&quot;LIBGUESTFS_TRACE&quot;</dt> 
<dd>Set this to 1 and libguestfs will print out each command / API call in a format which is similar to guestfish commands.</dd> 
<dt>&quot;LIBGUESTFS_DEBUG&quot;</dt> 
<dd>Set this to 1 in order to enable massive amounts of debug messages. If you think there is some problem inside the libguestfs appliance, then you should use this option.</dd>
</dl>
<p>To set these from the shell, do this before running the program:</p>

<pre> export LIBGUESTFS_TRACE=1
 export LIBGUESTFS_DEBUG=1
</pre>
<p>For csh/tcsh the equivalent commands would be:</p>

<pre> setenv LIBGUESTFS_TRACE 1
 setenv LIBGUESTFS_DEBUG 1
</pre>
<p>For further information, see: &quot;ENVIRONMENT VARIABLES&quot; in <b>guestfs</b>(3).</p> <h3>How do I debug when using guestfish?</h3>
<p>You can use the same environment variables above. Alternatively use the guestfish options -x (to trace commands) or -v (to get the full debug output), or both.</p>
<p>For further information, see: <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p> <h3>How do I debug when using the API?</h3>
<p>Call &quot;guestfs_set_trace&quot; in <b>guestfs</b>(3) to enable command traces, and/or &quot;guestfs_set_verbose&quot; in <b>guestfs</b>(3) to enable debug messages.</p>
<p>For best results, call these functions as early as possible, just after creating the guestfs handle if you can, and definitely before calling launch.</p> <h3>How do I capture debug output and put it into my logging system?</h3>
<p>Use the event API. For examples, see: &quot;SETTING CALLBACKS TO HANDLE EVENTS&quot; in <b>guestfs</b>(3) and the <i>examples/debug-logging.c</i> program in the libguestfs sources.</p> <h3>Digging deeper into the appliance boot process.</h3>
<p>Enable debugging and then read this documentation on the appliance boot process: <b><a href="/docs/linux/man/1-guestfs-internals/">guestfs-internals</a></b>(1).</p> <h3>libguestfs hangs or fails during run/launch.</h3>
<p>Enable debugging and look at the full output. If you cannot work out what is going on, file a bug report, including the <i>complete</i> output of <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1).</p> <h3>Debugging libvirt</h3>
<p>If you are using the libvirt backend, and libvirt is failing, then you can enable debugging by editing <i>/etc/libvirt/libvirtd.conf</i>.</p>
<p>If you are running as non-root, then you have to edit a different file. Create <i>~/.config/libvirt/libvirtd.conf</i> containing:</p>

<pre> log_level=1
 log_outputs=&quot;1:file:/tmp/libvirtd.log&quot;
</pre>
<p>Kill any session (non-root) libvirtd that is running, and next time you run the libguestfs command, you should see a large amount of useful debugging information from libvirtd in <i>/tmp/libvirtd.log</i></p> <h3>Broken kernel, or trying a different kernel.</h3>
<p>You can choose a different kernel for the appliance by setting some supermin environment variables:</p>

<pre> export SUPERMIN_KERNEL_VERSION=4.8.0-1.fc25.x86_64
 export SUPERMIN_KERNEL=/boot/vmlinuz-$SUPERMIN_KERNEL_VERSION
 export SUPERMIN_MODULES=/lib/modules/$SUPERMIN_KERNEL_VERSION
 rm -rf /var/tmp/.guestfs-*
 libguestfs-test-tool
</pre> <h3>Broken qemu, or trying a different qemu.</h3>
<p>You can choose a different qemu by setting the hypervisor environment variable:</p>

<pre> export LIBGUESTFS_HV=/path/to/qemu-system-x86_64
 libguestfs-test-tool
</pre> <h2>DESIGN/INTERNALS OF LIBGUESTFS</h2>
<p>See also <b><a href="/docs/linux/man/1-guestfs-internals/">guestfs-internals</a></b>(1).</p> <h3>Why don’t you do everything through the FUSE / filesystem interface?</h3>
<p>We offer a command called <b><a href="/docs/linux/man/1-guestmount/">guestmount</a></b>(1) which lets you mount guest filesystems on the host. This is implemented as a FUSE module. Why don't we just implement the whole of libguestfs using this mechanism, instead of having the large and rather complicated API?</p>
<p>The reasons are twofold. Firstly, libguestfs offers API calls for doing things like creating and deleting partitions and logical volumes, which don't fit into a filesystem model very easily. Or rather, you could fit them in: for example, creating a partition could be mapped to &quot;mkdir /fs/hda1&quot; but then you'd have to specify some method to choose the size of the partition (maybe &quot;echo 100M &gt; /fs/hda1/.size&quot;), and the partition type, start and end sectors etc., but once you've done that the filesystem-based API starts to look more complicated than the call-based API we currently have.</p>
<p>The second reason is for efficiency. FUSE itself is reasonably efficient, but it does make lots of small, independent calls into the FUSE module. In guestmount these have to be translated into messages to the libguestfs appliance which has a big overhead (in time and round trips). For example, reading a file in 64 KB chunks is inefficient because each chunk would turn into a single round trip. In the libguestfs API it is much more efficient to download an entire file or directory through one of the streaming calls like &quot;guestfs_download&quot; or &quot;guestfs_tar_out&quot;.</p> <h3>Why don’t you do everything through GVFS?</h3>
<p>The problems are similar to the problems with FUSE.</p>
<p>GVFS is a better abstraction than POSIX/FUSE. There is an FTP backend for GVFS, which is encouraging because FTP is conceptually similar to the libguestfs API. However the GVFS FTP backend makes multiple simultaneous connections in order to keep interactivity, which we can't easily do with libguestfs.</p> <h3>Why can I write to the disk, even though I added it read-only?</h3> <h3>Why does &quot;--ro&quot; appear to have no effect?</h3>
<p>When you add a disk read-only, libguestfs places a writable overlay on top of the underlying disk. Writes go into this overlay, and are discarded when the handle is closed (or &quot;guestfish&quot; etc. exits).</p>
<p>There are two reasons for doing it this way: Firstly read-only disks aren't possible in many cases (eg. IDE simply doesn't support them, so you couldn't have an IDE-emulated read-only disk, although this is not common in real libguestfs installations).</p>
<p>Secondly and more importantly, even if read-only disks were possible, you wouldn't want them. Mounting any filesystem that has a journal, even &quot;mount -o ro&quot;, causes writes to the filesystem because the journal has to be replayed and metadata updated. If the disk was truly read-only, you wouldn't be able to mount a dirty filesystem.</p>
<p>To make it usable, we create the overlay as a place to temporarily store these writes, and then we discard it afterwards. This ensures that the underlying disk is always untouched.</p>
<p>Note also that there is a regression test for this when building libguestfs (in &quot;tests/qemu&quot;). This is one reason why it’s important for packagers to run the test suite.</p> <h3>Does &quot;--ro&quot; make all disks read-only?</h3>
<p><i>No!</i> The &quot;--ro&quot; option only affects disks added on the command line, ie. using &quot;-a&quot; and &quot;-d&quot; options.</p>
<p>In guestfish, if you use the &quot;add&quot; command, then disk is added read-write (unless you specify the &quot;readonly:true&quot; flag explicitly with the command).</p> <h3>Can I use &quot;guestfish --ro&quot; as a way to backup my virtual machines?</h3>
<p>Usually this is <i>not</i> a good idea. The question is answered in more detail in this mailing list posting: https://www.redhat.com/archives/libguestfs/2010-August/msg00024.html</p>
<p>See also the next question.</p> <h3>Why can’t I run fsck on a live filesystem using &quot;guestfish --ro&quot;?</h3>
<p>This command will usually <i>not</i> work:</p>

<pre> guestfish --ro -a /dev/vg/my_root_fs run : fsck /dev/sda
</pre>
<p>The reason for this is that qemu creates a snapshot over the original filesystem, but it doesn't create a strict point-in-time snapshot. Blocks of data on the underlying filesystem are read by qemu at different times as the fsck operation progresses, with host writes in between. The result is that fsck sees massive corruption (imaginary, not real!) and fails.</p>
<p>What you have to do is to create a point-in-time snapshot. If it’s a logical volume, use an LVM2 snapshot. If the filesystem is located inside something like a btrfs/ZFS file, use a btrfs/ZFS snapshot, and then run the fsck on the snapshot. In practice you don't need to use libguestfs for this -- just run <i>/sbin/fsck</i> directly.</p>
<p>Creating point-in-time snapshots of host devices and files is outside the scope of libguestfs, although libguestfs can operate on them once they are created.</p> <h3>What’s the difference between guestfish and virt-rescue?</h3>
<p>A lot of people are confused by the two superficially similar tools we provide:</p>

<pre> $ guestfish --ro -a guest.img
 &gt;&lt;fs&gt; run
 &gt;&lt;fs&gt; fsck /dev/sda1
 $ virt-rescue --ro guest.img
 &gt;&lt;rescue&gt; /sbin/fsck /dev/sda1
</pre>
<p>And the related question which then arises is why you can’t type in full shell commands with all the --options in guestfish (but you can in <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1)).</p>
<p><b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) is a program providing structured access to the <b>guestfs</b>(3) API. It happens to be a nice interactive shell too, but its primary purpose is structured access from shell scripts. Think of it more like a language binding, like Python and other bindings, but for shell. The key differentiating factor of guestfish (and the libguestfs API in general) is the ability to automate changes.</p>
<p><b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1) is a free-for-all freeform way to boot the libguestfs appliance and make arbitrary changes to your VM. It’s not structured, you can't automate it, but for making quick ad-hoc fixes to your guests, it can be quite useful.</p>
<p>But, libguestfs also has a &quot;backdoor&quot; into the appliance allowing you to send arbitrary shell commands. It’s not as flexible as virt-rescue, because you can't interact with the shell commands, but here it is anyway:</p>

<pre> &gt;&lt;fs&gt; debug sh &quot;cmd arg1 arg2 ...&quot;
</pre>
<p>Note that you should <b>not</b> rely on this. It could be removed or changed in future. If your program needs some operation, please add it to the libguestfs API instead.</p> <h3>What’s the deal with &quot;guestfish -i&quot;?</h3> <h3>Why does virt-cat only work on a real VM image, but virt-df works on any disk image?</h3> <h3>What does &quot;no root device found in this operating system image&quot; mean?</h3>
<p>These questions are all related at a fundamental level which may not be immediately obvious.</p>
<p>At the <b>guestfs</b>(3) API level, a &quot;disk image&quot; is just a pile of partitions and filesystems.</p>
<p>In contrast, when the virtual machine boots, it mounts those filesystems into a consistent hierarchy such as:</p>

<pre> /          (/dev/sda2)
 │
 ├── /boot  (/dev/sda1)
 │
 ├── /home  (/dev/vg_external/Homes)
 │
 ├── /usr   (/dev/vg_os/lv_usr)
 │
 └── /var   (/dev/vg_os/lv_var)
</pre>
<p>(or drive letters on Windows).</p>
<p>The API first of all sees the disk image at the &quot;pile of filesystems&quot; level. But it also has a way to inspect the disk image to see if it contains an operating system, and how the disks are mounted when the operating system boots: &quot;INSPECTION&quot; in <b>guestfs</b>(3).</p>
<p>Users expect some tools (like <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1)) to work with VM paths:</p>

<pre> virt-cat fedora.img /var/log/messages
</pre>
<p>How does virt-cat know that <i>/var</i> is a separate partition? The trick is that virt-cat performs inspection on the disk image, and uses that to translate the path correctly.</p>
<p>Some tools (including <b><a href="/docs/linux/man/1-virt-cat/">virt-cat</a></b>(1), <b><a href="/docs/linux/man/1-virt-edit/">virt-edit</a></b>(1), <b><a href="/docs/linux/man/1-virt-ls/">virt-ls</a></b>(1)) use inspection to map VM paths. Other tools, such as <b><a href="/docs/linux/man/1-virt-df/">virt-df</a></b>(1) and <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1) operate entirely at the raw &quot;big pile of filesystems&quot; level of the libguestfs API, and don't use inspection.</p>
<p><b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1) is in an interesting middle ground. If you use the <i>-a</i> and <i>-m</i> command line options, then you have to tell guestfish exactly how to add disk images and where to mount partitions. This is the raw API level.</p>
<p>If you use the <i>-i</i> option, libguestfs performs inspection and mounts the filesystems for you.</p>
<p>The error &quot;no root device found in this operating system image&quot; is related to this. It means inspection was unable to locate an operating system within the disk image you gave it. You might see this from programs like virt-cat if you try to run them on something which is just a disk image, not a virtual machine disk image.</p> <h3>What do these &quot;debug*&quot; and &quot;internal-*&quot; functions do?</h3>
<p>There are some functions which are used for debugging and internal purposes which are <i>not</i> part of the stable API.</p>
<p>The &quot;debug*&quot; (or &quot;guestfs_debug*&quot;) functions, primarily &quot;guestfs_debug&quot; in <b>guestfs</b>(3) and a handful of others, are used for debugging libguestfs. Although they are not part of the stable API and thus may change or be removed at any time, some programs may want to call these while waiting for features to be added to libguestfs.</p>
<p>The &quot;internal-*&quot; (or &quot;guestfs_internal_*&quot;) functions are purely to be used by libguestfs itself. There is no reason for programs to call them, and programs should not try to use them. Using them will often cause bad things to happen, as well as not being part of the documented stable API.</p> <h2>DEVELOPERS</h2> <h3>Where do I send patches?</h3>
<p>Please send patches to the libguestfs mailing list https://lists.libguestfs.org. You don't have to be subscribed, but there will be a delay until your posting is manually approved.</p>
<p><b>Please don’t use github pull requests - they will be ignored</b>. The reasons are (a) we want to discuss and dissect patches on the mailing list, and (b) github pull requests turn into merge commits but we prefer to have a linear history.</p> <h3>How do I propose a feature?</h3>
<p>Large new features that you intend to contribute should be discussed on the mailing list first (https://lists.libguestfs.org). This avoids disappointment and wasted work if we don't think the feature would fit into the libguestfs project.</p>
<p>If you want to suggest a useful feature but don’t want to write the code, you can file a bug (see &quot;GETTING HELP AND REPORTING BUGS&quot;) with &quot;RFE: &quot; at the beginning of the Summary line.</p> <h3>Who can commit to libguestfs git?</h3>
<p>About 5 people have commit access to github. Patches should be posted on the list first and ACKed. The policy for ACKing and pushing patches is outlined here:</p>
<p>https://www.redhat.com/archives/libguestfs/2012-January/msg00023.html</p> <h3>Can I fork libguestfs?</h3>
<p>Of course you can. Git makes it easy to fork libguestfs. Github makes it even easier. It’s nice if you tell us on the mailing list about forks and the reasons for them.</p> <h2>MISCELLANEOUS QUESTIONS</h2> <h3>Can I monitor the live disk activity of a virtual machine using libguestfs?</h3>
<p>A common request is to be able to use libguestfs to monitor the live disk activity of a guest, for example, to get notified every time a guest creates a new file. Libguestfs does <i>not</i> work in the way some people imagine, as you can see from this diagram:</p>

<pre>            ┌─────────────────────────────────────┐
            │ monitoring program using libguestfs │
            └─────────────────────────────────────┘
                             ↓
 ┌───────────┐    ┌──────────────────────┐
 │ live VM   │    │ libguestfs appliance │
 ├───────────┤    ├──────────────────────┤
 │ kernel (1)│    │ appliance kernel (2) │
 └───────────┘    └──────────────────────┘
      ↓                      ↓ (r/o connection)
      ┌──────────────────────┐
      |      disk image      |
      └──────────────────────┘
</pre>
<p>This scenario is safe (as long as you set the &quot;readonly&quot; flag when adding the drive). However the libguestfs appliance kernel (2) does not see all the changes made to the disk image, for two reasons:</p>
<dl> 
<dt>i.</dt> 
<dd>The VM kernel (1) can cache data in memory, so it doesn't appear in the disk image.</dd> 
<dt>ii.</dt> 
<dd>The libguestfs appliance kernel (2) doesn't expect that the disk image is changing underneath it, so its own cache is not magically updated even when the VM kernel (1) does update the disk image.</dd>
</dl>
<p>The only supported solution is to restart the entire libguestfs appliance whenever you want to look at changes in the disk image. At the API level that corresponds to calling &quot;guestfs_shutdown&quot; followed by &quot;guestfs_launch&quot;, which is a heavyweight operation (see also <b>guestfs-performance</b>(3)).</p>
<p>There are some unsupported hacks you can try if relaunching the appliance is really too costly:</p>
<ul> <li>Call &quot;guestfs_drop_caches (g, 3)&quot;. This causes all cached data help by the libguestfs appliance kernel (2) to be discarded, so it goes back to the disk image. <p>However this on its own is not sufficient, because qemu also caches some data. You will also need to patch libguestfs to (re-)enable the &quot;cache=none&quot; mode. See: https://rwmj.wordpress.com/2013/09/02/new-in-libguestfs-allow-cache-mode-to-be-selected/</p> </li> <li>Use a tool like virt-bmap instead.</li> <li>Run an agent inside the guest.</li>
</ul>
<p>Nothing helps if the guest is making more fundamental changes (eg. deleting filesystems). For those kinds of things you must relaunch the appliance.</p>
<p>(Note there is a third problem that you need to use consistent snapshots to really examine live disk images, but that’s a general problem with using libguestfs against any live disk image.)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b>guestfs</b>(3), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones (&quot;rjones at redhat dot com&quot;)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
