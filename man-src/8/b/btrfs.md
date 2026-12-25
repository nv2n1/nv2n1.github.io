---
title: "btrfs(8)"
name: "btrfs"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs/"
description: "btrfs – a toolbox to manage btrfs filesystems"
---

<p>btrfs – a toolbox to manage btrfs filesystems</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs [global options] &lt;group&gt; [&lt;group&gt;...]
    &lt;command&gt; [options] [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>btrfs</b> utility is a toolbox for managing btrfs filesystems. There are command groups to work with subvolumes, devices, for whole filesystem or other specific actions. See section COMMANDS.</p>
<p>There are also standalone tools for some tasks like <a href="/docs/linux/man/8-btrfs-convert/">btrfs-convert</a>(8) &lt;&gt; or <a href="/docs/linux/man/8-btrfstune/">btrfstune</a>(8) &lt;&gt; that were separate historically and/or haven't been merged to the main utility. See section STANDALONE TOOLS for more details.</p>
<p>For other topics (mount options, etc) please refer to the separate manual page <a href="/docs/linux/man/5-btrfs/">btrfs</a>(5) &lt;&gt;.</p> <h2>COMMAND SYNTAX</h2>
<p>Any command name can be shortened so long as the shortened form is unambiguous, however, it is recommended to use full command names in scripts. All command groups have their manual page named <b>btrfs-&lt;group&gt;</b>.</p>
<p>For example: it is possible to run <b>btrfs sub snaps</b> instead of <b>btrfs subvolume snapshot</b>. But <b>btrfs file s</b> is not allowed, because <b>file s</b> may be interpreted both as <b>filesystem show</b> and as <b>filesystem sync</b>.</p>
<p>If the command name is ambiguous, the list of conflicting options is printed.</p>
<p><i>Sizes</i>, both upon input and output, can be expressed in either SI or IEC-I units (see <a href="/docs/linux/man/1-numfmt/">numfmt</a>(1) &lt;https://man7.org/linux/man-pages/man1/numfmt.1.html&gt;) with the suffix <i>B</i> appended. All numbers will be formatted according to the rules of the <i>C</i> locale (ignoring the shell locale, see <a href="/docs/linux/man/7-locale/">locale</a>(7) &lt;https://man7.org/linux/man-pages/man7/locale.7.html&gt;).</p>
<p>For an overview of a given command use <b>btrfs command --help</b> or <b>btrfs [command...] help --full</b> to print all available options for all commands.</p>
<p>There are global options that are passed between <i>btrfs</i> and the <i>group</i> name and affect behaviour not specific to the command, e.g. verbosity or the type of the output:</p> 
<pre>btrfs -q subvolume create ...
btrfs --dry-run subvolume create ...
</pre>
<dl> 
<dt><b>--format</b><i> &lt;format&gt;</i></dt> 
<dd>if supported by the command, print subcommand output in that format (text, json)</dd>
</dl><dl> 
<dt><b>-v|--verbose</b></dt> 
<dd>increase verbosity of the subcommand</dd> 
<dt><b>-q|--quiet</b></dt> 
<dd>print only errors</dd>
</dl><dl> 
<dt><b>--log</b><i> &lt;level&gt;</i></dt> 
<dd>set log level (default, info, verbose, debug, quiet)</dd>
</dl><p>The remaining options are relevant only for the main tool:</p> <dl> 
<dt><b>--help</b></dt> 
<dd>print condensed help for all subcommands</dd> 
<dt><b>--version</b></dt> 
<dd>print version string</dd>
</dl><h2>COMMANDS</h2> <dl> 
<dt><b>balance</b></dt> 
<dd>Balance btrfs filesystem chunks across single or several devices. See <a href="/docs/linux/man/8-btrfs-balance/">btrfs-balance</a>(8) &lt;&gt; for details.</dd> 
<dt><b>check</b></dt> 
<dd>Do off-line check on a btrfs filesystem. See <a href="/docs/linux/man/8-btrfs-check/">btrfs-check</a>(8) &lt;&gt; for details.</dd> 
<dt><b>device</b></dt> 
<dd>Manage devices managed by btrfs, including add/delete/scan and so on. See <a href="/docs/linux/man/8-btrfs-device/">btrfs-device</a>(8) &lt;&gt; for details.</dd> 
<dt><b>filesystem</b></dt> 
<dd>Manage a btrfs filesystem, including label setting/sync and so on. See <a href="/docs/linux/man/8-btrfs-filesystem/">btrfs-filesystem</a>(8) &lt;&gt; for details.</dd> 
<dt><b>inspect-internal</b></dt> 
<dd>Debug tools for developers/hackers. See <a href="/docs/linux/man/8-btrfs-inspect-internal/">btrfs-inspect-internal</a>(8) &lt;&gt; for details.</dd> 
<dt><b>property</b></dt> 
<dd>Get/set a property from/to a btrfs object. See <a href="/docs/linux/man/8-btrfs-property/">btrfs-property</a>(8) &lt;&gt; for details.</dd> 
<dt><b>qgroup</b></dt> 
<dd>Manage quota group(qgroup) for btrfs filesystem. See <a href="/docs/linux/man/8-btrfs-qgroup/">btrfs-qgroup</a>(8) &lt;&gt; for details.</dd> 
<dt><b>quota</b></dt> 
<dd>Manage quota on btrfs filesystem like enabling/rescan and etc. See <a href="/docs/linux/man/8-btrfs-quota/">btrfs-quota</a>(8) &lt;&gt; and <a href="/docs/linux/man/8-btrfs-qgroup/">btrfs-qgroup</a>(8) &lt;&gt; for details.</dd> 
<dt><b>receive</b></dt> 
<dd>Receive subvolume data from stdin/file for restore and etc. See <a href="/docs/linux/man/8-btrfs-receive/">btrfs-receive</a>(8) &lt;&gt; for details.</dd> 
<dt><b>replace</b></dt> 
<dd>Replace btrfs devices. See <a href="/docs/linux/man/8-btrfs-replace/">btrfs-replace</a>(8) &lt;&gt; for details.</dd> 
<dt><b>rescue</b></dt> 
<dd>Try to rescue damaged btrfs filesystem. See <a href="/docs/linux/man/8-btrfs-rescue/">btrfs-rescue</a>(8) &lt;&gt; for details.</dd> 
<dt><b>restore</b></dt> 
<dd>Try to restore files from a damaged btrfs filesystem. See <a href="/docs/linux/man/8-btrfs-restore/">btrfs-restore</a>(8) &lt;&gt; for details.</dd> 
<dt><b>scrub</b></dt> 
<dd>Scrub a btrfs filesystem. See <a href="/docs/linux/man/8-btrfs-scrub/">btrfs-scrub</a>(8) &lt;&gt; for details.</dd> 
<dt><b>send</b></dt> 
<dd>Send subvolume data to stdout/file for backup and etc. See <a href="/docs/linux/man/8-btrfs-send/">btrfs-send</a>(8) &lt;&gt; for details.</dd> 
<dt><b>subvolume</b></dt> 
<dd>Create/delete/list/manage btrfs subvolume. See <a href="/docs/linux/man/8-btrfs-subvolume/">btrfs-subvolume</a>(8) &lt;&gt; for details.</dd>
</dl><h2>STANDALONE TOOLS</h2>
<p>New functionality could be provided using a standalone tool. If the functionality proves to be useful, then the standalone tool is declared obsolete and its functionality is copied to the main tool. Obsolete tools are removed after a long (years) depreciation period.</p>
<p>Tools that are still in active use without an equivalent in <b>btrfs</b>:</p> <dl> 
<dt><b>btrfs-convert</b></dt> 
<dd>in-place conversion from ext2/3/4 filesystems to btrfs</dd> 
<dt><b>btrfstune</b></dt> 
<dd>tweak some filesystem properties on a unmounted filesystem</dd> 
<dt><b>btrfs-select-super</b></dt> 
<dd>rescue tool to overwrite primary superblock from a spare copy</dd> 
<dt><b>btrfs-find-root</b></dt> 
<dd>rescue helper to find tree roots in a filesystem</dd>
</dl><p>For space-constrained environments, it's possible to build a single binary with functionality of several standalone tools. This is following the concept of busybox where the file name selects the functionality. This works for symlinks or hardlinks. The full list can be obtained by <b>btrfs help --box</b>.</p> <h2>EXIT STATUS</h2>
<p><b>btrfs</b> returns a zero exit status if it succeeds. Non zero is returned in case of failure.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-btrfs/">btrfs</a>(5) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-balance/">btrfs-balance</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-check/">btrfs-check</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-convert/">btrfs-convert</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-device/">btrfs-device</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-filesystem/">btrfs-filesystem</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-inspect-internal/">btrfs-inspect-internal</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-property/">btrfs-property</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-qgroup/">btrfs-qgroup</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-quota/">btrfs-quota</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-receive/">btrfs-receive</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-replace/">btrfs-replace</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-rescue/">btrfs-rescue</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-restore/">btrfs-restore</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-scrub/">btrfs-scrub</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-send/">btrfs-send</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-subvolume/">btrfs-subvolume</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfstune/">btrfstune</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>
