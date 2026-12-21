---
title: "partx(8)"
name: "partx"
section: "8"
letter: "p"
url: "/docs/linux/man/8-partx/"
description: "partx – tell the kernel about the presence and numbering of on-disk partitions"
---

<p>partx – tell the kernel about the presence and numbering of on-disk partitions</p> <h2>SYNOPSIS</h2>
<p>partx [-a|-d|-P|-r|-s|-u] [-t type] [-n M:_N_] [-] disk</p><p>partx [-a|-d|-P|-r|-s|-u] [-t type] partition [disk]</p><h2>DESCRIPTION</h2>
<p>Given a device or disk-image, <b>partx</b> tries to parse the partition table and list its contents. It can also tell the kernel to add or remove partitions from its bookkeeping.</p>
<p>The <i>disk</i> argument is optional when a <i>partition</i> argument is provided. To force scanning a partition as if it were a whole disk (for example to list nested subpartitions), use the argument &quot;-&quot; (hyphen-minus). For example:</p> <p>partx --show - /dev/sda3 <br/>
</p> <p>This will see sda3 as a whole-disk rather than as a partition.</p>
<p><b>partx is not an fdisk program</b> - adding and removing partitions does not change the disk, it just tells the kernel about the presence and numbering of on-disk partitions.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--add</b></p>
<p>Add the specified partitions, or read the disk and add all partitions.</p>
<p><b>-b</b>, <b>--bytes</b></p>
<p>Print sizes in bytes rather than in human-readable form.</p><p>By default, sizes are shown in units that are powers of 1024 bytes. The formal abbreviations for these units (KiB, MiB, GiB, ...) are further shortened to just their first letter: K, M, G, ....</p> <p><b>-d</b>, <b>--delete</b></p>
<p>Delete the specified partitions or all partitions. It is not error to remove non-existing partitions, so this option is possible to use together with large <b>--nr</b> ranges without care about the current partitions set on the device.</p>
<p><b>-g</b>, <b>--noheadings</b></p>
<p>Do not print a header line with <b>--show</b> or <b>--raw</b>.</p>
<p><b>-l</b>, <b>--list</b></p>
<p>List the partitions. Note that all numbers are in 512-byte sectors. This output format is DEPRECATED in favour of <b>--show</b>. Do not use it in newly written scripts.</p>
<p><b>-n</b>, <b>--nr</b> <i>M</i><b>:</b><i>N</i></p>
<p>Specify the range of partitions. For backward compatibility also the format <i>M</i><b>-</b><i>N</i> is supported. The range may contain negative numbers, for example <b>--nr -1:-1</b> means the last partition, and <b>--nr -2:-1</b> means the last two partitions. Supported range specifications are:</p><p><i>M</i></p>
<p>Specifies just one partition (e.g. <b>--nr 3</b>).</p>
<p><i>M</i><b>:</b></p>
<p>Specifies the lower limit only (e.g. <b>--nr 2:</b>).</p>
<p><b>:</b><i>N</i></p>
<p>Specifies the upper limit only (e.g. <b>--nr :4</b>).</p>
<p><i>M</i><b>:</b><i>N</i></p>
<p>Specifies the lower and upper limits (e.g. <b>--nr 2:4</b>).</p> <p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Define the output columns to use for <b>--show</b>, <b>--pairs</b> and <b>--raw</b> output. If no output arrangement is specified, then a default set is used. Use <b>--help</b> to get <i>list</i> of all supported columns. This option cannot be combined with the <b>--add</b>, <b>--delete</b>, <b>--update</b> or <b>--list</b> options.</p>
<p><b>--output-all</b></p>
<p>Output all available columns.</p>
<p><b>-P</b>, <b>--pairs</b></p>
<p>List the partitions using the KEY=&quot;value&quot; format.</p>
<p><b>-r</b>, <b>--raw</b></p>
<p>List the partitions using the raw output format.</p>
<p><b>-s</b>, <b>--show</b></p>
<p>List the partitions. The output columns can be selected and rearranged with the <b>--output</b> option. All numbers (except SIZE) are in 512-byte sectors.</p>
<p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Specify the partition table type.</p>
<p><b>--list-types</b></p>
<p>List supported partition types and exit.</p>
<p><b>-u</b>, <b>--update</b></p>
<p>Update the specified partitions.</p>
<p><b>-S</b>, <b>--sector-size</b> <i>size</i></p>
<p>Overwrite default sector size.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Verbose mode.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>ENVIRONMENT</h2>
<p>LIBBLKID_DEBUG=all</p>
<p>enables libblkid debug output.</p> <h2>EXAMPLE</h2>
<p>partx --show /dev/sdb3, partx --show --nr 3 /dev/sdb, partx --show /dev/sdb3 /dev/sdb</p>
<p>All three commands list partition 3 of <i>/dev/sdb</i>.</p>
<p>partx --show - /dev/sdb3</p>
<p>Lists all subpartitions on <i>/dev/sdb3</i> (the device is used as whole-disk).</p>
<p>partx -o START -g --nr 5 /dev/sdb</p>
<p>Prints the start sector of partition 5 on <i>/dev/sdb</i> without header.</p>
<p>partx -o SECTORS,SIZE /dev/sda5 /dev/sda</p>
<p>Lists the length in sectors and human-readable size of partition 5 on <i>/dev/sda</i>.</p>
<p>partx --add --nr 3:5 /dev/sdd</p>
<p>Adds all available partitions from 3 to 5 (inclusive) on <i>/dev/sdd</i>.</p>
<p>partx -d --nr -1: /dev/sdd</p>
<p>Removes the last partition on <i>/dev/sdd</i>.</p> <h2>AUTHORS</h2>
<p><i>Davidlohr Bueso</i> &lt;dave@gnu.org&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p>
<p>The original version was written by <i>Andries E. Brouwer</i> &lt;aeb@cwi.nl&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-addpart/">addpart</a></b>(8), <b><a href="/docs/linux/man/8-delpart/">delpart</a></b>(8), <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/8-parted/">parted</a></b>(8), <b><a href="/docs/linux/man/8-partprobe/">partprobe</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>partx</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
