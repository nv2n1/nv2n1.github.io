---
title: "dump-acct(8)"
name: "dump-acct"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dump-acct/"
description: "dump-acct – print an acct file in human-readable format."
---

<p>dump-acct – print an acct file in human-readable format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>dump-acct [-r|--reverse] [-R|--raw] [--format] version] [--byteswap] [--ahz] hertz] [-n|--num recs] [-h|--help] [ files]</code></pre><h2>DESCRIPTION</h2>
<p><b>dump-acct</b> <i>filename</i> prints a list of all executed processes. This list is written by the kernel which must be compiled with BSD process accounting enabled (Debian kernel image have it already enabled). It must be started with <b>accton</b>(5). Note that on Debian systems, this is ensured via the init script <i>/etc/init.d/acct</i>.</p>
<p>All fields are separated by vertical line. Fields are: <i>command</i>, <i>version</i>, <i>user time</i>, <i>system time</i>, <i>effective time</i>, <i>uid</i>, <i>gid</i>, <i>memory</i>, <i>io</i>, <i>pid</i>, <i>ppid</i>, <i>time</i>. User, system and effective times are ticks per second. One tick is usually 1/50 of a second. The <i>time</i> field shows the start time of the process.</p>
<p>The <b>--raw</b> switch, as well as the <b>--format,</b> <b>--byteswap,</b> and <b>--ahz</b> can be used as a handy format converter.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Prints the usage string and default locations of system files to standard output and exits.</dd> 
<dt><b>-n, --num recs</b></dt> 
<dd>Number of lines to print.</dd> 
<dt><b>-r, --reverse</b></dt> 
<dd>Start printing from last records.</dd> 
<dt><b>-R, --raw</b></dt> 
<dd>Print raw records, not human-readable.</dd> 
<dt><b>--format version</b></dt> 
<dd>Use specified format version to display records.</dd> 
<dt><b>--byteswap</b></dt> 
<dd>Swap bytes endianness when reading records.</dd> 
<dt><b>--ahz</b></dt> 
<dd>Use specified units of time to display data from other kernel versions and architectures.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>acct</i></dt> 
<dd>The system wide process accounting file. See <b><a href="/docs/linux/man/5-acct/">acct</a></b>(5) for further details.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-acct/">acct</a></b>(5), <b>ac</b>(8).</p>
 <h2>AUTHOR</h2>
<p>The GNU accounting utilities were written by Noel Cragg &lt;noel@gnu.ai.mit.edu&gt;.</p>
<p>This manual page was written by Ognyan Kulev &lt;ogi@fmi.uni-sofia.bg&gt; and updated by Daniel Baumann &lt;daniel@debian.org&gt; and Mathieu Trudel &lt;mathieu.tl@gmail.com&gt; for the Debian project (but may be used by others).</p>
