---
title: "zramctl(8)"
name: "zramctl"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zramctl/"
description: "zramctl – set up and control zram devices"
---

<p>zramctl – set up and control zram devices</p> <h2>SYNOPSIS</h2>
<p>Get info:</p><p>zramctl [options]</p><p>Reset zram:</p><p>zramctl -r zramdev...</p><p>Print name of first unused zram device:</p><p>zramctl -f</p><p>Set up a zram device:</p><p>zramctl [-f | zramdev] [-s size] [-t number] [-a algorithm]</p><h2>DESCRIPTION</h2>
<p><b>zramctl</b> is used to quickly set up zram device parameters, to reset zram devices, and to query the status of used zram devices.</p>
<p>If no option is given, all non-zero size zram devices are shown.</p>
<p>Use <b>--help</b> to get an overview of the supported output columns and their descriptions.</p>
<p>Note that <i>zramdev</i> node specified on command line has to already exist. The command <b>zramctl</b> creates a new <i>/dev/zram&lt;N&gt;</i> nodes only when <b>--find</b> option specified. It’s possible (and common) that after system boot <i>/dev/zram&lt;N&gt;</i> nodes are not created yet.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--algorithm lzo</b>|<b>lz4</b>|<b>lz4hc</b>|<b>deflate</b>|<b>842</b>|<b>zstd</b></p>
<p>Set the compression algorithm to be used for compressing data in the zram device.</p><p>The <b>list of supported algorithms could be inaccurate</b> as it depends on the current kernel configuration. A basic overview can be obtained by using the command &quot;cat /sys/block/zram0/comp_algorithm&quot;; however, please note that this list might also be incomplete. This is due to the fact that ZRAM utilizes the Crypto API, and if certain algorithms were built as modules, it becomes impossible to enumerate all of them.</p> <p><b>-b</b>, <b>--bytes</b></p>
<p>Print sizes in bytes, not in human-readable format.</p>
<p><b>-f</b>, <b>--find</b></p>
<p>Find the first unused zram device. If a <b>--size</b> argument is present, then initialize the device.</p>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Do not print a header line in status output.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Define the status output columns to be used. If no output arrangement is specified, then a default set is used. Use <b>--help</b> to get a list of all supported columns.</p><p>The default list of columns may be extended if <i>list</i> is specified in the format <i>+list</i> (e.g., <b>zramctl -o+COMP-RATIO</b>).</p> <p><b>--output-all</b></p>
<p>Output all available columns.</p>
<p><b>-p</b>, <b>--algorithm-params</b> <i>parameter</i>...</p>
<p>Specify the parameters for the selected compression algorithm. For example, <b>level=9 dict=/etc/dictionary</b> sets the compression level and pre-trained dictionary. Parameters are algorithm-specific.</p>
<p><b>-r</b>, <b>--reset</b> <i>zramdev</i>...</p>
<p>Reset the specified zram device(s). The settings of a zram device can be changed only after a reset.</p>
<p><b>--raw</b></p>
<p>Use the raw format for status output.</p>
<p><b>-s</b>, <b>--size</b> <i>size</i></p>
<p>Create a zram device of the specified <i>size</i>. Zram devices are aligned to memory pages; when the requested <i>size</i> is not a multiple of the page size, it will be rounded up to the next multiple. When not otherwise specified, the unit of the <i>size</i> parameter is bytes.</p><p>The <i>size</i> argument may be followed by the multiplicative suffixes KiB (=1024), MiB (=1024*1024), and so on for GiB, TiB, PiB, EiB, ZiB and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;) or the suffixes KB (=1000), MB (=1000*1000), and so on for GB, TB, PB, EB, ZB and YB.</p> <p><b>-t</b>, <b>--streams</b> <i>number</i></p>
<p>Set the maximum number of compression streams that can be used for the device. The default is use all CPUs and one stream for kernels older than 4.6.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>zramctl</b> returns 0 on success, nonzero on failure.</p> <h2>FILES</h2>
<p><i>/dev/zram[0..N]</i></p>
<p>zram block devices</p> <h2>EXAMPLE</h2>
<p>The following commands set up a zram device with a size of one gigabyte and use it as swap device.</p>
 <pre> # zramctl --find --size 1024M
 /dev/zram0
 # mkswap /dev/zram0
 # swapon /dev/zram0
 ...
 # swapoff /dev/zram0
 # zramctl --reset /dev/zram0</pre> <h2>AUTHORS</h2>
<p><i>Timofey Titovets</i> &lt;nefelim4ag@gmail.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i>Linux kernel documentation</i> &lt;https://docs.kernel.org/admin-guide/blockdev/zram.html&gt;</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>zramctl</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
