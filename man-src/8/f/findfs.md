---
title: "findfs(8)"
name: "findfs"
section: "8"
letter: "f"
url: "/docs/linux/man/8-findfs/"
description: "findfs – find a filesystem by label or UUID"
---

<p>findfs – find a filesystem by label or UUID</p> <h2>SYNOPSIS</h2>
<pre><code>findfs TAGNAME=value</code></pre><h2>DESCRIPTION</h2>
<p><b>findfs</b> will search the block devices in the system for a filesystem or partition with the specified tag. The currently supported tags are:</p> <p><b>LABEL=</b><i>label</i></p>
<p>Specifies a filesystem label.</p>
<p><b>UUID=</b><i>uuid</i></p>
<p>Specifies a filesystem UUID.</p>
<p><b>PARTUUID=</b><i>uuid</i></p>
<p>Specifies a partition UUID. Partition identifiers are supported for example for GUID Partition Table (GPT) partition tables.</p>
<p><b>PARTLABEL=</b><i>label</i></p>
<p>Specifies a partition label (name). Partition labels are supported for example for GPT and MAC partition tables.</p>
<p>If the filesystem or partition is found, the device name will be printed on stdout. If the input is not in the format of <i>TAGNAME</i><b>=</b><i>value</i>, then the input will be copied to the output without any modification.</p>
<p>You can get a complete overview about the filesystems and partitions in the system with one of the following commands:</p> <p><b>lsblk --fs</b></p>
<p><b>partx --show</b> <i>disk</i></p>
<p><b>blkid</b> <br/>
</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>success</p>
<p><b>1</b></p>
<p>label or UUID cannot be found</p>
<p><b>2</b></p>
<p>usage error, wrong number of arguments or unknown option</p> <h2>ENVIRONMENT</h2>
<p>LIBBLKID_DEBUG=all</p>
<p>enables libblkid debug output.</p> <h2>AUTHORS</h2>
<p><b>findfs</b> was originally written by <i>Theodore Ts’o</i> &lt;tytso@mit.edu&gt; and re-written for the util-linux package by <i>Karel Zak</i> &lt;kzak@redhat.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8), <b><a href="/docs/linux/man/8-lsblk/">lsblk</a></b>(8), <b><a href="/docs/linux/man/8-partx/">partx</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>findfs</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
