---
title: "weresync-gui(1)"
name: "weresync-gui"
section: "1"
letter: "w"
url: "/docs/linux/man/1-weresync-gui/"
description: "weresync – clone linux drives incrementally"
---

<p>weresync – clone linux drives incrementally</p>
<p>weresync-gui - GUI interface for the weresync program.</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>weresync [ options ] [<b>-g</b> <i>ROOT_PARTITION</i>] [<b>-B</b> <i>BOOT_PARTITION</i>]</b></dt> 
<dd>[<b>-E</b> <i>EFI_PARTITION</i>] [<b>-L</b> <i>BOOTLOADER</i>] [<b>-l</b> <i>LVM_SOURCE</i> [<i>LVM_TARGET</i>]] source target</dd>
</dl><p>weresync-gui</p><h2>DESCRIPTION</h2>
<p>WereSync clones linux drives incrementally producing a bootable clone. Clones produced by WereSync will have different UUIDs than the original drive, but WereSync will update the fstab and bootloader to allow the clone to properly boot. Clones can be created with one command or one button click, using <i>weresync</i> or <i>weresync-gui</i> respectively.</p> <h2>OPTIONS</h2>
<p>The <i>weresync-gui</i> command takes no arguments. These arguments apply to the <i>weresync</i> command.</p> <dl> 
<dt><b>--h<i>,</i><b> --help</b></b></dt> 
<dd>Displays help message.</dd> 
<dt><b>-C<b>,</b><b> --check-and-partition</b></b></dt> 
<dd>Checks if all partitions are large enough and formatted correctly to allow drive to be copied. If the partitions are not valid, the target drive will be re-partitioned and reformatted. If unset, no checking occurs.</dd>
</dl><dl> 
<dt><b>-s, --source-mask <i>MASK</i></b></dt> 
<dd>A string to be passed to format() that will produce a partition identifier (/dev/sda1 or such) of the source drive when passed two arguments: the identifier (&quot;/dev/sda&quot;) and a partition number in that order. Defaults to &quot;{0}{1}&quot;</dd> 
<dt><b>-t, --target-mask <i>MASK</i></b></dt> 
<dd>A string to be passed to format() that will produce a partition identifier (/dev/sda1 or such) of the source drive when passed two arguments: the identifier (&quot;/dev/sda&quot;) and a partition number in that order. Defaults to &quot;{0}{1}&quot;.</dd> 
<dt><b>-e, --excluded-partitions <i>LIST</i></b></dt> 
<dd>A list of comma separated partition numbers that should not be searched or copied at any time. These partitions will still be formatted if -C is passed. Defaults to empty.</dd>
</dl><dl> 
<dt><b>-b<i>,</i><b> --break-on-error</b></b></dt> 
<dd>If passed the program will halt if there are any errors copying. This flag is not recommended because it will halt even if encountering a normal issue, like a swap partition.</dd>
</dl><dl> 
<dt><b>-g, --root-partition <i>PART_NUM</i></b></dt> 
<dd>The partition mounted on /. It is recommended to pass this always, but WereSync will attempt to find the main partition even if it is not passed.</dd> 
<dt><b>-B, --boot-partition <i>PART_NUM</i></b></dt> 
<dd>The partition that should be mounted on /boot of the grub_partition. If you have a separate boot partition, you must use this flag.</dd> 
<dt><b>-E, --efi-partition <i>PART_NUM</i></b></dt> 
<dd>The partition that should be mounted on /boot/efi of the grub_partition. If passed this will create the /boot/efi folder if it does not exist and pass it to grub. Required if you have an EFI partition.</dd> 
<dt><b>-m, --source-mount <i>DIR</i></b></dt> 
<dd>The directory to mount partitions from the source drive on. Cannot be the same as --target-mount. If unset, WereSync generates a randomly named directory in the /tmp dir.</dd> 
<dt><b>-M, --target-mount <i>DIR</i></b></dt> 
<dd>The directory to mount partitions from the target drive on. Cannot be the same as --source-mount. If unset, WereSync generates a randomly named directory in the /tmp dir.</dd> 
<dt><b>-r, --rsync-args <i>RSYNC_ARGS</i></b></dt> 
<dd>The arguments to be passed to the rsync instance used to copy files. Defaults to &quot;-aAXxH --delete&quot;</dd> 
<dt><b>-l, --lvm <i>SOURCE</i> [<i>TARGET</i>]</b></dt> 
<dd>This argument expects either one or two arguments specifying the logical volume groups to copy from and to, respectively. If no target VG is passed, WereSync will use the VG SOURCE-copy. If the target does not exist, WereSync will create it.</dd> 
<dt><b>-L, --bootloader <i>BOOTLOADER</i></b></dt> 
<dd>The plugin to use to install the bootloader. Such plugins can be found at the bottom of the help message. Defaults to using the &quot;uuid_copy&quot; plugin.</dd>
</dl><dl> 
<dt><b>-v<i>,</i><b> --verbose</b></b></dt> 
<dd>Makes WereSync increase output and include more minor details.</dd> 
<dt><b>-d<b>,</b><b> --debug</b></b></dt> 
<dd>Causes a huge amount of output, useful for debugging the program. Usually not needed for casual use.</dd>
</dl><h2>COPYRIGHT</h2>
<p>Copyright 2016 Daniel Manila</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>
<pre><i>http://www.apache.org/licenses/LICENSE-2.0</i>
</pre>

<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>EXAMPLES</h2>
<p>To copy /dev/sda to /dev/sdb on a UEFI system use:</p> 
<pre>sudo weresync -C -L grub2 -E 1 -g 2 /dev/sda /dev/sdb
</pre>
<p>This example uses grub2 as the bootloader (for most other UEFI bootloaders use <b>-L uuid_copy</b> or omit the <b>-L</b> option all together) with the efi partition on /dev/sda1, and the root partition on /dev/sda2.</p>
<p>Subsequent copies should omit the <b>-C</b> option, since it could cause weresync to repartition /dev/sdb again, thus deleting existing data and making weresync's incremental abilities useless.</p>
<p>To copy /dev/sda to /dev/sdb on a BIOS/Legacy system use:</p> 
<pre>sudo weresync -C -L grub2 -g 1 /dev/sda /dev/sdb
</pre>
<p>This example uses grub2 as the bootloader (other bootloaders, such as syslinux, may be passed to the <b>-L</b> option) and has the root partition on /dev/sda1. The omittance of the <b>-E</b> option signals to WereSync that this is not a a UEFI drive.</p>
<p>As above, subsequent copies should be initiated without the <b>-C</b> option.</p>
<p>The gui can simply be run with:</p> 
<pre>sudo weresync-gui
</pre>
<h2>SEE ALSO</h2>
<p>Full documentation can be found at WereSync's documentation on Read The Docs: <i>https://weresync.readthedocs.io/en/master/</i></p> <h2>AUTHOR</h2>
<p>Daniel Manila &lt;dmv@springwater7.org&gt;</p>
