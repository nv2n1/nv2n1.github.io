---
title: "mkfs(8)"
name: "mkfs"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkfs/"
description: "mkfs – build a Linux filesystem"
---

<p>mkfs – build a Linux filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>mkfs [options] [-t type] [fs-options]
    device [size]</code></pre><h2>DESCRIPTION</h2>
<p><b>This mkfs frontend is deprecated in favour of filesystem specific mkfs.&lt;type&gt; utils.</b></p>
<p><b>mkfs</b> is used to build a Linux filesystem on a device, usually a hard disk partition. The <i>device</i> argument is either the device name (e.g., <i>/dev/hda1</i>, <i>/dev/sdb2</i>), or a regular file that shall contain the filesystem. The <i>size</i> argument is the number of blocks to be used for the filesystem.</p>
<p>The exit status returned by <b>mkfs</b> is 0 on success and 1 on failure.</p>
<p>In actuality, <b>mkfs</b> is simply a front-end for the various filesystem builders (<b>mkfs.</b><i>fstype</i>) available under Linux. The filesystem-specific builder is searched for via your <b>PATH</b> environment setting only. Please see the filesystem-specific builder manual pages for further details.</p> <h2>OPTIONS</h2>
<p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Specify the <i>type</i> of filesystem to be built. If not specified, the default filesystem type (currently ext2) is used.</p>
<p><i>fs-options</i></p>
<p>Filesystem-specific options to be passed to the real filesystem builder.</p>
<p><b>-V</b>, <b>--verbose</b></p>
<p>Produce verbose output, including all filesystem-specific commands that are executed. Specifying this option more than once inhibits execution of any filesystem-specific commands. This is really only useful for testing.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit. (Option <b>-V</b> will display version information only when it is the only parameter, otherwise it will work as <b>--verbose</b>.)</p> <h2>BUGS</h2>
<p>All generic options must precede and not be combined with filesystem-specific options. Some filesystem-specific programs do not automatically detect the device size and require the <i>size</i> parameter to be specified.</p> <h2>AUTHORS</h2>
<p><i>David Engel</i> &lt;david@ods.com&gt;, <i>Fred N. van Kempen</i> &lt;waltje@uwalt.nl.mugnet.org&gt;, <i>Ron Sommeling</i> &lt;sommel@sci.kun.nl&gt;.</p>
<p>The manual page was shamelessly adapted from Remy Card’s version for the ext2 filesystem.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-fs/">fs</a></b>(5), <b><a href="/docs/linux/man/8-badblocks/">badblocks</a></b>(8), <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8), <b><a href="/docs/linux/man/8-mkdosfs/">mkdosfs</a></b>(8), <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8), <b>mkfs.bfs</b>(8), <b>mkfs.ext2</b>(8), <b>mkfs.ext3</b>(8), <b>mkfs.ext4</b>(8), <b>mkfs.minix</b>(8), <b>mkfs.msdos</b>(8), <b>mkfs.vfat</b>(8), <b>mkfs.xfs</b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>mkfs</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
