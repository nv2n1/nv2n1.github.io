---
title: "mkfs.erofs(1)"
name: "mkfs-erofs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkfs-erofs/"
description: "mkfs.erofs – tool to create an EROFS filesystem"
---

<p>mkfs.erofs – tool to create an EROFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>mkfs.erofs [OPTIONS] DESTINATION SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>EROFS is a new enhanced lightweight linux read-only filesystem with modern designs (eg. no buffer head, reduced metadata, inline xattrs/data, etc.) for scenarios which need high-performance read-only requirements, e.g. Android OS for smartphones and LIVECDs.</p>
<p>It also provides fixed-sized output compression support, which improves storage density, keeps relatively higher compression ratios, which is more useful to achieve high performance for embedded devices with limited memory since it has unnoticable memory overhead and page cache thrashing.</p>
<p>mkfs.erofs is used to create such EROFS filesystem <i>DESTINATION</i> image file from various <i>SOURCE</i>, where <i>SOURCE</i> can be:</p> <ul> <li>a local directory</li> <li>a (compressed) tarball</li> <li>an S3 bucket or a prefix within it</li> <li>an OCI image reference</li> <li>other EROFS image(s), see <i>REBUILD MODE</i> below</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b </b><i>block-size</i></dt> 
<dd>Set the fundamental block size of the filesystem in bytes. In other words, specify the smallest amount of data that can be accessed at a time. The default is the system page size. It cannot be less than 512 bytes.</dd> 
<dt><b>-C </b><i>max-pcluster-size</i></dt> 
<dd>Specify the maximum size of compress physical cluster in bytes. This may cause the big pcluster feature to be enabled (Linux 5.13+).</dd> 
<dt><b>-m </b><i>#[:<i>compression-algorithm</i>]</i></dt> 
<dd>Enable metadata compression with #-byte clusters in a metabox inode (Linux 6.17+); optionally specify a compression algorithm (defaults to data compression algorithm if omitted).</dd> 
<dt><b>--MZ[=&lt;0|[id]&gt;]</b></dt> 
<dd>Put inode metadata ('i') and/or directory data ('d') into the separate metadata zone. This improves spatial locality of metadata layout within the image, which is beneficial for metadata access if the storage has long I/O latencies.</dd> 
<dt><b>-x </b><i>#</i></dt> 
<dd>Limit how many xattrs will be inlined. The default is 2.</dd> 
<dt><b>-z </b><i>compression-algorithm</i><b>[,</b><i>#</i><b>][:</b><i>...</i><b>]</b></dt> 
<dd>Set a primary algorithm for data compression, which can be set with an optional compression level. Alternative algorithms could be specified and separated by colons. See the output of <b>mkfs.erofs --help</b> for a listing of the algorithms that <b>mkfs.erofs</b> is compiled with and what their respective level ranges are.</dd> 
<dt><b>--zD[=&lt;0|1&gt;]</b></dt> 
<dd>Used to enable directory compression: 0=disable, 1=enable. If the optional argument is omitted, directory compression is enabled by default.</dd> 
<dt><b>-d </b><i>#</i></dt> 
<dd>Specify the level of debugging messages. The default is 2, which shows basic warning messages. Disables storing xattrs if &lt; 0.</dd> 
<dt><b>-E </b><i>[^]extended-option</i><b>[,</b><i>...</i><b>]</b></dt> 
<dd>Set extended options for the filesystem. Extended options are comma separated, and may take an extra argument using the equals ('=') sign. To disable a feature, usually prefix the extended option name with a caret ('^') character. The following extended options are supported:</dd>
</dl> <dl> 
<dt><b>48bit</b></dt> 
<dd>Enable 48-bit block addressing and encoded extents to support larger filesystem images and byte-oriented data compression mainly for Zstandard. (Linux 6.15+)</dd> 
<dt><b>all-fragments</b></dt> 
<dd>Forcely record the whole files into a special inode for better compression and it may take an argument as the pcluster size of the packed inode in bytes. (Linux 6.1+)</dd> 
<dt><b>dedupe</b></dt> 
<dd>Enable global compressed data deduplication to minimize duplicated data in the filesystem. May further reduce image size when used with <b>-E fragments</b>. (Linux 6.1+)</dd> 
<dt><b>dot-omitted</b></dt> 
<dd>Omit the &quot;.&quot; (dot) directory entry in all directories to reduce metadata overhead (Linux 6.15+). It will also enable <b>48bit</b> on-disk layout.</dd> 
<dt><b>force-inode-compact</b></dt> 
<dd>Force generation of compact (32-byte) inodes.</dd> 
<dt><b>force-inode-extended</b></dt> 
<dd>Force generation of extended (64-byte) inodes.</dd> 
<dt><b>force-inode-blockmap</b></dt> 
<dd>Force generation of inode chunk format as a 4-byte block address array.</dd> 
<dt><b>force-chunk-indexes</b></dt> 
<dd>Forcely generate inode chunk format as an 8-byte chunk index (with device ID).</dd> 
<dt><b>[^]fragdedupe[=</b><i>&lt;inode|full&gt;</i><b>]</b></dt> 
<dd>Set the mode for fragment data deduplication. It's effective only when <i>-E(all)-fragments</i> is used together. If a caret ('^') character is set, fragment data deduplication is disabled.</dd>
</dl> <dl> 
<dt><i>inode</i></dt> 
<dd>Deduplicate fragment data only when the inode data is identical. This option will result in faster image generation with the current codebase</dd> 
<dt><i>full</i></dt> 
<dd>Always deduplicate fragment data if possible</dd>
</dl> <dl> 
<dt><b>fragments[=</b><i>size</i><b>]</b></dt> 
<dd>Pack the tail part (pcluster) of compressed files, or entire files, into a special inode for smaller image sizes, and it may take an argument as the pcluster size of the packed inode in bytes. (Linux 6.1+)</dd> 
<dt><b>^inline_data</b></dt> 
<dd>Don't inline regular files. It's typically useful to enable FSDAX (Linux 5.15+) for those images, however, there could be other use cases too.</dd> 
<dt><b>legacy-compress (obsolete; should not be used in daily use)</b></dt> 
<dd>Disable &quot;compacted indexes&quot; on-disk layout.</dd> 
<dt><b>nosbcrc</b></dt> 
<dd>Disable filesystem superblock checksum explicitly.</dd> 
<dt><b>plain-xattr-prefixes</b></dt> 
<dd>Store long extended attribute name prefixes directly on disk rather than in special inodes. By default, long xattr name prefixes are placed in metabox_inode (if metabox is enabled) or packed_inode (if fragments is enabled). This option forces them to be stored as plain on-disk structures.</dd> 
<dt><b>xattr-name-filter</b></dt> 
<dd>Enable a name filter for extended attributes to optimize negative lookups. (Linux 6.6+).</dd> 
<dt><b>ztailpacking</b></dt> 
<dd>Pack the tail part (pcluster) of compressed files into its metadata to save more space and the tail part I/O. (Linux 5.17+)</dd>
</dl> <dl> 
<dt><b>-L </b><i>volume-label</i></dt> 
<dd>Set the volume label for the filesystem to <i>volume-label</i>. The maximum length of the volume label is 15 bytes.</dd> 
<dt><b>-T </b><i>#</i></dt> 
<dd>Specify a UNIX timestamp for image creation time for reproducible builds. If <i>--mkfs-time</i> is not specified, it will behave as <i>--all-time</i>: setting all files to the specified UNIX timestamp instead of using the modification times of the source files.</dd> 
<dt><b>-U </b><i>UUID</i></dt> 
<dd>Set the universally unique identifier (UUID) of the filesystem to <i>UUID</i>. The format of the UUID is a series of hex digits separated by hyphens, like this: &quot;c1b9d5a2-f162-11cf-9ece-0020afc76f16&quot;. The <i>UUID</i> parameter may also be one of the following:</dd>
</dl> <dl> 
<dt><i>clear</i></dt> 
<dd>clear the file system UUID</dd> 
<dt><i>random</i></dt> 
<dd>generate a new randomly-generated UUID</dd>
</dl> <dl> 
<dt><b>--all-root</b></dt> 
<dd>Make all files owned by root.</dd> 
<dt><b>--all-time</b></dt> 
<dd>(used together with <b>-T</b>) set all files to the fixed timestamp. This is the default.</dd> 
<dt><b>--async-queue-limit=</b><i>#</i></dt> 
<dd>Specify the maximum number of entries in the multi-threaded job queue.</dd> 
<dt><b>--aufs</b></dt> 
<dd>Replace aufs special files with overlayfs metadata.</dd> 
<dt><b>--blobdev </b><i>file</i></dt> 
<dd>Specify an extra blob device to store chunk-based data.</dd> 
<dt><b>--chunksize </b><i>#</i></dt> 
<dd>Generate chunk-based files with #-byte chunks.</dd> 
<dt><b>--clean=</b><i>MODE</i></dt> 
<dd>Run full clean build with the given <i>MODE</i>, which could be one of <b>data</b>, <b>rvsp</b>, or <b>0</b>. <p>If <b>--clean</b> is specified without an explicit value, it is treated as <b>--clean=data</b>.</p> <p><b>data</b>: Import complete file data from the source into the destination image, creating a fully self-contained EROFS image. This mode is useful when you need a standalone image that doesn't depend on external blob devices.</p> <p><b>rvsp</b>: Reserve space for file data in the destination image without copying the actual content. The file data will need to be filled in later through other means. This is useful for creating sparse images or when the actual data will be populated separately.</p> <p><b>0</b>:Fill all inode data with zeros.</p> <p>The current source-specific support for <i>MODE</i>:</p> </dd>
</dl> <dl> 
<dt><i>Local directory source</i></dt> 
<dd>Only <b>data</b> is supported. <b>rvsp</b> and <b>0</b> will be ignored.</dd> 
<dt><i>Tar source (<b>--tar</b>)</i></dt> 
<dd><b>data</b> and <b>rvsp</b> are supported. <b>0</b> will be ignored. Note that <b>rvsp</b> takes precedence over <b>--tar=i</b> or <b>--tar=headerball</b>.</dd> 
<dt><i>Rebuild mode</i></dt> 
<dd><b>data</b> and <b>rvsp</b> are supported.</dd> 
<dt><i>S3 source (<b>--s3</b>)</i></dt> 
<dd><b>data</b> and <b>0</b> are supported.</dd> 
<dt><i>OCI source (<b>--oci</b>)</i></dt> 
<dd>Only <b>data</b> is supported.</dd>
</dl> <dl> 
<dt><b>--compress-hints=</b><i>file</i></dt> 
<dd>Apply a per-file compression strategy. Each line in <i>file</i> is defined by tokens separated by spaces in the following form. Optionally, instead of the given primary algorithm, alternative algorithms can be specified with <i>algorithm-index</i> explicitly:</dd>
</dl>
<p>&lt;pcluster-size-in-bytes&gt; [algorithm-index] &lt;match-pattern&gt;</p>
<dl> 
 
<dd><i>match-pattern</i>s are extended regular expressions, matched against absolute paths within the output filesystem, with no leading /.</dd>
</dl>
<dl> 
<dt><b>--dsunit=</b><i>#</i></dt> 
<dd>Align all data block addresses to multiples of #. <p>If <i>--dsunit</i> and <i>--chunksize</i> are both set, <i>--dsunit</i> will be ignored if it is larger than <i>--chunksize</i>.</p> <p>If <i>--dsunit</i> is larger, it spans multiple chunks, for example: <i>-b 4096</i>, <i>--dsunit 512</i> (2MiB), <i>--chunksize 4096</i></p> <p>Once a chunk is deduplicated, all subsequent chunks will no longer be aligned. For optimal performance, it is recommended to set <i>--dsunit</i> to the same value as <i>--chunksize</i>:</p> <p>E.g. <i>-b</i> 4096, <i>--dsunit 512</i> (2MiB), <i>--chunksize $((4096*512))</i></p>  </dd> 
<dt><b>--exclude-path=</b><i>path</i></dt> 
<dd>Ignore file that matches the exact literal path. You may give multiple <b>--exclude-path</b> options.</dd> 
<dt><b>--exclude-regex=</b><i>regex</i></dt> 
<dd>Ignore files that match the given extended regular expression. You may give multiple <b>--exclude-regex</b> options.</dd> 
<dt><b>--file-contexts=</b><i>file</i></dt> 
<dd>Read SELinux label configuration/overrides from <i>file</i> in the <b>selinux_file</b>(5) format.</dd> 
<dt><b>--force-uid=</b><i>UID</i></dt> 
<dd>Set all file UIDs to <i>UID</i>.</dd> 
<dt><b>--force-gid=</b><i>GID</i></dt> 
<dd>Set all file GIDs to <i>GID</i>.</dd> 
<dt><b>--fsalignblks=</b><i>#</i></dt> 
<dd>Specify the alignment of the primary device size (usually the filesystem size) in blocks.</dd> 
<dt><b>--gid-offset=</b><i>GIDOFFSET</i></dt> 
<dd>Add <i>GIDOFFSET</i> to all file GIDs. When this option is used together with <b>--force-gid</b>, the final file gids are set to <i>GID</i> + <i>GID-OFFSET</i>.</dd> 
<dt><b>--gzinfo[=</b><i>file</i><b>]</b></dt> 
<dd>(used together with <i>--tar</i>) Generate AWS SOCI-compatible zinfo to support random gzip access. Source file must be a gzip-compressed tarball.</dd> 
<dt><b>--hard-dereference</b></dt> 
<dd>Dereference hardlinks and add links as separate inodes.</dd> 
<dt><b>--ignore-mtime</b></dt> 
<dd>Ignore the file modification time whenever it would cause <b>mkfs.erofs</b> to use extended inodes over compact inodes. When not using a fixed timestamp, this can reduce total metadata size. Implied by <b>-E force-inode-compact</b>.</dd> 
<dt><b>--incremental=</b><i>MODE</i></dt> 
<dd>Run an incremental build where DESTINATION is an existing EROFS image, and the data specified by SOURCE will be incrementally appended to the image. <i>MODE</i> has the same meaning as in <b>--clean</b> above. Incremental build is unsupported for <b>--s3</b> and <b>--oci</b> sources. <p>If <b>--incremental</b> is specified without an explicit value, it is treated as <b>--incremental=data</b>.</p> <p>The current source-specific support for <i>MODE</i>:</p> </dd>
</dl> <dl> 
<dt><i>Local directory source</i></dt> 
<dd>Only <b>data</b> is supported. <b>rvsp</b> and <b>0</b> will be ignored.</dd> 
<dt><i>Tar source (<b>--tar</b>)</i></dt> 
<dd><b>data</b> and <b>rvsp</b> are supported. <b>0</b> will be ignored. Note that <b>rvsp</b> takes precedence over <b>--tar=i</b> or <b>--tar=headerball</b>.</dd> 
<dt><i>Rebuild mode</i></dt> 
<dd>Only <b>rvsp</b> is supported.</dd>
</dl> <dl> 
<dt><b>--max-extent-bytes=</b><i>#</i></dt> 
<dd>Specify maximum decompressed extent size in bytes. The default is unlimited.</dd> 
<dt><b>--mkfs-time</b></dt> 
<dd>(used together with <b>-T</b>) the given timestamp is only applied to the build time.</dd> 
<dt><b>--mount-point=</b><i>path</i></dt> 
<dd>Specify the prefix of target filesystem path (default: /).</dd> 
<dt><b>--oci[=&lt;f|i&gt;]</b></dt> 
<dd>Generate a full (f) or index-only (i) image from OCI remote source. Additional options can be specified:</dd>
</dl> <dl> 
<dt><b>platform=</b><i>platform</i></dt> 
<dd>Specify the platform (default: linux/amd64).</dd> 
<dt><b>layer=</b><i>#</i></dt> 
<dd>Specify the layer index to extract (0-based; omit to extract all layers).</dd> 
<dt><b>blob=</b><i>digest</i></dt> 
<dd>Specify the blob digest to extract (omit to extract all layers).</dd> 
<dt><b>username=</b><i>username</i></dt> 
<dd>Username for authentication (optional).</dd> 
<dt><b>password=</b><i>password</i></dt> 
<dd>Password for authentication (optional).</dd> 
<dt><b>insecure</b></dt> 
<dd>Use HTTP instead of HTTPS (optional).</dd>
</dl> <dl> 
<dt><b>--offset=</b><i>#</i></dt> 
<dd>Skip # bytes at the beginning of the image.</dd> 
<dt><b>--ovlfs-strip[=&lt;0|1&gt;]</b></dt> 
<dd>Strip overlayfs metadata in the target image (e.g. whiteouts).</dd> 
<dt><b>--preserve-mtime</b></dt> 
<dd>Use extended inodes instead of compact inodes if the file modification time would overflow compact inodes. This is the default. Overrides <b>--ignore-mtime</b>.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet execution (do not write anything to standard output.)</dd> 
<dt><b>--root-xattr-isize=</b><i>#</i></dt> 
<dd>Ensure the inline xattr size of the root directory is # bytes at least.</dd> 
<dt><b>--s3=</b><i>endpoint</i></dt> 
<dd>Generate an image from S3-compatible object store. Additional options can be specified:</dd>
</dl> <dl> 
<dt><b>passwd_file=</b><i>file</i></dt> 
<dd>S3FS-compatible password file, with the format of &quot;accessKey:secretKey&quot; in the first line.</dd> 
<dt><b>urlstyle=</b><i>style</i></dt> 
<dd>S3 API calling style (vhost or path) (default: vhost).</dd> 
<dt><b>sig=</b><i>version</i></dt> 
<dd>S3 API signature version (2 or 4) (default: 2).</dd> 
<dt><b>region=</b><i>code</i></dt> 
<dd>Region code in which endpoint belongs to (required for sig=4).</dd>
</dl> <dl> 
<dt><b>--sort=</b><i>MODE</i></dt> 
<dd>Inode data sorting order for tarballs as input. <p><i>MODE</i> may be one of <b>none</b> or <b>path</b>.</p> <p><b>none</b>: No particular data order is specified for the target image to avoid unnecessary overhead; Currently, it takes effect if `-E^inline_data` is specified and no compression is applied.</p> <p><b>path</b>: Data order strictly follows the tree generation order. (default)</p> </dd> 
<dt><b>--tar, --tar=</b><i>MODE</i></dt> 
<dd>Treat <i>SOURCE</i> as a tarball or tarball-like &quot;headerball&quot; rather than as a directory. <p><i>MODE</i> may be one of <b>f</b>, <b>i</b>, or <b>headerball</b>.</p> <p><b>f</b>: Generate a full EROFS image from a regular tarball. (default)</p> <p><b>i</b>: Generate a meta-only EROFS image from a regular tarball. Only metadata such as dentries, inodes, and xattrs will be added to the image, without file data. Uses for such images include as a layer in an overlay filesystem with other data-only layers.</p> <p><b>headerball</b>: Generate a meta-only EROFS image from a stream identical to a tarball except that file data is not present after each file header.</p> </dd> 
<dt><b>--uid-offset=</b><i>UIDOFFSET</i></dt> 
<dd>Add <i>UIDOFFSET</i> to all file UIDs. When this option is used together with <b>--force-uid</b>, the final file uids are set to <i>UID</i> + <i>UIDOFFSET</i>.</dd> 
<dt><b>--ungzip[=</b><i>file</i><b>]</b></dt> 
<dd>Filter tarball streams through gzip. Optionally, raw streams can be dumped together.</dd> 
<dt><b>--unxz[=</b><i>file</i><b>]</b></dt> 
<dd>Filter tarball streams through xz, lzma, or lzip. Optionally, raw streams can be dumped together.</dd> 
<dt><b>--vmdk-desc=</b><i>FILE</i></dt> 
<dd>Generate a VMDK descriptor file to merge sub-filesystems, which can be used for tar index or rebuild mode.</dd> 
<dt><b>--workers=</b><i>#</i></dt> 
<dd>Set the number of worker threads to # (default: number of CPUs).</dd> 
<dt><b>--xattr-inode-digest=</b><i>name</i></dt> 
<dd>Specify extended attribute name to record inode digests.</dd> 
<dt><b>--xattr-prefix=</b><i>PREFIX</i></dt> 
<dd>Specify a customized extended attribute namespace prefix for space saving, e.g. &quot;trusted.overlay.&quot;. You may give multiple <b>--xattr-prefix</b> options (Linux 6.4+).</dd> 
<dt><b>--zfeature-bits=</b><i>#</i></dt> 
<dd>Toggle filesystem compression features according to given bits #. Each bit in the value corresponds to a specific compression feature:</dd>
</dl> <pre>  7 6 5 4 3 2 1 0  (bit position)
  | | | | | | | |
  | | | | | | | +-- Bit 0 (1)   : legacy-compress
  | | | | | | +---- Bit 1 (2)   : ztailpacking
  | | | | | +------ Bit 2 (4)   : fragments
  | | | | +-------- Bit 3 (8)   : all-fragments
  | | | +---------- Bit 4 (16)  : dedupe
  | | +------------ Bit 5 (32)  : fragdedupe
  | +-------------- Bit 6 (64)  : 48bit
  +---------------- Bit 7 (128) : dot-omitted
</pre> <dl> 
 
<dd>For example, <b>--zfeature-bits=6</b> (binary: 0000 0110) enables ztailpacking (bit 1) and fragments (bit 2).</dd>
</dl><dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help string and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version number and exit.</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt><b>REBUILD MODE</b></dt> 
<dd><b>Rebuild mode</b> allows <b>mkfs.erofs</b> to generate a new EROFS image from one or more existing EROFS images passed as <i>SOURCE</i>(s). This mode is particularly useful for merging multiple EROFS images or creating index-only metadata images that reference data in the source images. <p>When SOURCE contains one or more EROFS image files, <b>mkfs.erofs</b> automatically enters rebuild mode. The behavior is controlled by the <b>--clean</b> or <b>--incremental</b> options, which determine how file data is handled:</p> </dd>
</dl> <dl> 
<dt><i>Default mode (blob index)</i></dt> 
<dd>The generated image contains only metadata (inodes, dentries, and xattrs). File data is referenced through chunk-based indexes pointing to the original source images, which act as external blob devices. This creates a compact metadata layer suitable for layered filesystem scenarios, similar to container image layers.</dd> 
<dt><i>data mode</i></dt> 
<dd><b>--clean=data</b>: Import complete file data from all source images into the destination image, producing a fully self-contained EROFS image that does not depend on external blob devices.</dd> 
<dt><i>rvsp mode</i></dt> 
<dd><b>--clean=rvsp</b> or <b>--incremental=rvsp</b>: Reserve space for file data without copying actual content, useful for creating sparse images.</dd>
</dl> <h2>AUTHOR</h2>
<p>This version of <b>mkfs.erofs</b> is written by Li Guifu &lt;blucerlee@gmail.com&gt;, Miao Xie &lt;miaoxie@huawei.com&gt; and Gao Xiang &lt;xiang@kernel.org&gt; with continuously improvements from others.</p>
<p>This manual page was written by Gao Xiang &lt;xiang@kernel.org&gt;.</p> <h2>AVAILABILITY</h2>
<p><b>mkfs.erofs</b> is part of erofs-utils package and is available from git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs-utils.git.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8).</p>
