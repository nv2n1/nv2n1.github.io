---

title: "virt-df(1)"
name: "virt-df"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-df/"
description: "virt-df – Display free space on virtual filesystems"
---

<p>virt-df – Display free space on virtual filesystems</p> <h2>SYNOPSIS</h2>
<p>All guests:</p><pre><code> virt-df [--options]</code></pre><p>Single guest:</p><pre><code> virt-df [--options] -d domname
 virt-df [--options] -a disk.img [-a disk.img ...]</code></pre><p>Old style:</p><pre><code> virt-df [--options] domname
 virt-df [--options] disk.img [disk.img ...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;virt-df&quot; is a command line tool to display free space on virtual machine filesystems. Unlike other tools, it doesn't just display the size of disk allocated to a virtual machine, but can look inside disk images to see how much space is really being used.</p>
<p>If used without any <i>-a</i> or <i>-d</i> arguments, &quot;virt-df&quot; checks with libvirt to get a list of all active and inactive guests, and performs a &quot;df&quot;-type operation on each one in turn, printing out the results.</p>
<p>If any <i>-a</i> or <i>-d</i> arguments are specified, &quot;virt-df&quot; performs a &quot;df&quot;-type operation on either the single named libvirt domain, or on the disk image(s) listed on the command line (which must all belong to a single VM). <b>In this mode (with arguments), </b><b>&quot;virt-df&quot;</b><b> will only</b> <b>work for a single guest</b>. If you want to run on multiple guests, then you have to invoke &quot;virt-df&quot; multiple times.</p>
<p>Use the <i>--csv</i> option to get a format which can be easily parsed by other programs. Other options are similar to the standard <b><a href="/docs/linux/man/1-df/">df</a></b>(1) command.</p> <h2>EXAMPLES</h2>
<p>Show disk usage for a single libvirt guest called &quot;F14x64&quot;. Make the output human-readable:</p>

<pre> # virt-df -d F14x64 -h
 Filesystem                       Size     Used  Available  Use%
 F14x64:/dev/sda1                 484M      66M       393M   14%
 F14x64:/dev/vg_f13x64/lv_root    7.4G     3.4G       4.0G   46%
</pre>
<p>Show disk usage for a disk image file called <i>test.img</i>:</p>

<pre> $ virt-df -a test1.img
 Filesystem                  1K-blocks     Used  Available  Use%
 test1.img:/dev/sda1             99099     1551      92432    2%
</pre>
<p>If a single guest has multiple disks, use the <i>-a</i> option repeatedly. A plus sign (&quot;+&quot;) is displayed for each additional disk. <b>Note: Do</b> <b>not do this with unrelated guest disks.</b></p>

<pre> $ virt-df -a Win7x32TwoDisks-a -a Win7x32TwoDisks-b 
 Filesystem                   1K-blocks    Used  Available  Use%
 Win7x32TwoDisks-a+:/dev/sda1    102396   24712      77684   25%
 Win7x32TwoDisks-a+:/dev/sda2  12478460 7403416    5075044   60%
 Win7x32TwoDisks-a+:/dev/sdb1    521212   55728     465484   11%
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display brief help.</dd> 
<dt><b>-a</b> FILE</dt> 
 
<dt><b>--add</b> FILE</dt> 
<dd>Add &quot;FILE&quot; which should be a disk image from a virtual machine. If the virtual machine has multiple block devices, you must supply all of them with separate <i>-a</i> options. <p>The format of the disk image is auto-detected. To override this and force a particular format use the <i>--format=..</i> option.</p> </dd> 
<dt><b>-a</b> URI</dt> 
 
<dt><b>--add</b> URI</dt> 
<dd>Add a remote disk. See &quot;ADDING REMOTE STORAGE&quot; in <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</dd> 
<dt><b>--blocksize=512</b></dt> 
 
<dt><b>--blocksize=4096</b></dt> 
 
<dt><b>--blocksize</b></dt> 
<dd>This parameter sets the sector size of the disk image. It affects all explicitly added subsequent disks after this parameter. Using <i>--blocksize</i> with no argument switches the disk sector size to the default value which is usually 512 bytes. See also &quot;guestfs_add_drive_opts&quot; in <b>guestfs</b>(3).</dd> 
<dt><b>-c</b> URI</dt> 
 
<dt><b>--connect</b> URI</dt> 
<dd>If using libvirt, connect to the given <i>URI</i>. If omitted, then we connect to the default libvirt hypervisor. <p>If you specify guest block devices directly (<i>-a</i>), then libvirt is not used at all.</p> </dd> 
<dt><b>--csv</b></dt> 
<dd>Write out the results in CSV format (comma-separated values). This format can be imported easily into databases and spreadsheets, but read &quot;NOTE ABOUT CSV FORMAT&quot; below.</dd> 
<dt><b>-d</b> guest</dt> 
 
<dt><b>--domain</b> guest</dt> 
<dd>Add all the disks from the named libvirt guest. Domain UUIDs can be used instead of names.</dd> 
<dt><b>--format=raw|qcow2|..</b></dt> 
 
<dt><b>--format</b></dt> 
<dd>The default for the <i>-a</i> option is to auto-detect the format of the disk image. Using this forces the disk format for <i>-a</i> options which follow on the command line. Using <i>--format</i> with no argument switches back to auto-detection for subsequent <i>-a</i> options. <p>For example:</p>  <pre> virt-df --format=raw -a disk.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i>.</p>  <pre> virt-df --format=raw -a disk.img --format -a another.img
    </pre> <p>forces raw format (no auto-detection) for <i>disk.img</i> and reverts to auto-detection for <i>another.img</i>.</p> <p>If you have untrusted raw-format guest disk images, you should use this option to specify the disk format. This avoids a possible security problem with malicious guests (CVE-2010-3851).</p> </dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--human-readable</b></dt> 
<dd>Print sizes in human-readable format. <p>You are not allowed to use <i>-h</i> and <i>--csv</i> at the same time.</p> </dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--inodes</b></dt> 
<dd>Print inodes instead of blocks.</dd> 
<dt><b>--one-per-guest</b></dt> 
<dd>Since libguestfs 1.22, this is the default. This option does nothing and is left here for backwards compatibility with older scripts.</dd> 
<dt><b>-P</b> nr_threads</dt> 
<dd>Since libguestfs 1.22, virt-df is multithreaded and examines guests in parallel. By default the number of threads to use is chosen based on the amount of free memory available at the time that virt-df is started. You can force virt-df to use at most &quot;nr_threads&quot; by using the <i>-P</i> option. <p>Note that <i>-P 0</i> means to autodetect, and <i>-P 1</i> means to use a single thread.</p> </dd> 
<dt><b>--uuid</b></dt> 
<dd>Print UUIDs instead of names. This is useful for following a guest even when the guest is migrated or renamed, or when two guests happen to have the same name. <p>Note that only domains that we fetch from libvirt come with UUIDs. For disk images, we still print the disk image name even when this option is specified.</p> </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages for debugging.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd>
</dl> <h2>STATVFS NUMBERS</h2>
<p>&quot;virt-df&quot; (and <b><a href="/docs/linux/man/1-df/">df</a></b>(1)) get information by issuing a <b><a href="/docs/linux/man/3-statvfs/">statvfs</a></b>(3) system call. You can get the same information directly, either from the host (using libguestfs) or inside the guest:</p>
<dl> 
<dt>From the host</dt> 
<dd>Run this command:  <pre> guestfish --ro -d GuestName -i statvfs /
    </pre> <p>(change <i>/</i> to see stats for other filesystems).</p> </dd> 
<dt>From inside the guest</dt> 
<dd>Run this command:  <pre> python -c 'import os; s = os.statvfs (&quot;/&quot;); print s'
    </pre> <p>(change <i>/</i> to see stats for other filesystems).</p> </dd>
</dl> <h2>NOTE ABOUT CSV FORMAT</h2>
<p>Comma-separated values (CSV) is a deceptive format. It <i>seems</i> like it should be easy to parse, but it is definitely not easy to parse.</p>
<p>Myth: Just split fields at commas. Reality: This does <i>not</i> work reliably. This example has two columns:</p>

<pre> &quot;foo,bar&quot;,baz
</pre>
<p>Myth: Read the file one line at a time. Reality: This does <i>not</i> work reliably. This example has one row:</p>

<pre> &quot;foo
 bar&quot;,baz
</pre>
<p>For shell scripts, use &quot;csvtool&quot; (https://github.com/Chris00/ocaml-csv also packaged in major Linux distributions).</p>
<p>For other languages, use a CSV processing library (eg. &quot;Text::CSV&quot; for Perl or Python’s built-in csv library).</p>
<p>Most spreadsheets and databases can import CSV directly.</p> <h2>EXIT STATUS</h2>
<p>This program returns 0 if successful, or non-zero if there was an error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-df/">df</a></b>(1), <b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b>virt-drivers</b>(1), <b><a href="/docs/linux/man/1-virt-filesystems/">virt-filesystems</a></b>(1), http://libguestfs.org/.</p> <h2>AUTHOR</h2>
<p>Richard W.M. Jones http://people.redhat.com/~rjones/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
