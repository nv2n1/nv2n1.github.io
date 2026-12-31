---

title: "virt-sparsify(1)"
name: "virt-sparsify"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-sparsify/"
description: "virt-sparsify – Make a virtual machine disk sparse"
---

<p>virt-sparsify – Make a virtual machine disk sparse</p> <h2>SYNOPSIS</h2>
<pre><code> virt-sparsify [--options] indisk outdisk
 virt-sparsify [--options] --in-place disk</code></pre><h2>WARNING</h2>
<p>Using &quot;virt-sparsify&quot; on live virtual machines, or concurrently with other disk editing tools, can be dangerous, potentially causing disk corruption. The virtual machine must be shut down before you use this command, and disk images must not be edited concurrently.</p> <h2>DESCRIPTION</h2>
<p>Virt-sparsify is a tool which can make a virtual machine disk (or any disk image) sparse a.k.a. thin-provisioned. This means that free space within the disk image can be converted back to free space on the host.</p>
<p>Virt-sparsify can locate and sparsify free space in most filesystems (eg. ext2/3/4, btrfs, NTFS, etc.), and also in LVM physical volumes.</p>
<p>Virt-sparsify can also convert between some disk formats, for example converting a raw disk image to a thin-provisioned qcow2 image.</p>
<p>Virt-sparsify can operate on any disk image, not just ones from virtual machines. However if a virtual machine has multiple disks and uses volume management, then virt-sparsify will work but not be very effective (http://bugzilla.redhat.com/887826).</p> <h3>IMPORTANT NOTE ABOUT SPARSE OUTPUT IMAGES</h3>
<p>If the input is raw, then the default output is raw sparse. <b>You</b> <b>must check the output size using a tool that understands sparseness</b> such as &quot;du -sh&quot;. It can make a huge difference:</p>

<pre> $ ls -lh test1.img
 -rw-rw-r--. 1 rjones rjones 100M Aug  8 08:08 test1.img
 $ du -sh test1.img
 3.6M   test1.img
</pre>
<p>(Compare the apparent size <b>100M</b> vs the actual size <b>3.6M</b>)</p> <h3>IMPORTANT LIMITATIONS</h3>
<ul> <li>The virtual machine <i>must be shut down</i> before using this tool.</li> <li>Virt-sparsify may require up to 2x the virtual size of the source disk image (1 temporary copy + 1 destination image). This is in the worst case and usually much less space is required. <p>If you are using the <i>--in-place</i> option, then large amounts of temporary space are <b>not</b> required.</p> </li> <li>Virt-sparsify cannot resize disk images. To do that, use <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1).</li> <li>Virt-sparsify cannot handle encrypted disks. Libguestfs supports encrypted disks, but encrypted disks themselves cannot be sparsified.</li> <li>Virt-sparsify cannot yet sparsify the space between partitions. Note that this space is often used for critical items like bootloaders so it's not really unused.</li> <li>In copy mode, qcow2 internal snapshots are not copied over to the destination image.</li>
</ul>
<p>You may also want to read the manual pages for the associated tools <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1) and <b><a href="/docs/linux/man/1-virt-df/">virt-df</a></b>(1) before starting.</p> <h2>EXAMPLES</h2>
<p>Typical usage is:</p>

<pre> virt-sparsify indisk outdisk
</pre>
<p>which copies &quot;indisk&quot; to &quot;outdisk&quot;, making the output sparse. &quot;outdisk&quot; is created, or overwritten if it already exists. The format of the input disk is detected (eg. qcow2) and the same format is used for the output disk.</p>
<p>To convert between formats, use the <i>--convert</i> option:</p>

<pre> virt-sparsify disk.raw --convert qcow2 disk.qcow2
</pre>
<p>Virt-sparsify tries to zero and sparsify free space on every filesystem it can find within the source disk image. You can get it to ignore (don't zero free space on) certain filesystems by doing:</p>

<pre> virt-sparsify --ignore /dev/sda1 indisk outdisk
</pre>
<p>See <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1) to get a list of filesystems within a disk image.</p>
<p>Since virt-sparsify ≥ 1.26, you can now sparsify a disk image in place by doing:</p>

<pre> virt-sparsify --in-place disk.img
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>--check-tmpdir</b> <b>ignore</b></dt> 
 
<dt><b>--check-tmpdir</b> <b>continue</b></dt> 
 
<dt><b>--check-tmpdir</b> <b>warn</b></dt> 
 
<dt><b>--check-tmpdir</b> <b>fail</b></dt> 
<dd>Check if &quot;TMPDIR&quot; or <i>--tmp</i> directory has enough space to complete the operation. This is just an estimate. <p>If the check indicates a problem, then you can either:</p> </dd>
</dl> <ul> <li><b>ignore</b> it,</li> <li>print a warning and <b>continue</b>,</li> <li><b>warn</b> and wait for the user to press the Return key (this is the default), or:</li> <li><b>fail</b> and exit.</li>
</ul> <p>You cannot use this option and <i>--in-place</i> together.</p> <dl> 
<dt><b>--colors</b></dt> 
 
<dt><b>--colours</b></dt> 
<dd>Use ANSI colour sequences to colourize messages. This is the default when the output is a tty. If the output of the program is redirected to a file, ANSI colour sequences are disabled unless you use this option.</dd> 
<dt><b>--compress</b></dt> 
<dd>Compress the output file. This <i>only</i> works if the output format is &quot;qcow2&quot;. <p>You cannot use this option and <i>--in-place</i> together.</p> </dd> 
<dt><b>--convert</b> raw</dt> 
 
<dt><b>--convert</b> qcow2</dt> 
 
<dt><b>--convert</b> [other formats]</dt> 
<dd>Use &quot;output-format&quot; as the format for the destination image. If this is not specified, then the input format is used. <p>Supported and known-working output formats are: &quot;raw&quot;, &quot;qcow2&quot;, &quot;vdi&quot;.</p> <p>You can also use any format supported by the <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1) program, eg. &quot;vmdk&quot;, but support for other formats is reliant on qemu.</p> <p>Specifying the <i>--convert</i> option is usually a good idea, because then virt-sparsify doesn't need to try to guess the input format.</p> <p>For fine-tuning the output format, see: <i>--compress</i>, <i>-o</i>.</p> <p>You cannot use this option and <i>--in-place</i> together.</p> </dd> 
<dt><b>--echo-keys</b></dt> 
<dd>When prompting for keys and passphrases, virt-sparsify normally turns echoing off so you cannot see what you are typing. If you are not worried about Tempest attacks and there is no one else in the room you can specify this flag to see what you are typing.</dd> 
<dt><b>--format</b> raw</dt> 
 
<dt><b>--format</b> qcow2</dt> 
<dd>Specify the format of the input disk image. If this flag is not given then it is auto-detected from the image itself. <p>If working with untrusted raw-format guest disk images, you should ensure the format is always specified.</p> </dd> 
<dt><b>--ignore</b> filesystem</dt> 
 
<dt><b>--ignore</b> volgroup</dt> 
<dd>Ignore the named filesystem. <p>When not using <i>--in-place</i>: Free space on the filesystem will not be zeroed, but existing blocks of zeroes will still be sparsified.</p> <p>When using <i>--in-place</i>, the filesystem is ignored completely.</p> <p>In the second form, this ignores the named volume group. Use the volume group name without the <i>/dev/</i> prefix, eg. <i>--ignore vg_foo</i></p> <p>You can give this option multiple times.</p> </dd> 
<dt><b>--in-place</b></dt> 
<dd>Do in-place sparsification instead of copying sparsification. See &quot;IN-PLACE SPARSIFICATION&quot; below.</dd> 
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
<dt><b>--machine-readable</b></dt> 
 
<dt><b>--machine-readable</b>=format</dt> 
<dd>This option is used to make the output more machine friendly when being parsed by other programs. See &quot;MACHINE READABLE OUTPUT&quot; below.</dd> 
<dt><b>-o</b> option[,option,...]</dt> 
<dd>Pass <i>-o</i> option(s) to the <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1) command to fine-tune the output format. Options available depend on the output format (see <i>--convert</i>) and the installed version of the qemu-img program. <p>You should use <i>-o</i> at most once. To pass multiple options, separate them with commas, eg:</p>  <pre> virt-sparsify --convert qcow2 \
   -o cluster_size=512,preallocation=metadata ...
    </pre> <p>You cannot use this option and <i>--in-place</i> together.</p> </dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>This disables progress bars and other unnecessary output.</dd> 
<dt><b>--tmp</b> block_device</dt> 
 
<dt><b>--tmp</b> dir</dt> 
<dd>In copying mode only, use the named device or directory as the location of the temporary overlay (see also &quot;TMPDIR&quot; below). <p>If the parameter given is a block device, then the block device is written to directly. <b>Note this erases the existing contents of the block device</b>.</p> <p>If the parameter is a directory, then this is the same as setting the &quot;TMPDIR&quot; environment variable.</p> <p>You cannot use this option and <i>--in-place</i> together.</p> </dd> 
<dt><b>--tmp</b> prebuilt:file</dt> 
<dd>In copying mode only, the specialized option <i>--tmp prebuilt:file</i> (where &quot;prebuilt:&quot; is a literal string) causes virt-sparsify to use the qcow2 &quot;file&quot; as temporary space.</dd>
</dl> <ul> <li>The file <b>must</b> be freshly formatted as qcow2, with indisk as the backing file.</li> <li>If you rerun virt-sparsify, you <b>must</b> recreate the file before each run.</li> <li>Virt-sparsify does not delete the file.</li>
</ul> <p>This option is used by oVirt which requires a specially formatted temporary file.</p> <dl> 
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
<dt><b>--zero</b> partition</dt> 
 
<dt><b>--zero</b> logvol</dt> 
<dd>Zero the contents of the named partition or logical volume in the guest. All data on the device is lost, but sparsification is excellent! You can give this option multiple times.</dd>
</dl> <h2>IN-PLACE SPARSIFICATION</h2>
<p>Since virt-sparsify ≥ 1.26, the tool is able to do in-place sparsification (instead of copying from an input disk to an output disk). This is more efficient. It is not able to recover quite as much space as copying sparsification.</p>
<p>To use this mode, specify a disk image which will be modified in place:</p>

<pre> virt-sparsify --in-place disk.img
</pre>
<p>Some options are not compatible with this mode: <i>--convert</i>, <i>--compress</i> and <i>-o</i> because they require wholesale disk format changes; <i>--check-tmpdir</i> because large amounts of temporary space are not required.</p>
<p>In-place sparsification works using discard (a.k.a trim or unmap) support.</p> <h2>MACHINE READABLE OUTPUT</h2>
<p>The <i>--machine-readable</i> option can be used to make the output more machine friendly, which is useful when calling virt-sparsify from other programs, GUIs etc.</p>
<p>There are two ways to use this option.</p>
<p>Firstly use the option on its own to query the capabilities of the virt-sparsify binary. Typical output looks like this:</p>

<pre> $ virt-sparsify --machine-readable
 virt-sparsify
 ntfs
 btrfs
</pre>
<p>A list of features is printed, one per line, and the program exits with status 0.</p>
<p>Secondly use the option in conjunction with other options to make the regular program output more machine friendly.</p>
<p>At the moment this means:</p>
<dl> 
<dt>1.</dt> 
<dd>Progress bar messages can be parsed from stdout by looking for this regular expression:  <pre> ^[0-9]+/[0-9]+$
    </pre> </dd> 
<dt>2.</dt> 
<dd>The calling program should treat messages sent to stdout (except for progress bar messages) as status messages. They can be logged and/or displayed to the user.</dd> 
<dt>3.</dt> 
<dd>The calling program should treat messages sent to stderr as error messages. In addition, virt-sparsify exits with a non-zero status code if there was a fatal error.</dd>
</dl>
<p>All versions of virt-sparsify have supported the <i>--machine-readable</i> option.</p>
<p>It is possible to specify a format string for controlling the output; see &quot;ADVANCED MACHINE READABLE OUTPUT&quot; in <b>guestfs</b>(3).</p> <h2>WINDOWS 8</h2>
<p>Windows 8 &quot;fast startup&quot; can prevent virt-sparsify from working. See &quot;WINDOWS HIBERNATION AND WINDOWS 8 FAST STARTUP&quot; in <b>guestfs</b>(3).</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>TMPDIR</dt> 
<dd>Location of the temporary directory used for the potentially large temporary overlay file. <p>In virt-sparsify ≥ 1.28, you can override this environment variable using the <i>--tmp</i> option.</p> <p>You should ensure there is enough free space in the worst case for a full copy of the source disk (<i>virtual</i> size), or else set $TMPDIR to point to another directory that has enough space.</p> <p>This defaults to <i>/tmp</i>.</p> <p>Note that if $TMPDIR is a tmpfs (eg. if <i>/tmp</i> is on tmpfs, or if you use &quot;TMPDIR=/dev/shm&quot;), tmpfs defaults to a maximum size of <i>half</i> of physical RAM. If virt-sparsify exceeds this, it will hang. The solution is either to use a real disk, or to increase the maximum size of the tmpfs mountpoint, eg:</p>  <pre> mount -o remount,size=10G /tmp
    </pre> <p>If you are using the <i>--in-place</i> option, then large amounts of temporary space are <b>not</b> required.</p> </dd>
</dl>
<p>For other environment variables, see &quot;ENVIRONMENT VARIABLES&quot; in <b>guestfs</b>(3).</p> <h2>EXIT STATUS</h2>
<p>This program returns 0 if the operation completed without errors. (This doesn't necessarily mean that space could be freed up.)</p>
<p>A non-zero exit code indicates an error.</p>
<p>If the exit code is 3 and the <i>--in-place</i> option was used, that indicates that discard support is not available in libguestfs, so copying mode must be used instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-df/">virt-df</a></b>(1), <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1), <b><a href="/docs/linux/man/1-virt-resize/">virt-resize</a></b>(1), <b><a href="/docs/linux/man/1-virt-rescue/">virt-rescue</a></b>(1), <b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-truncate/">truncate</a></b>(1), <b><a href="/docs/linux/man/1-fallocate/">fallocate</a></b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
