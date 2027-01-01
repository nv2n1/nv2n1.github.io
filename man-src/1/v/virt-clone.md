---

title: "virt-clone(1)"
name: "virt-clone"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-clone/"
description: "virt-clone – clone existing virtual machine images"
---

<p>virt-clone - clone existing virtual machine images</p> <h2>SYNOPSIS</h2>
<pre><code>virt-clone [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>virt-clone</b> is a command line tool for cloning existing virtual machine images using the <b>libvirt</b> hypervisor management library. It will copy the disk images of any existing virtual machine, and define a new guest with an identical virtual hardware configuration. Elements which require uniqueness will be updated to avoid a clash between old and new guests.</p>
<p>By default, virt-clone will show an error if the necessary information to clone the guest is not provided. The --auto-clone option will generate all needed input, aside from the source guest to clone.</p>
<p>Please note, virt-clone does not change anything _inside_ the guest OS, it only duplicates disks and does host side changes. So things like changing passwords, changing static IP address, etc are outside the scope of this tool. For these types of changes, please see <b>virt-sysprep</b>.</p> <h2>GENERAL OPTIONS</h2>
<p>Most options are not required. Minimum requirements are --original or --original-xml (to specify the guest to clone), --name, and appropriate storage options via -file.</p> <dl> 
<dt><b><b>--connect</b> URI</b></dt> 
<dd>Connect to a non-default hypervisor. See <a href="/docs/linux/man/1-virt-install/">virt-install</a>(1) for details</dd> 
<dt><b><b>-o</b>, <b>--original</b> ORIGINAL_GUEST</b></dt> 
<dd>Name of the original guest to be cloned. This guest must be shut off.</dd> 
<dt><b><b>--original-xml</b> ORIGINAL_XML</b></dt> 
<dd>Libvirt guest xml file to use as the original guest. The guest does not need to be defined on the libvirt connection. This takes the place of the <b>--original</b> parameter.</dd> 
<dt><b><b>--auto-clone</b></b></dt> 
<dd>Generate a new guest name, and paths for new storage. <p>An example of possible generated output:</p> </dd>
</dl> 
<pre>Original name        : MyVM
Generated clone name : MyVM-clone
Original disk path   : /home/user/foobar.img
Generated disk path  : /home/user/foobar-clone.img
</pre>
<p>If generated names collide with existing VMs or storage, a number is appended, such as foobar-clone-1.img, or MyVM-clone-3.</p>
<dl> 
<dt><b><b>-n</b>, <b>--name</b> NAME</b></dt> 
<dd>Name of the new guest virtual machine instance. This must be unique amongst all guests known to the hypervisor connection, including those not currently active.</dd> 
<dt><b><b>-u</b>, <b>--uuid</b> UUID</b></dt> 
<dd>UUID for the guest; if none is given a random UUID will be generated. If you specify UUID, you should use a 32-digit hexadecimal number. UUID are intended to be unique across the entire data center, and indeed world. Bear this in mind if manually specifying a UUID</dd> 
<dt><b><b>-f</b>, <b>--file</b> PATH</b></dt> 
<dd>Path to the file, disk partition, or logical volume to use as the backing store for the new guest's virtual disk. If the original guest has multiple disks, this parameter must be repeated multiple times, once per disk in the original virtual machine.</dd> 
<dt><b><b>--nvram</b> NVRAMFILE</b></dt> 
<dd>Optional path to the new nvram VARS file, if no path is specified and the guest has nvram the new nvram path will be auto-generated. If the guest doesn't have nvram this option will be ignored.</dd> 
<dt><b><b>--force-copy</b> TARGET</b></dt> 
<dd>Force cloning the passed disk target ('hdc', 'sda', etc.). By default, <b>virt-clone</b> will skip certain disks, such as those marked 'readonly' or 'shareable'.</dd> 
<dt><b><b>--skip-copy</b> TARGET</b></dt> 
<dd>Skip cloning the passed disk target ('hdc', 'sda', etc.). By default, <b>virt-clone</b> will clone certain disk images, typically read/write devices. Use this to skip copying of a specific device, so the new VM uses the same storage path as the original VM.</dd> 
<dt><b><b>--nonsparse</b></b></dt> 
<dd>Fully allocate the new storage if the path being cloned is a sparse file. See <a href="/docs/linux/man/1-virt-install/">virt-install</a>(1) for more details on sparse vs. nonsparse.</dd> 
<dt><b><b>--preserve-data</b></b></dt> 
<dd>No storage is cloned: disk images specified by --file are preserved as is, and referenced in the new clone XML. This is useful if you want to clone a VM XML template, but not the storage contents.</dd> 
<dt><b><b>--reflink</b></b></dt> 
<dd>Perform a lightweight copy. This is much faster if source images and destination images are all on the same btrfs filesystem. This only works for raw format disk images, any non-raw images will not attempt to use refink</dd> 
<dt><b><b>-m</b>, <b>--mac</b> MAC</b></dt> 
<dd>Fixed MAC address for the guest; If this parameter is omitted, or the value <b>RANDOM</b> is specified a suitable address will be randomly generated. Addresses are applied sequentially to the networks as they are listed in the original guest XML.</dd> 
<dt><b><b>--print-xml</b></b></dt> 
<dd>Print the generated clone XML and exit without cloning.</dd> 
<dt><b><b>--replace</b></b></dt> 
<dd>Before cloning, try a simple <b>virsh destroy</b> and <b>virsh undefine</b> on any existing VM with the passed <b>--name</b>. If those operations fail (like when <b>virsh undefine</b> requires <b>--nvram</b> flag), the clone will fail and you will need to manually remove the existing VM.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Show the help message and exit</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Show program's version number and exit</dd> 
<dt><b><b>--check</b></b></dt> 
<dd>Enable or disable some validation checks. See <a href="/docs/linux/man/1-virt-install/">virt-install</a>(1) for more details.</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Suppress non-error output.</dd> 
<dt><b><b>-d</b>, <b>--debug</b></b></dt> 
<dd>Print debugging information to the terminal when running the install process. The debugging information is also stored in <b>~/.cache/virt-manager/virt-clone.log</b> even if this parameter is omitted.</dd>
</dl><h2>EXAMPLES</h2>
<p>Clone the guest called <b>demo</b> on the default connection, auto generating a new name and disk clone path.</p> 
<pre># virt-clone \
     --original demo \
     --auto-clone
</pre>
<p>Clone the guest called <b>demo</b> which has a single disk to copy</p> 
<pre># virt-clone \
     --original demo \
     --name newdemo \
     --file /var/lib/xen/images/newdemo.img
</pre>
<p>Clone a QEMU guest with multiple disks</p> 
<pre># virt-clone \
     --connect qemu:///system \
     --original demo \
     --name newdemo \
     --file /var/lib/xen/images/newdemo.img \
     --file /var/lib/xen/images/newdata.img
</pre>
<p>Clone a guest to a physical device which is at least as big as the original guests disks. If the destination device is bigger, the new guest can do a filesystem resize when it boots.</p> 
<pre># virt-clone \
     --connect qemu:///system \
     --original demo \
     --name newdemo \
     --file /dev/HostVG/DemoVM \
     --mac 52:54:00:34:11:54
</pre>
<h2>BUGS</h2>
<p>Please see &lt;https://virt-manager.org/bugs&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) Fujitsu Limited, Copyright (C) Red Hat, Inc, and various contributors. This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;https://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-sysprep/">virt-sysprep</a>(1)</b>, <b><a href="/docs/linux/man/1-virsh/">virsh</a>(1)</b>, <b><a href="/docs/linux/man/1-virt-install/">virt-install</a>(1)</b>, <b><a href="/docs/linux/man/1-virt-manager/">virt-manager</a>(1)</b>, the project website &lt;https://virt-manager.org&gt;</p>
