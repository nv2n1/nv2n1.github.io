---
title: "lfs-ladvise(1)"
name: "lfs-ladvise"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-ladvise/"
description: "lfs-ladvise – give file access advices or hints to server."
---

<p>lfs-ladvise – give file access advices or hints to server.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs ladvise</code></td> <td>[<b>--advice</b>|<b>-a</b> <i>ADVICE</i>] [<b>--background</b>|<b>-b</b>] [<b>--start</b>|<b>-s</b> <i>START</i>[<b>kMGT</b>]] {[<b>--end</b>|<b>-e</b> <i>END</i>[<b>kMGT</b>]] | [<b>--length</b>|<b>-l</b> <i>LENGTH</i>[<b>kMGT</b>]]} {[<b>--mode</b>|<b>-m</b> <i>MODE</i>] | [<b>--unset</b>|<b>-u</b>]} <i>FILE</i> ...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Give file access advices or hints to Lustre server side, usually OSS. This lfs command is similar to the Linux <b><a href="/docs/linux/man/2-fadvise64/">fadvise64</a></b>(2) system call and <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2), except it can forward the hints from Lustre clients to remote servers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--advice=</b><i>ADVICE</i></dt> 
<dd>Give advice or hint of type <i>ADVICE</i> Advice types are:</dd> 
<dt><b>willread</b></dt> 
<dd>to prefetch data into server cache</dd> 
<dt><b>dontneed</b></dt> 
<dd>to cleanup data cache on server</dd> 
<dt><b>lockahead</b></dt> 
<dd>to request a lock on a specified extent of a file</dd> 
<dt><b>locknoexpand</b></dt> 
<dd>to disable server side lock expansion for a file</dd> 
<dt><b>-b</b>, <b>--background</b></dt> 
<dd>Enable the advices to be sent and handled asynchronously.</dd> 
<dt><b>-s</b>, <b>--start=</b><i>START_OFFSET</i></dt> 
<dd>File range starts from <i>START_OFFSET.</i></dd> 
<dt><b>-e</b>, <b>--end=</b>END_OFFSET</dt> 
<dd>File range ends at (not including) <i>END_OFFSET.</i> This option may not be specified at the same time as the -l option.</dd> 
<dt><b>-l</b>, <b>--length=</b>LENGTH</dt> 
<dd>File range has length of <i>LENGTH.</i> This option may not be specified at the same time as the -e option.</dd> 
<dt><b>-m</b>, <b>--mode=</b>MODE</dt> 
<dd>Specify the lock <i>MODE.</i> This option is only valid with lockahead advice. Valid modes are: READ, WRITE</dd> 
<dt><b>-u</b>, <b>--unset=</b>UNSET</dt> 
<dd>Unset the previous advice. Currently only valid with locknoexpand advice.</dd>
</dl> <h2>NOTES</h2>
<p>Typically, <b>lfs ladvise</b> forwards the advice to Lustre servers without guaranteeing how and when servers will react to the advice. Actions may or may not be triggered when the advices are received, depending on the type of the advice, whether the backing filesystem type supports that advice, as well as the real-time decision of the affected server-side components.</p>
<p>A typical usage of ladvise is to enable applications and users with external knowledge to intervene in server-side cache management. For example, if a group of different clients are doing small random reads of a file, prefetching pages into OSS cache with big linear reads before the random IO is a net benefit. Fetching that data into each client cache with fadvise() may not be a benefit if any individual client only reads a subset of the file.</p>
<p>The main difference between Linux fadvise() system call and ladvise is that fadvise() is only a client side mechanism that does not pass the advice to the filesystem, while ladvise can send advices or hints to Lustre server sides.</p> <h2>EXAMPLES</h2>
<p>Gives the OST(s) holding the first 1GB of <b>mnt/lustre/file1</b> a hint that the first 1GB of that file will be read soon:</p> <pre><b># lfs ladvise -a willread -s 0 -e 1024M /mnt/lustre/file1</b>
</pre> <p>Gives the OST(s) holding the first 1GB of <b>/mnt/lustre/file1</b> a hint that the first 1GB of file will not be read in the near future, thus the OST(s) could clear the cache of that file in the memory:</p> <pre><b># lfs ladvise -a dontneed -s 0 -e 1G /mnt/lustre/file1</b>
</pre> <p>Request a read lock on the first 1 MiB of /mnt/lustre/file1:</p> <pre><b># lfs ladvise -a lockahead -s 0 -e 1048576 -m READ /mnt/lustre/file1</b>
</pre><p>Request a write lock on the first 4KiB of /mnt/lustre/file1:</p><pre><b># lfs ladvise -a lockahead -s 0 -e 4096 -m WRITE ./file1</b>
</pre><p>Set disable lock expansion on ./file1:</p><pre><b># lfs ladvise -a locknoexpand ./file1</b>
</pre><p>Unset disable lock expansion on ./file1:</p><pre><b># lfs ladvise -a locknoexpand -u ./file1</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs ladvise</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.9.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b><a href="/docs/linux/man/2-fadvise64/">fadvise64</a></b>(2), <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2), <b>llapi_ladvise</b>(3), <b>lustre</b>(7)</p>
