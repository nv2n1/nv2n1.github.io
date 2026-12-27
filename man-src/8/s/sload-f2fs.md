---
title: "sload.f2fs(8)"
name: "sload-f2fs"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sload-f2fs/"
description: "sload.f2fs – load directories and files into the device directly"
---

<p>sload.f2fs – load directories and files into the device directly</p> <h2>SYNOPSIS</h2>
<pre><code>sload.f2fs [ -f source-directory-path ] [ -t mount-point ] [ -d debugging-level ] [ -P ] [ -c [ -L log-of-blocks-per-cluster ] [ -a compression-algorithm ] [ -x file-extension-to-exclude-from-compression | -i file-extension-to-include-for-compression ] [ -m minimum-compressed-blocks-per-cluster ] [ -r ] ] device</code></pre><h2>DESCRIPTION</h2>
<p><b>sload.f2fs</b> is used to load directories and files into a disk partition, or an F2FS image (file). <i>device</i> could a special file corresponding to the device (e.g. <i>/dev/sdXX</i>), or an F2FS image file.</p>

<p>The exit code returned by <b>sload.f2fs</b> is 0 on success and -1 on failure.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> source-directory-path</i></dt> 
<dd>Specify the source directory path to be loaded.</dd> 
<dt><b>-t</b><i> mount-point-path</i></dt> 
<dd>Specify the mount point path in the partition to load.</dd> 
<dt><b>-d</b><i> debug-level</i></dt> 
<dd>Specify the level of debugging options. The default number is 0, which shows basic debugging messages.</dd> 
<dt><b>-P</b></dt> 
<dd>Preserve owner: user and group. The user and group of the source files will be taken into account.</dd> 
<dt><b>-c</b></dt> 
<dd>Enable a cluster-based file compression. The file would be chopped into clusters, and each cluster is compressed independently.</dd> 
<dt><b>-L</b><i> log-of-blocks-per-cluster</i></dt> 
<dd>Specify cluster size in power of two blocks. The minimum value is 2 (4 blocks, default). The maximum value is 8 (256 blocks). Note that a block contains 4096 bytes. This option must be used with option <b>-c</b>.</dd> 
<dt><b>-a</b><i> compression-algorithm</i></dt> 
<dd>Choose the algorithm for compression. Available options are: lzo, lz4 (default). This option must be used with option <b>-c</b>.</dd> 
<dt><b>-i</b><i> file-extension-to-include-for-compression</i></dt> 
<dd>Specify a file extension to include for the compression. To specify multiple file extensions, use multiple option <b>-i</b>'s. Files having one of the listed extensions will be compressed. This option must be used with option <b>-c</b>.</dd> 
<dt><b>-x</b><i> file-extension-to-exclude-from-compression</i></dt> 
<dd>Specify a file extension to exclude from compression. To specify multiple file extensions, use multiple option <b>-x</b>'s. Files having one of the listed extensions won't be compressed. This option must be used with option <b>-c</b>.</dd> 
<dt><b>-m</b><i> minimum-compressed-blocks-per-cluster</i></dt> 
<dd>Specify a minimum block count saved (by compression) per cluster. The minimum value is 1 (default). Maximum value is the cluster size in blocks minus 1. If compression of a cluster fails to save at least the minimum compressed block count given by the option, the cluster will not be compressed. This option must be used with option <b>-c</b>.</dd> 
<dt><b>-r</b></dt> 
<dd>Specify read-only flag for the compressed files. It allows filesystem to release compressed space to the users, since, without this option, filesystem should keep the space for future file updates. This option must be used with option <b>-c</b>.  </dd>
</dl> <h2>NOTES</h2>
<p>If neither <b>-i</b> nor <b>-x</b> is used, all files will be compressed. Obviously, option <b>-i</b> and <b>-x</b> can not be used together.</p>
 <h2>AUTHOR</h2>
<p>This version of <b>sload.f2fs</b> has been contributed by Hou Pengyang &lt;houpengyang@huawei.com&gt;, Liu Shuoran &lt;liushuoran@huawei.com&gt;, Jaegeuk Kim &lt;jaegeuk@kernel.org&gt;, Robin Hsu &lt;robinhsu@google.com&gt;</p> <h2>AVAILABILITY</h2>
<p><b>sload.f2fs</b> is available from &lt;git://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs-tools.git&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mkfs.f2fs(8),</b> <b><a href="/docs/linux/man/8-fsck-f2fs/">fsck.f2fs</a>(8),</b> <b><a href="/docs/linux/man/8-dump-f2fs/">dump.f2fs</a>(8),</b> <b><a href="/docs/linux/man/8-defrag-f2fs/">defrag.f2fs</a>(8),</b> <b>resize.f2fs(8).</b></p>
