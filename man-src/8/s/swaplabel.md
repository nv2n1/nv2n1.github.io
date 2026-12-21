---
title: "swaplabel(8)"
name: "swaplabel"
section: "8"
letter: "s"
url: "/docs/linux/man/8-swaplabel/"
description: "swaplabel – print or change the label or UUID of a swap area"
---

<p>swaplabel – print or change the label or UUID of a swap area</p> <h2>SYNOPSIS</h2>
<pre><code>swaplabel [-L label] [-U UUID]
    device</code></pre><h2>DESCRIPTION</h2>
<p><b>swaplabel</b> will display or change the label or UUID of a swap partition located on <i>device</i> (or regular file).</p>
<p>If the optional arguments <b>-L</b> and <b>-U</b> are not given, <b>swaplabel</b> will simply display the current swap-area label and UUID of <i>device</i>.</p>
<p>If an optional argument is present, then <b>swaplabel</b> will change the appropriate value on <i>device</i>. These values can also be set during swap creation using <b><a href="/docs/linux/man/8-mkswap/">mkswap</a></b>(8). The <b>swaplabel</b> utility allows changing the label or UUID on an actively used swap device.</p> <h2>OPTIONS</h2>
<p><b>-L</b>, <b>--label</b> <i>label</i></p>
<p>Specify a new <i>label</i> for the device. Swap partition labels can be at most 16 characters long. If <i>label</i> is longer than 16 characters, <b>swaplabel</b> will truncate it and print a warning message.</p>
<p><b>-U</b>, <b>--uuid</b> <i>UUID</i></p>
<p>Specify a new <i>UUID</i> for the device. The <i>UUID</i> must be in the standard 8-4-4-4-12 character format, such as is output by <b><a href="/docs/linux/man/1-uuidgen/">uuidgen</a></b>(1).</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>ENVIRONMENT</h2>
<p>LIBBLKID_DEBUG=all</p>
<p>enables libblkid debug output.</p> <h2>AUTHORS</h2>
<p><b>swaplabel</b> was written by <i>Jason Borden</i> &lt;jborden@bluehost.com&gt; and <i>Karel Zak</i> &lt;kzak@redhat.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-uuidgen/">uuidgen</a></b>(1), <b><a href="/docs/linux/man/8-mkswap/">mkswap</a></b>(8), <b><a href="/docs/linux/man/8-swapon/">swapon</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>swaplabel</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
