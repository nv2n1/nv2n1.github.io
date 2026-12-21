---
title: "isosize(8)"
name: "isosize"
section: "8"
letter: "i"
url: "/docs/linux/man/8-isosize/"
description: "isosize – output the length of an iso9660 filesystem"
---

<p>isosize – output the length of an iso9660 filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>isosize [options] iso9660_image_file</code></pre><h2>DESCRIPTION</h2>
<p>This command outputs the length of an iso9660 filesystem that is contained in the specified file. This file may be a normal file or a block device (e.g. <i>/dev/hdd</i> or <i>/dev/sr0</i>). In the absence of any options (and errors), it will output the size of the iso9660 filesystem in bytes. This can now be a large number (&gt;&gt; 4 GB).</p> <h2>OPTIONS</h2>
<p><b>-x</b>, <b>--sectors</b></p>
<p>Show the block count and block size in human-readable form. The output uses the term &quot;sectors&quot; for &quot;blocks&quot;.</p>
<p><b>-d</b>, <b>--divisor</b> <i>number</i></p>
<p>Only has an effect when <b>-x</b> is not given. The value shown (if no errors) is the iso9660 file size in bytes divided by <i>number</i>. So if <i>number</i> is the block size then the shown value will be the block count.</p><p>The size of the file (or block device) holding an iso9660 filesystem can be marginally larger than the actual size of the iso9660 filesystem. One reason for this is that cd writers are allowed to add &quot;run out&quot; sectors at the end of an iso9660 image.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>success</p>
<p><b>1</b></p>
<p>generic failure, such as invalid usage</p>
<p><b>32</b></p>
<p>all failed</p>
<p><b>64</b></p>
<p>some failed</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>isosize</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
