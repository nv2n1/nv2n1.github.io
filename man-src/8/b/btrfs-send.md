---
title: "btrfs-send(8)"
name: "btrfs-send"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-send/"
description: "btrfs-send – generate a stream of changes between two subvolume snapshots"
---

<p>btrfs-send – generate a stream of changes between two subvolume snapshots</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs send [-ve] [-p &lt;parent&gt;] [-c &lt;clone-src&gt;]
    [-f &lt;outfile&gt;] &lt;subvol&gt; [&lt;subvol&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This command will generate a stream of instructions that describe changes between two subvolume snapshots. The stream can be consumed by the <b>btrfs receive</b> command to replicate the sent snapshot on a different filesystem. The command operates in two modes: full and incremental.</p>
<p>All snapshots involved in one send command must be read-only, and this status cannot be changed as long as there's a running send operation that uses the snapshot. Read-only mount of the subvolume is not sufficient, there's no way to guarantee that there won't be any other writable mount of the same subvolume that would potentially write while send would be running.</p>
<p>In the full mode, the entire snapshot data and metadata will end up in the stream.</p>
<p>In the incremental mode (options <i>-p</i> and <i>-c</i>), previously sent snapshots that are available on both the sending and receiving side can be used to reduce the amount of information that has to be sent to reconstruct the sent snapshot on a different filesystem.</p>
<p>The <i>-p &lt;parent&gt;</i> option can be omitted when <i>-c &lt;clone-src&gt;</i> options are given, in which case <b>btrfs send</b> will determine a suitable parent from among the clone sources.</p>
<p>You must not specify clone sources unless you guarantee that these snapshots are exactly in the same state on both sides--both for the sender and the receiver. For implications of changed read-write status of a received snapshot please see section <i>SUBVOLUME FLAGS</i> in <a href="/docs/linux/man/8-btrfs-subvolume/">btrfs-subvolume</a>(8) &lt;&gt;.</p>
<p><b>Options</b></p> <dl> 
<dt><b>-e</b></dt> 
<dd>if sending multiple subvolumes at once, use the new format and omit the <i>end cmd</i> marker in the stream separating the subvolumes</dd> 
<dt><b>-p</b><i> &lt;parent&gt;</i></dt> 
<dd>send an incremental stream from <i>parent</i> to <i>subvol</i></dd> 
<dt><b>-c</b><i> &lt;clone-src&gt;</i></dt> 
<dd>use this snapshot as a clone source for an incremental send (multiple allowed)</dd> 
<dt><b>-f</b><i> &lt;outfile&gt;</i></dt> 
<dd>output is normally written to standard output so it can be, for example, piped to btrfs receive. Use this option to write it to a file instead.</dd> 
<dt><b>--no-data</b></dt> 
<dd>send in <i>NO_FILE_DATA</i> mode <p>The output stream does not contain any file data and thus cannot be used to transfer changes. This mode is faster and is useful to show the differences in metadata.</p> </dd> 
<dt><b>--proto</b><i> &lt;N&gt;</i></dt> 
<dd>use send protocol version N <p>The default is 1, which was the original protocol version. Version 2 encodes file data slightly more efficiently; it is also required for sending compressed data directly (see <i>--compressed-data</i>). Version 2 requires at least btrfs-progs 6.0 on both the sender and receiver and at least Linux 6.0 on the sender. Passing 0 means to use the highest version supported by the running kernel.</p> </dd> 
<dt><b>--compressed-data</b></dt> 
<dd>send data that is compressed on the filesystem directly without decompressing it <p>If the receiver supports the <i>BTRFS_IOC_ENCODED_WRITE</i> ioctl (added in Linux 6.0), it can also write it directly without decompressing it. Otherwise, the receiver will fall back to decompressing it and writing it normally.</p> <p>This requires protocol version 2 or higher. If <i>--proto</i> was not used, then <i>--compressed-data</i> implies <i>--proto 2</i>.</p> </dd>
</dl><dl> 
<dt><b>-q|--quiet</b></dt> 
<dd>(deprecated) alias for global <i>-q</i> option</dd> 
<dt><b>-v|--verbose</b></dt> 
<dd>(deprecated) alias for global <i>-v</i> option</dd>
</dl><p><b>Global options</b></p> <dl> 
<dt><b>-q|--quiet</b></dt> 
<dd>suppress all messages except errors</dd> 
<dt><b>-v|--verbose</b></dt> 
<dd>increase output verbosity, print generated commands in a readable form</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>btrfs send</b> returns a zero exit status if it succeeds. Non zero is returned in case of failure.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-btrfs-receive/">btrfs-receive</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-subvolume/">btrfs-subvolume</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>
