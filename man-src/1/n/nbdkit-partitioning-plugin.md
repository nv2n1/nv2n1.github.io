---
title: "nbdkit-partitioning-plugin(1)"
name: "nbdkit-partitioning-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-partitioning-plugin/"
description: "nbdkit-partitioning-plugin – create virtual disk from partitions"
---

<p>nbdkit-partitioning-plugin – create virtual disk from partitions</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit partitioning [file=]part1 [[file=]part2 [file=]part3 ...]
                     [partition-type=mbr|gpt]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-partitioning-plugin&quot; is a plugin for <b>nbdkit</b>(1) which creates a partitioned virtual drive from a list of one or more files each containing single partitions. The plugin concatenates the files together and generates a virtual partition table so that NBD clients see a single partitioned disk.</p>
<p>If you just want to concatenate files together (without adding a partition table) use <b>nbdkit-split-plugin</b>(1). If you want to select a single partition from an existing disk, use <b>nbdkit-partition-filter</b>(1). If you want to create a complete disk with a filesystem, look at <b>nbdkit-floppy-plugin</b>(1), <b>nbdkit-iso-plugin</b>(1) or <b>nbdkit-linuxdisk-plugin</b>(1).</p>
<p>The plugin supports read/write access. To limit clients to read-only access use the <i>-r</i> flag.</p> <h3>Partition table type</h3>
<p>Using the &quot;partition-type&quot; parameter you can choose either an MBR or a GPT partition table. If this parameter is <i>not</i> present then:</p>
<dl> 
<dt>number of files &gt; 4</dt> 
<dd>⇒ GPT</dd> 
<dt>else, total file size is larger than supported by MBR (approx. 2 TB)</dt> 
<dd>⇒ GPT</dd> 
<dt>otherwise</dt> 
<dd>⇒ MBR (for maximum compatibility with clients)</dd>
</dl> <h3>Type of each partition</h3>
<p>The type of each partition is controlled by a partition type byte (for MBR) or a partition type GUID (for GPT). This can be set using the &quot;mbr-id&quot; or &quot;type-guid&quot; parameters respectively and affects the type of all following files.</p> <h3>Padding and alignment</h3>
<p>Partition sizes are automatically rounded up to a multiple of the 512 byte sector size.</p>
<p>Padding may be added between partitions to provide the best alignment. This is controlled by the &quot;alignment&quot; parameter, which affects the alignment of all following files.</p> <h3>Writing to the virtual disk</h3>
<p>NBD clients may read and write freely to partitions. Writes are propagated through to the underlying files.</p>
<p>NBD clients may read from the virtual partition table, and padding areas of the virtual disk. When reading from padding areas, clients will see zeroes.</p>
<p>NBD clients will get an I/O error if they try to change the virtual partition table or padding areas.</p> <h2>EXAMPLES</h2>
<p>From a bare filesystem stored in a file, create a virtual disk with a single partition containing the filesystem:</p>

<pre> nbdkit partitioning ext4fs.img
</pre>
<p>Create a virtual disk containing boot, swap and root partitions:</p>

<pre> nbdkit partitioning \
            boot.img \
            mbr-id=0x82 swap.img mbr-id=default \
            root.img
</pre>
<p>This will not be bootable since the virtual partition table does not contain a boot sector or boot loader.</p>
<p>Notice that the swap partition is bracketed by &quot;mbr-id=0x82&quot; to set the MBR partition type byte to 0x82 (Linux swap) for the swap partition, followed by &quot;mbr-id=default&quot; to set the MBR partition type byte back to the default (0x83, Linux filesystem) for the remaining partition.</p>
<p>If <i>file.raw</i> has a size which is a multiple of 512 bytes then this is a no-op because the partitioning plugin adds a partition table which is then removed by <b>nbdkit-partition-filter</b>(1):</p>

<pre> nbdkit --filter=partition partitioning file.raw partition=1
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt>[<b>file=</b>]FILENAME</dt> 
<dd>One or more files containing partition data. <p>This parameter is required.</p> <p>&quot;file=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt><b>partition-type=mbr</b></dt> 
<dd>Add an MBR (DOS-style) partition table. The MBR format is maximally compatible with all clients. <p>If there are &gt; 4 partitions then the first three files are mapped to primary partitions, an extended partition (https://en.wikipedia.org/wiki/Extended_boot_record) is created as partition 4, and the files starting from the 4th will appear as partition 5 and upwards.</p> </dd> 
<dt><b>partition-type=gpt</b></dt> 
<dd>Add a GPT partition table. Note that as well as the virtual primary partition table added at the beginning of the disk, a virtual secondary partition table is added at the end, as required by GPT. Also this adds a &quot;protective MBR&quot; as defined by the UEFI spec so that old clients which don't understand GPT will ignore the partitions.</dd> 
<dt><b>alignment=</b>N</dt> 
<dd>Set the alignment of all following files to &quot;N&quot; bytes. The default alignment is 1M (2048 sectors).</dd> 
<dt><b>mbr-id=</b>0xN</dt> 
<dd>Set the MBR type byte of all following files to &quot;0xN&quot;. Type bytes are normally specified in hexadecimal, and you must use the &quot;0x&quot; prefix to indicate this.</dd> 
<dt><b>mbr-id=default</b></dt> 
<dd>Set the MBR type byte back to the default, 0x83 which indicates a Linux filesystem.</dd> 
<dt><b>type-guid=</b>GUID</dt> 
<dd>Set the GPT partition type GUID of all following files to &quot;GUID&quot;.</dd> 
<dt><b>type-guid=default</b></dt> 
<dd>Set the GPT partition type GUID back to the default, &quot;0FC63DAF-8483-4772-8E79-3D69D8477DE4&quot; which indicates a Linux filesystem.</dd>
</dl> <h2>LIMITS</h2>
<p>Although this plugin can create GPT partition tables containing more than 128 GPT partitions (in fact, unlimited numbers of partitions), some clients will not be able to handle this.</p>
<p>Zero length partitions are not allowed and will cause nbdkit to exit with an error when it starts up.</p>
<p>The sector size is fixed at 512 bytes.</p> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-partitioning-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-partitioning-plugin&quot; first appeared in nbdkit 1.8.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-floppy-plugin</b>(1), <b>nbdkit-iso-plugin</b>(1), <b>nbdkit-linuxdisk-plugin</b>(1), <b>nbdkit-partition-filter</b>(1), <b>nbdkit-split-plugin</b>(1), <b>nbdkit-plugin</b>(3).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
