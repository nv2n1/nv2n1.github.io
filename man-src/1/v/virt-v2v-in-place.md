---
title: "virt-v2v-in-place(1)"
name: "virt-v2v-in-place"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-v2v-in-place/"
description: "virt-v2v-in-place – Convert a guest to use KVM in-place"
---

<p>virt-v2v-in-place – Convert a guest to use KVM in-place</p> <h2>SYNOPSIS</h2>
<pre><code> virt-v2v-in-place -i disk [other -i* options]
                   [virt-customize options]
                   filename
                   [-O output.xml]
 virt-v2v-in-place -i libvirt|libvirtxml [other -i* options]
                   [virt-customize options]
                   guest
                   [-O output.xml]</code></pre><h2>DESCRIPTION</h2>
<p>Virt-v2v-in-place converts a single guest from a foreign hypervisor to run on KVM. It does this conversion in place, modifying the original disk.</p>
<p>This manual page only documents the differences between this tool and virt-v2v. You should read <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) first.</p> <h3>Selecting the input disk</h3>
<p>You normally run virt-v2v with one or more <i>-i*</i> options controlling the input mode. Virt-v2v-in-place can only convert guests stored in local files.</p>
<p>This command will do an in-place conversion of <i>filename.img</i>:</p>

<pre> virt-v2v-in-place -i disk filename.img
</pre>
<p>If the guest has been copied to local libvirt then:</p>

<pre> virt-v2v-in-place -i libvirt guest
</pre> <h3>Output XML</h3>
<p>Optionally use the <i>-O</i> option to write post-conversion metadata about the guest to an XML file. This is in the same format as <b>virt-v2v-inspector</b>(1). This can be used, for example, to find out what operating system and firmware was found inside the guest during conversion.</p> <h3>Exit code</h3>
<p>If virt-v2v-in-place fails it will return a non-zero (error) exit code. In this case, the disk image will be in an <b>unknown, possibly</b> <b>corrupted state</b>.</p>
<p>If the image contains important information you should ensure you have a backup before trying a virt-v2v-in-place conversion. And you should check the exit code is zero before using the disk image after a conversion.</p>  <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>-b</b> ...</dt> 
 
<dt><b>--bridge</b> ...</dt> 
<dd>See <i>--network</i> below.</dd> 
<dt><b>--block-driver</b> <b>virtio-blk</b></dt> 
 
<dt><b>--block-driver</b> <b>virtio-scsi</b></dt> 
<dd>When choosing a block driver for Windows guests, prefer &quot;virtio-blk&quot; or &quot;virtio-scsi&quot;. The default is &quot;virtio-blk&quot;. <p>Note this has no effect for Linux guests at the moment. That may be added in future.</p> </dd> 
<dt><b>--colors</b></dt> 
 
<dt><b>--colours</b></dt> 
<dd>Use ANSI colour sequences to colourize messages. This is the default when the output is a tty. If the output of the program is redirected to a file, ANSI colour sequences are disabled unless you use this option.</dd> 
<dt><b>--echo-keys</b></dt> 
<dd>When prompting for keys and passphrases, virt-v2v normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing. <p>Note this options only applies to keys and passphrases for encrypted devices and partitions, not for passwords used to connect to remote servers.</p> </dd> 
<dt><b>-i</b> <b>disk</b></dt> 
<dd>Set the input method to <i>disk</i>. <p>In this mode you can read a virtual machine disk image with no metadata. virt-v2v tries to guess the best default metadata. This is usually adequate but you can get finer control (eg. of memory and vCPUs) by using <i>-i libvirtxml</i> instead. Only guests that use a single disk can be imported this way.</p> </dd> 
<dt><b>-i</b> <b>libvirt</b></dt> 
<dd>Set the input method to <i>libvirt</i>. This is the default. <p>In this mode you have to specify a libvirt guest name or UUID on the command line. You may also specify a libvirt connection URI (see <i>-ic</i>).</p> </dd> 
<dt><b>-i</b> <b>libvirtxml</b></dt> 
<dd>Set the input method to <i>libvirtxml</i>. <p>In this mode you have to pass a libvirt XML file on the command line. This file is read in order to get metadata about the source guest (such as its name, amount of memory), and also to locate the input disks. See &quot;Minimal XML for -i libvirtxml option&quot; below.</p> </dd> 
<dt><b>-i</b> <b>local</b></dt> 
<dd>This is the same as <i>-i disk</i>.</dd> 
<dt><b>-ic</b> libvirtURI</dt> 
<dd>Specify a libvirt connection URI to use when reading the guest. This is only used when <i>-i libvirt</i>. <p>Only local libvirt connections to locally stored disks can be used.</p> </dd> 
<dt><b>-if</b> format</dt> 
<dd>For <i>-i disk</i> only, this specifies the format of the input disk image. For other input methods you should specify the input format in the metadata.</dd> 
<dt><b>-io</b> OPTION=VALUE</dt> 
<dd>Set input option(s) related to the current input mode or transport. To display short help on what options are available you can use:  <pre> virt-v2v-in-place -it disk -io &quot;?&quot;
    </pre> </dd> 
<dt><b>-ip</b> filename</dt> 
<dd>Supply a file containing a password to be used when connecting to the source. If this is omitted then the input hypervisor may ask for the password interactively. Note the file should contain the whole password, <b>without any trailing newline</b>, and for security the file should have mode 0600 so that others cannot read it.</dd> 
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
<dd>Read key or passphrase parameters from stdin. The default is to try to read passphrases from the user by opening <i>/dev/tty</i>. <p>If there are multiple encrypted devices then you may need to supply multiple keys on stdin, one per line.</p> <p>Note <i>--keys-from-stdin</i> only applies to keys and passphrases for encrypted devices and partitions, not for passwords used to connect to remote servers.</p> </dd> 
<dt><b>--mac</b> aa:bb:cc:dd:ee:ff<b>:network:</b>out</dt> 
 
<dt><b>--mac</b> aa:bb:cc:dd:ee:ff<b>:bridge:</b>out</dt> 
<dd>Map source NIC MAC address to a network or bridge. <p>See &quot;Networks and bridges&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> </dd> 
<dt><b>--mac</b> aa:bb:cc:dd:ee:ff<b>:ip:</b>ipaddr[,gw[,len[,ns,ns,...]]]</dt> 
<dd>Force a particular interface (controlled by its MAC address) to have a static IP address after boot. <p>The fields in the parameter are: &quot;ipaddr&quot; is the IP address. &quot;gw&quot; is the optional gateway IP address. &quot;len&quot; is the subnet mask length (an integer). The final parameters are zero or more nameserver IP addresses.</p> <p>This option can be supplied zero or more times.</p> <p>You only need to use this option for certain broken guests such as Windows which are unable to preserve MAC to static IP address mappings automatically. You don't need to use it if Windows is using DHCP. It is currently ignored for Linux guests since they do not have this problem.</p> </dd> 
<dt><b>--machine-readable</b></dt> 
 
<dt><b>--machine-readable</b>=format</dt> 
<dd>This option is used to make the output more machine friendly when being parsed by other programs. See &quot;Machine readable output&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</dd> 
<dt><b>-m</b> MB</dt> 
 
<dt><b>--memsize</b> MB</dt> 
<dd>Change the amount of memory allocated when doing the conversion. Virt-v2v-in-place will usually choose a suitable default. Increase this if you see that the conversion step is running out of memory.</dd> 
<dt><b>-n</b> in:out</dt> 
 
<dt><b>-n</b> out</dt> 
 
<dt><b>--network</b> in:out</dt> 
 
<dt><b>--network</b> out</dt> 
 
<dt><b>-b</b> in:out</dt> 
 
<dt><b>-b</b> out</dt> 
 
<dt><b>--bridge</b> in:out</dt> 
 
<dt><b>--bridge</b> out</dt> 
<dd>Map network (or bridge) called &quot;in&quot; to network (or bridge) called &quot;out&quot;. If no &quot;in:&quot; prefix is given, all other networks (or bridges) are mapped to &quot;out&quot;. <p>See &quot;Networks and bridges&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> </dd> 
<dt><b>-O</b> output.xml</dt> 
 
<dt><b>-O -</b></dt> 
<dd>If this option is present, write post-conversion metadata about the guest to the named XML file, or to stdout if <i>-O -</i> is used. This is in the same format as <b>virt-v2v-inspector</b>(1).</dd> 
<dt><b>--print-source</b></dt> 
<dd>Print information about the source guest and stop. This option is useful when you are setting up network and bridge maps. See &quot;Networks and bridges&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>This disables progress bars and other unnecessary output.</dd> 
<dt><b>--root</b> ...</dt> 
<dd>Choose the root filesystem to be converted. See the documentation of this option in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</dd> 
<dt><b>--smp</b> N</dt> 
<dd>Change the number of virtual CPUs used when doing the conversion. Virt-v2v-in-place will usually choose a suitable default. <p>Increasing this beyond 8 may improve conversion performance, if your host has sufficient physical CPUs. You may also need to increase the memory size (<i>--memsize</i> option).</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages for debugging.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>--wrap</b></dt> 
<dd>Wrap error, warning, and informative messages. This is the default when the output is a tty. If the output of the program is redirected to a file, wrapping is disabled unless you use this option.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd>
</dl> <h3>Minimal XML for -i libvirtxml option</h3>
<p>When using the <i>-i libvirtxml</i> option, you have to supply some libvirt XML. Writing this from scratch is hard, so the template below is helpful.</p>
<p><b>Note this should only be used for testing and/or where you know what</b> <b>you're doing!</b> If you have libvirt metadata for the guest, always use that instead.</p>

<pre> &lt;domain type='kvm'&gt;
   &lt;name&gt; NAME &lt;/name&gt;
   &lt;memory&gt;1048576&lt;/memory&gt;
   &lt;vcpu&gt;2&lt;/vcpu&gt;
   &lt;os&gt;
     &lt;type&gt;hvm&lt;/type&gt;
     &lt;boot dev='hd'/&gt;
   &lt;/os&gt;
   &lt;features&gt;
     &lt;acpi/&gt;
     &lt;apic/&gt;
     &lt;pae/&gt;
   &lt;/features&gt;
   &lt;devices&gt;
     &lt;disk type='file' device='disk'&gt;
       &lt;driver name='qemu' type='raw'/&gt;
       &lt;source file='/path/to/disk/image'/&gt;
       &lt;target dev='hda' bus='ide'/&gt;
       &lt;checksum method='sha256' fail='error'&gt;123123...&lt;/checksum&gt;
     &lt;/disk&gt;
     &lt;interface type='network'&gt;
       &lt;mac address='52:54:00:01:02:03'/&gt;
       &lt;source network='default'/&gt;
       &lt;model type='rtl8139'/&gt;
     &lt;/interface&gt;
   &lt;/devices&gt;
 &lt;/domain&gt;
</pre> <h3>Disk checksum</h3>
<p>The optional &lt;checksum&gt; field specifies the expected hash of the corresponding disk. It can be specified by management tools in order to do end-to-end data integrity checks.</p>
<p>Note this is the checksum of the raw format content of the disk. If the disk is in a container format (eg. qcow2) it is the checksum of the content, <i>not</i> of the container.</p>
<p>The checksum method attribute can be &quot;md5&quot;, &quot;sha256&quot; or &quot;sha512&quot;.</p>
<p>The fail attribute can be &quot;error&quot; to fail the conversion if the checksum does not match; &quot;warn&quot; to print a warning but continue; &quot;ignore&quot; to ignore the checksum and not even compute it; or &quot;print&quot; to print the actual checksum and continue. The default is &quot;fail=warn&quot;.</p>
<p>Computing the checksum of a remote (eg HTTP) source can be slow and expensive.</p> <h2>FILES</h2>
<p>Files used are the same as for virt-v2v. See &quot;FILES&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Environment variables used are the same as for virt-v2v. See &quot;ENVIRONMENT VARIABLES&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1), <b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b>nbdkit</b>(1), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Matthew Booth</p>
<p>Cédric Bosdonnat</p>
<p>Laszlo Ersek</p>
<p>Tomáš Golembiovský</p>
<p>Shahar Havivi</p>
<p>Richard W.M. Jones</p>
<p>Roman Kagan</p>
<p>Mike Latimer</p>
<p>Nir Soffer</p>
<p>Pino Toscano</p>
<p>Xiaodai Wang</p>
<p>Ming Xie</p>
<p>Tingting Zheng</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
