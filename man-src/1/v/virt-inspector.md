---

title: "virt-inspector(1)"
name: "virt-inspector"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-inspector/"
description: "virt-inspector – Display operating system version and other information about a virtual machine"
---

<p>virt-inspector – Display operating system version and other information about a virtual machine</p> <h2>SYNOPSIS</h2>
<pre><code> virt-inspector [--options] -d domname
 virt-inspector [--options] -a disk.img [-a disk.img ...]</code></pre><p>Old-style:</p><pre><code> virt-inspector domname
 virt-inspector disk.img [disk.img ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>virt-inspector</b> examines a virtual machine or disk image and tries to determine the version of the operating system and other information about the virtual machine.</p>
<p>Virt-inspector produces XML output for feeding into other programs.</p>
<p>In the normal usage, use &quot;virt-inspector -d domname&quot; where &quot;domname&quot; is the libvirt domain (see: &quot;virsh list --all&quot;).</p>
<p>You can also run virt-inspector directly on disk images from a single virtual machine. Use &quot;virt-inspector -a disk.img&quot;. In rare cases a domain has several block devices, in which case you should list several <i>-a</i> options one after another, with the first corresponding to the guest’s <i>/dev/sda</i>, the second to the guest’s <i>/dev/sdb</i> and so on.</p>
<p>You can also run virt-inspector on install disks, live CDs, bootable USB keys and similar.</p>
<p>Virt-inspector can only inspect and report upon <i>one domain at a</i> <i>time</i>. To inspect several virtual machines, you have to run virt-inspector several times (for example, from a shell script for-loop).</p>
<p>Because virt-inspector needs direct access to guest images, it won’t normally work over remote libvirt connections.</p>
<p>All of the information available from virt-inspector is also available through the core libguestfs inspection API (see &quot;INSPECTION&quot; in <b>guestfs</b>(3)). The same information can also be fetched using guestfish or via libguestfs bindings in many programming languages (see &quot;GETTING INSPECTION DATA FROM THE LIBGUESTFS API&quot;).</p>
<p>Additional information about bootloader, kernel and drivers inside a guest can be found using <b>virt-drivers</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief help.</dd> 
<dt><b>-a</b> file</dt> 
 
<dt><b>--add</b> file</dt> 
<dd>Add <i>file</i> which should be a disk image from a virtual machine. If the virtual machine has multiple block devices, you must supply all of them with separate <i>-a</i> options. <p>The format of the disk image is auto-detected. To override this and force a particular format use the <i>--format=..</i> option.</p> </dd> 
<dt><b>-a</b> URI</dt> 
 
<dt><b>--add</b> URI</dt> 
<dd>Add a remote disk. See &quot;ADDING REMOTE STORAGE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd> 
<dt><b>--blocksize=512</b></dt> 
 
<dt><b>--blocksize=4096</b></dt> 
 
<dt><b>--blocksize</b></dt> 
<dd>This parameter sets the sector size of the disk image. It affects all explicitly added subsequent disks after this parameter. Using <i>--blocksize</i> with no argument switches the disk sector size to the default value which is usually 512 bytes. See also &quot;guestfs_add_drive_opts&quot; in <b>guestfs</b>(3).</dd> 
<dt><b>-c</b> URI</dt> 
 
<dt><b>--connect</b> URI</dt> 
<dd>If using libvirt, connect to the given <i>URI</i>. If omitted, then we connect to the default libvirt hypervisor. <p>Libvirt is only used if you specify a &quot;domname&quot; on the command line. If you specify guest block devices directly (<i>-a</i>), then libvirt is not used at all.</p> </dd> 
<dt><b>-d</b> guest</dt> 
 
<dt><b>--domain</b> guest</dt> 
<dd>Add all the disks from the named libvirt guest. Domain UUIDs can be used instead of names.</dd> 
<dt><b>--echo-keys</b></dt> 
<dd>When prompting for keys and passphrases, virt-inspector normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing.</dd> 
<dt><b>--format=raw|qcow2|..</b></dt> 
 
<dt><b>--format</b></dt> 
<dd>Specify the format of disk images given on the command line. If this is omitted then the format is autodetected from the content of the disk image. <p>If disk images are requested from libvirt, then this program asks libvirt for this information. In this case, the value of the format parameter is ignored.</p> <p>If working with untrusted raw-format guest disk images, you should ensure the format is always specified.</p> </dd> 
<dt><b>--key</b> SELECTOR</dt> 
<dd>Specify a key for LUKS, to automatically open a LUKS device when using the inspection.</dd>
</dl> <dl> 
<dt><b>--key</b> NAME<b>:key:</b>KEY_STRING</dt> 
 
<dt><b>--key</b> UUID<b>:key:</b>KEY_STRING</dt> 
 
<dt><b>--key</b> <b>all:key:</b>KEY_STRING</dt> 
<dd>&quot;NAME&quot; is the libguestfs device name (eg. &quot;/dev/sda1&quot;). &quot;UUID&quot; is the device UUID. &quot;all&quot; means try the key against any encrypted device. <p>Use the specified &quot;KEY_STRING&quot; as passphrase.</p> </dd> 
<dt><b>--key</b> NAME<b>:file:</b>FILENAME</dt> 
 
<dt><b>--key</b> UUID<b>:file:</b>FILENAME</dt> 
 
<dt><b>--key</b> <b>all:file:</b>FILENAME</dt> 
<dd>Read the passphrase from <i>FILENAME</i>.</dd> 
<dt><b>--key</b> NAME<b>:clevis</b></dt> 
 
<dt><b>--key</b> UUID<b>:clevis</b></dt> 
 
<dt><b>--key</b> <b>all:clevis</b></dt> 
<dd>Attempt passphrase-less unlocking for the device with Clevis, over the network. Please refer to &quot;ENCRYPTED DISKS&quot; in <b>guestfs</b>(3) for more information on network-bound disk encryption (NBDE). <p>Note that if any such option is present on the command line, QEMU user networking will be automatically enabled for the libguestfs appliance.</p> </dd>
</dl> 
<dl> 
<dt><b>--keys-from-stdin</b></dt> 
<dd>Read key or passphrase parameters from stdin. The default is to try to read passphrases from the user by opening <i>/dev/tty</i>. <p>If there are multiple encrypted devices then you may need to supply multiple keys on stdin, one per line.</p> </dd> 
<dt><b>--no-applications</b></dt> 
<dd>By default the output of virt-inspector includes the list of all the applications installed in the guest, if available. <p>Specify this option to disable this part of the resulting XML.</p> </dd> 
<dt><b>--no-icon</b></dt> 
<dd>By default the output of virt-inspector includes the icon of the guest, if available (see &quot;icon&quot;). <p>Specify this option to disable this part of the resulting XML.</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages for debugging.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd> 
<dt><b>--xpath</b> query</dt> 
<dd>Perform an XPath query on the XML on stdin, and print the result on stdout. In this mode virt-inspector simply runs an XPath query; all other inspection functions are disabled. See &quot;XPATH QUERIES&quot; below for some examples.</dd>
</dl> <h2>OLD-STYLE COMMAND LINE ARGUMENTS</h2>
<p>Previous versions of virt-inspector allowed you to write either:</p>

<pre> virt-inspector disk.img [disk.img ...]
</pre>
<p>or</p>

<pre> virt-inspector guestname
</pre>
<p>whereas in this version you should use <i>-a</i> or <i>-d</i> respectively to avoid the confusing case where a disk image might have the same name as a guest.</p>
<p>For compatibility the old style is still supported.</p> <h2>XML FORMAT</h2>
<p>The virt-inspector XML is described precisely in a RELAX NG schema file <i>virt-inspector.rng</i> which is supplied with libguestfs. This section is just an overview.</p>
<p>The top-level element is &lt;operatingsystems&gt;, and it contains one or more &lt;operatingsystem&gt; elements. You would only see more than one &lt;operatingsystem&gt; element if the virtual machine is multi-boot, which is vanishingly rare in real world VMs.</p> <h3>&lt;operatingsystem&gt;</h3>
<p>In the &lt;operatingsystem&gt; tag are various optional fields that describe the operating system, its architecture, the descriptive &quot;product name&quot; string, the type of OS and so on, as in this example:</p>

<pre> &lt;operatingsystems&gt;
   &lt;operatingsystem&gt;
     &lt;root&gt;/dev/sda2&lt;/root&gt;
     &lt;name&gt;windows&lt;/name&gt;
     &lt;arch&gt;i386&lt;/arch&gt;
     &lt;distro&gt;windows&lt;/distro&gt;
     &lt;product_name&gt;Windows 7 Enterprise&lt;/product_name&gt;
     &lt;product_variant&gt;Client&lt;/product_variant&gt;
     &lt;major_version&gt;6&lt;/major_version&gt;
     &lt;minor_version&gt;1&lt;/minor_version&gt;
     &lt;windows_systemroot&gt;/Windows&lt;/windows_systemroot&gt;
</pre>
<p>In brief, &lt;name&gt; is the class of operating system (something like &quot;linux&quot; or &quot;windows&quot;), &lt;distro&gt; is the distribution (eg. &quot;fedora&quot; but many other distros are recognized) and &lt;arch&gt; is the guest architecture. The other fields are fairly self-explanatory, but because these fields are taken directly from the libguestfs inspection API you can find precise information from &quot;INSPECTION&quot; in <b>guestfs</b>(3).</p>
<p>The &lt;root&gt; element is the root filesystem device, but from the point of view of libguestfs (block devices may have completely different names inside the VM itself).</p> <h3>&lt;mountpoints&gt;</h3>
<p>Un*x-like guests typically have multiple filesystems which are mounted at various mountpoints, and these are described in the &lt;mountpoints&gt; element which looks like this:</p>

<pre> &lt;operatingsystems&gt;
   &lt;operatingsystem&gt;
     ...
     &lt;mountpoints&gt;
       &lt;mountpoint dev=&quot;/dev/vg_f13x64/lv_root&quot;&gt;/&lt;/mountpoint&gt;
       &lt;mountpoint dev=&quot;/dev/sda1&quot;&gt;/boot&lt;/mountpoint&gt;
     &lt;/mountpoints&gt;
</pre>
<p>As with &lt;root&gt;, devices are from the point of view of libguestfs, and may have completely different names inside the guest. Only mountable filesystems appear in this list, not things like swap devices.</p> <h3>&lt;filesystems&gt;</h3>
<p>&lt;filesystems&gt; is like &lt;mountpoints&gt; but covers <i>all</i> filesystems belonging to the guest, including swap and empty partitions. (In the rare case of a multi-boot guest, it covers filesystems belonging to this OS or shared with this OS and other OSes).</p>
<p>You might see something like this:</p>

<pre> &lt;operatingsystems&gt;
   &lt;operatingsystem&gt;
     ...
     &lt;filesystems&gt;
       &lt;filesystem dev=&quot;/dev/vg_f13x64/lv_root&quot;&gt;
         &lt;type&gt;ext4&lt;/type&gt;
         &lt;label&gt;Fedora-13-x86_64&lt;/label&gt;
         &lt;uuid&gt;e6a4db1e-15c2-477b-ac2a-699181c396aa&lt;/uuid&gt;
       &lt;/filesystem&gt;
</pre>
<p>The optional elements within &lt;filesystem&gt; are the filesystem type, the label, and the UUID.</p> <h3>&lt;applications&gt;</h3>
<p>The related elements &lt;package_format&gt;, &lt;package_management&gt; and &lt;applications&gt; describe applications installed in the virtual machine.</p>
<p>&lt;package_format&gt;, if present, describes the packaging system used. Typical values would be &quot;rpm&quot; and &quot;deb&quot;.</p>
<p>&lt;package_management&gt;, if present, describes the package manager. Typical values include &quot;yum&quot;, &quot;up2date&quot; and &quot;apt&quot;</p>
<p>&lt;applications&gt; lists the packages or applications installed.</p>

<pre> &lt;operatingsystems&gt;
   &lt;operatingsystem&gt;
     ...
     &lt;applications&gt;
       &lt;application&gt;
         &lt;name&gt;coreutils&lt;/name&gt;
         &lt;version&gt;8.5&lt;/version&gt;
         &lt;release&gt;1&lt;/release&gt;
       &lt;/application&gt;
</pre>
<p>The version and release fields may not be available for some types guests. Other fields are possible, see &quot;guestfs_inspect_list_applications&quot; in <b>guestfs</b>(3).</p> <h3>&lt;drive_mappings&gt;</h3>
<p>For operating systems like Windows which use drive letters, virt-inspector is able to find out how drive letters map to filesystems.</p>

<pre> &lt;operatingsystems&gt;
   &lt;operatingsystem&gt;
     ...
     &lt;drive_mappings&gt;
       &lt;drive_mapping name=&quot;C&quot;&gt;/dev/sda2&lt;/drive_mapping&gt;
       &lt;drive_mapping name=&quot;E&quot;&gt;/dev/sdb1&lt;/drive_mapping&gt;
     &lt;/drive_mappings&gt;
</pre>
<p>In the example above, drive C maps to the filesystem on the second partition on the first disk, and drive E maps to the filesystem on the first partition on the second disk.</p>
<p>Note that this only covers permanent local filesystem mappings, not things like network shares. Furthermore NTFS volume mount points may not be listed here.</p> <h3>&lt;icon&gt;</h3>
<p>Virt-inspector is sometimes able to extract an icon or logo for the guest. The icon is returned as base64-encoded PNG data. Note that the icon can be very large and high quality.</p>

<pre> &lt;operatingsystems&gt;
   &lt;operatingsystem&gt;
     ...
     &lt;icon&gt;
       iVBORw0KGgoAAAANSUhEUgAAAGAAAABg[.......]
       [... many lines of base64 data ...]
     &lt;/icon&gt;
</pre>
<p>To display the icon, you have to extract it and convert the base64 data back to a binary file. Use an XPath query or simply an editor to extract the data, then use the coreutils <b><a href="/docs/linux/man/1-base64/">base64</a></b>(1) program to do the conversion back to a PNG file:</p>

<pre> base64 -i -d &lt; icon.data &gt; icon.png
</pre> <h2>XPATH QUERIES</h2>
<p>Virt-inspector includes built in support for running XPath queries. The reason for including XPath support directly in virt-inspector is simply that there are no good and widely available command line programs that can do XPath queries. The only good one is <b><a href="/docs/linux/man/1-xmlstarlet/">xmlstarlet</a></b>(1) and that is not available on Red Hat Enterprise Linux.</p>
<p>To perform an XPath query, use the <i>--xpath</i> option. Note that in this mode, virt-inspector simply reads XML from stdin and outputs the query result on stdout. All other inspection features are disabled in this mode.</p>
<p>For example:</p>

<pre> $ virt-inspector -d Guest | virt-inspector --xpath '//filesystems'
 &lt;filesystems&gt;
      &lt;filesystem dev=&quot;/dev/vg_f13x64/lv_root&quot;&gt;
        &lt;type&gt;ext4&lt;/type&gt;
 [...]
 $ virt-inspector -d Guest | \
     virt-inspector --xpath &quot;string(//filesystem[@dev='/dev/sda1']/type)&quot;
 ext4
 $ virt-inspector -d Guest | \
     virt-inspector --xpath 'string(//icon)' | base64 -i -d | display -
 [displays the guest icon, if there is one]
</pre> <h2>GETTING INSPECTION DATA FROM THE LIBGUESTFS API</h2>
<p>In early versions of libguestfs, virt-inspector was a large Perl script that contained many heuristics for inspecting guests. This had several problems: in order to do inspection from other tools (like guestfish) we had to call out to this Perl script; and it privileged Perl over other languages that libguestfs supports.</p>
<p>By libguestfs 1.8 we had rewritten the Perl code in C, and incorporated it all into the core libguestfs API (<b>guestfs</b>(3)). Now virt-inspector is simply a thin C program over the core C API. All of the inspection information is available from all programming languages that libguestfs supports, and from guestfish.</p>
<p>For a description of the C inspection API, read &quot;INSPECTION&quot; in <b>guestfs</b>(3).</p>
<p>For example code using the C inspection API, look for <i>inspect-vm.c</i> which ships with libguestfs.</p>
<p><i>inspect-vm.c</i> has also been translated into other languages. For example, <i>inspect_vm.pl</i> is the Perl translation, and there are other translations for OCaml, Python, etc. See &quot;USING LIBGUESTFS WITH OTHER PROGRAMMING LANGUAGES&quot; in <b>guestfs</b>(3) for a list of man pages which contain this example code.</p> <h3>GETTING INSPECTION DATA FROM GUESTFISH</h3>
<p>If you use the guestfish <i>-i</i> option, then the main C inspection API &quot;guestfs_inspect_os&quot; in <b>guestfs</b>(3) is called. This is equivalent to the guestfish command &quot;inspect-os&quot;. You can also call this guestfish command by hand.</p>
<p>&quot;inspect-os&quot; performs inspection on the current disk image, returning the list of operating systems found. Each OS is represented by its root filesystem device. In the majority of cases, this command prints nothing (no OSes found), or a single root device, but beware that it can print multiple lines if there are multiple OSes or if there is an install CD attached to the guest.</p>

<pre> $ guestfish --ro -a F15x32.img
 &gt;&lt;fs&gt; run
 &gt;&lt;fs&gt; inspect-os
 /dev/vg_f15x32/lv_root
</pre>
<p>Using the root device, you can fetch further information about the guest:</p>

<pre> &gt;&lt;fs&gt; inspect-get-type /dev/vg_f15x32/lv_root
 linux
 &gt;&lt;fs&gt; inspect-get-distro /dev/vg_f15x32/lv_root
 fedora
 &gt;&lt;fs&gt; inspect-get-major-version /dev/vg_f15x32/lv_root
 15
 &gt;&lt;fs&gt; inspect-get-product-name /dev/vg_f15x32/lv_root
 Fedora release 15 (Lovelock)
</pre>
<p>Limitations of guestfish make it hard to assign the root device to a variable (since guestfish doesn't have variables), so if you want to do this reproducibly you are better off writing a script using one of the other languages that the libguestfs API supports.</p>
<p>To list applications, you have to first mount up the disks:</p>

<pre> &gt;&lt;fs&gt; inspect-get-mountpoints /dev/vg_f15x32/lv_root
 /: /dev/vg_f15x32/lv_root
 /boot: /dev/vda1
 &gt;&lt;fs&gt; mount-ro /dev/vg_f15x32/lv_root /
 &gt;&lt;fs&gt; mount-ro /dev/vda1 /boot
</pre>
<p>and then call the inspect-list-applications API:</p>

<pre> &gt;&lt;fs&gt; inspect-list-applications /dev/vg_f15x32/lv_root | head -28
 [0] = {
   app_name: ConsoleKit
   app_display_name:
   app_epoch: 0
   app_version: 0.4.5
   app_release: 1.fc15
   app_install_path:
   app_trans_path:
   app_publisher:
   app_url:
   app_source_package:
   app_summary:
   app_description:
 }
 [1] = {
   app_name: ConsoleKit-libs
   app_display_name:
   app_epoch: 0
   app_version: 0.4.5
   app_release: 1.fc15
   app_install_path:
   app_trans_path:
   app_publisher:
   app_url:
   app_source_package:
   app_summary:
   app_description:
 }
</pre>
<p>To display an icon for the guest, note that filesystems must also be mounted as above. You can then do:</p>

<pre> &gt;&lt;fs&gt; inspect-get-icon /dev/vg_f15x32/lv_root | display -
</pre> <h2>OLD VERSIONS OF VIRT-INSPECTOR</h2>
<p>As described above, early versions of libguestfs shipped with a different virt-inspector program written in Perl (the current version is written in C). The XML output of the Perl virt-inspector was different and it could also output in other formats like text.</p>
<p>The old virt-inspector is no longer supported or shipped with libguestfs.</p>
<p>To confuse matters further, in Red Hat Enterprise Linux 6 we ship two versions of virt-inspector with different names:</p>

<pre> virt-inspector     Old Perl version.
 virt-inspector2    New C version.
</pre> <h2>EXIT STATUS</h2>
<p>This program returns 0 if successful, or non-zero if there was an error.</p> <h2>SEE ALSO</h2>
<p><b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), http://www.w3.org/TR/xpath/, <b><a href="/docs/linux/man/1-base64/">base64</a></b>(1), <b><a href="/docs/linux/man/1-xmlstarlet/">xmlstarlet</a></b>(1), <b>virt-drivers</b>(1), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<ul> <li>Richard W.M. Jones http://people.redhat.com/~rjones/</li> <li>Matthew Booth mbooth@redhat.com</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
