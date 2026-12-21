---
title: "bits(1)"
name: "bits"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bits/"
description: "bits – convert bit masks or lists from/to various formats"
---

<p>bits – convert bit masks or lists from/to various formats</p> <h2>SYNOPSIS</h2>
<pre><code>bits [-h] [-V] [-w number]
    [mode] [mask|list]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>bits</b> utility converts between bit masks and bit lists. It supports combining multiple masks or lists using bitwise operations.</p> <h2>POSITIONAL ARGUMENTS</h2>
<p><i>mask</i></p>
<p>A set of bits specified as a hexadecimal mask value (for example: <b>0xeec2</b>).</p>
<p><i>list</i></p>
<p>A set of bits specified as a comma-separated list of bit IDs (for example: <b>1,5,29,32</b>).</p>
<p>If no argument is specified, the sets of bits will be read from standard input, one group per line.</p>
<p>Consecutive IDs can be compressed as ranges (for example: <b>5,6,7,8,9,10</b> → <b>5-10</b>).</p>
<p>Optionally, if an argument starts with a comma, it will be parsed as a single hexadecimal mask split in 32-bit groups (for example: <b>,00014000,00000000,00020000</b> → <b>17,78,80</b>).</p>
<p>By default, all groups will be OR’ed together. If a group has one of the prefixes <b>&amp;</b>, <b>^</b>, or <b>~</b>, it will be combined with the resulting mask using a different binary operation:</p>
<p><b>&amp;</b><i>mask</i>|<b>&amp;</b><i>list</i></p>
<p>The group will be combined with a binary AND operation. That is: all bits that are set to 1 in the group AND in the combined groups so far will be preserved as 1. All other bits will be reset to 0.</p>
<p><b>^</b><i>mask</i>|<b>^</b><i>list</i></p>
<p>The group will be combined with a binary XOR operation. That is: all bits that are set to 1 in the group AND to 0 in the combined groups so far (or the other way around) will be set to 1. Bits that are set both to 1 or both to 0 will be reset to 0.</p>
<p><b>~</b><i>mask</i>|<b>~</b><i>list</i></p>
<p>All bits set to 1 in the group will be cleared (reset to 0) in the combined groups so far.</p> <h2>OPTIONS</h2>
<p><b>-w</b> <i>number</i>, <b>--width</b> <i>number</i></p>
<p>The maximum number of bits in the masks handled by <b>bits</b>. The default is <b>8192</b>. Any bit larger than this number will be truncated.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>CONVERSION MODE</h2>
<p>One of the following conversion modes can be specified. If not specified, it defaults to <b>-m</b>, <b>--mask</b>.</p>
<p><b>-b</b>, <b>--binary</b></p>
<p>Print the combined arguments as a binary mask value.</p>
<p><b>-g</b>, <b>--grouped-mask</b></p>
<p>Print the combined arguments as a hexadecimal mask value in 32-bit comma-separated groups.</p>
<p><b>-l</b>, <b>--list</b></p>
<p>Print the combined arguments as a list of bit IDs. Consecutive IDs are compressed to ranges.</p>
<p><b>-m</b>, <b>--mask</b></p>
<p>Print the combined arguments as a hexadecimal mask value (default).</p> <h2>EXAMPLES</h2> <pre>~$ bits --mask 4,5-8 16,30
0x400101f0
~$ bits --list 0xeec2
1,6,7,9-11,13-15
~$ bits --binary 4,5-8 16,30
0b100_0000_0000_0001_0000_0001_1111_0000
~$ bits --list ,00300000,03000000,30000003
0,1,28,29,56,57,84,85
~$ bits --list 1,2,3,4 ~3-10
1,2
~$ bits --list 1,2,3,4 ^3-10
1,2,5-10
~$ bits --grouped-mask 2,22,74,79
8400,00000000,00400004
~$ bits --width 64 --list 2,22,74,79
2,22</pre> <h2>AUTHORS</h2>
<p>Robin Jarry.</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>bits</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
