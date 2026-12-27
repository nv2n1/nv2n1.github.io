---
title: "zdb(8)"
name: "zdb"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zdb/"
description: "zdb – display ZFS storage pool debugging and consistency information"
---

<p><code>zdb</code> – display ZFS storage pool debugging and consistency information</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zdb</code></td> <td>[<code>-AbcdDFGhikLMNPsTvXYy</code>] [<code>-e</code> [<code>-V</code>] [<code>-p</code> <var>path</var>]…] [<code>-I</code> <var>inflight-I/O-ops</var>] [<code>-o</code> <var>var</var>=<var>value</var>]… [<code>-t</code> <var>txg</var>] [<code>-U</code> <var>cache</var>] [<code>-x</code> <var>dumpdir</var>] [<code>-K</code> <var>key</var>] [<var>poolname</var>[/<var>dataset</var>|<var>objset-ID</var>]] [<var>object</var>|<var>range</var>…]</td> </tr>
</table><table> <tr> <td><code>zdb</code></td> <td>[<code>-AdiPv</code>] [<code>-e</code> [<code>-V</code>] [<code>-p</code> <var>path</var>]…] [<code>-U</code> <var>cache</var>] [<code>-K</code> <var>key</var>] <var>poolname</var>[<var>/</var><var>dataset</var>|<var>objset-ID</var>] [<var>object</var>|<var>range</var>…]</td> </tr>
</table><table> <tr> <td><code>zdb</code></td> <td><code>-B</code> [<code>-e</code> [<code>-V</code>] [<code>-p</code> <var>path</var>]…] [<code>-U</code> <var>cache</var>] [<code>-K</code> <var>key</var>] <var>poolname</var><var>/</var><var>objset-ID</var> [<var>backup-flags</var>]</td> </tr>
</table><table> <tr> <td><code>zdb</code></td> <td><code>-C</code> [<code>-A</code>] [<code>-U</code> <var>cache</var>] [<var>poolname</var>]</td> </tr>
</table><table> <tr> <td><code>zdb</code></td> <td><code>-E</code> [<code>-A</code>] <var>word0</var>:<var>word1</var>:…:<var>word15</var></td> </tr>
</table><table> <tr> <td><code>zdb</code></td> <td><code>-l</code> [<code>-Aqu</code>] <var>device</var></td> </tr>
</table><table> <tr> <td><code>zdb</code></td> <td><code>-m</code> [<code>-AFLPXY</code>] [<code>-e</code> [<code>-V</code>] [<code>-p</code> <var>path</var>]…] [<code>-t</code> <var>txg</var>] [<code>-U</code> <var>cache</var>] <var>poolname</var> [<var>vdev</var> [<var>metaslab</var>]…]</td> </tr>
</table><table> <tr> <td><code>zdb</code></td> <td><code>--allocated-map</code> [<code>-mAFLPXY</code>] [<code>-e</code> [<code>-V</code>] [<code>-p</code> <var>path</var>]…] [<code>-t</code> <var>txg</var>] [<code>-U</code> <var>cache</var>] <var>poolname</var> [<var>vdev</var> [<var>metaslab</var>]…]</td> </tr>
</table><table> <tr> <td><code>zdb</code></td> <td><code>-O</code> [<code>-K</code> <var>key</var>] <var>dataset path</var></td> </tr>
</table><table> <tr> <td><code>zdb</code></td> <td><code>-r</code> [<code>-K</code> <var>key</var>] <var>dataset path destination</var></td> </tr>
</table><table> <tr> <td><code>zdb</code></td> <td><code>-r</code> <code>-O</code> [<code>-K</code> <var>key</var>] <var>dataset object-id destination</var></td> </tr>
</table><table> <tr> <td><code>zdb</code></td> <td><code>-R</code> [<code>-A</code>] [<code>-e</code> [<code>-V</code>] [<code>-p</code> <var>path</var>]…] [<code>-U</code> <var>cache</var>] <var>poolname vdev</var>:<var>offset</var>:[<var>lsize</var>/]<var>psize</var>[:<var>flags</var>]</td> </tr>
</table><table> <tr> <td><code>zdb</code></td> <td><code>-S</code> [<code>-AP</code>] [<code>-e</code> [<code>-V</code>] [<code>-p</code> <var>path</var>]…] [<code>-U</code> <var>cache</var>] <var>poolname</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>zdb</code> utility displays information about a ZFS pool useful for debugging and performs some amount of consistency checking. It is a not a general purpose tool and options (and facilities) may change. It is not a <a href="/docs/linux/man/8-fsck/">fsck</a>(8) utility.</p>
<p>The output of this command in general reflects the on-disk structure of a ZFS pool, and is inherently unstable. The precise output of most invocations is not documented, a knowledge of ZFS internals is assumed.</p>
<p>If the <var>dataset</var> argument does not contain any &quot;<b>/</b>&quot; or &quot;<b>@</b>&quot; characters, it is interpreted as a pool name. The root dataset can be specified as &quot;<var>pool</var>/&quot;.</p>
<p><code>zdb</code> is an &quot;offline&quot; tool; it accesses the block devices underneath the pools directly from userspace and does not care if the pool is imported or datasets are mounted (or even if the system understands ZFS at all). When operating on an imported and active pool it is possible, though unlikely, that zdb may interpret inconsistent pool data and behave erratically.</p> <h2>OPTIONS</h2>
<p>Display options:</p>
<dl> 
<dt><code>-</code><b>-allocated-map</b></dt> 
<dd>Prints out a list of all the allocated regions in the pool. Primarily intended for use with the <code>zhack metaslab leak</code> subcommand.</dd> 
<dt><code>-b</code>, <code>--block-stats</code></dt> 
<dd>Display statistics regarding the number, size (logical, physical and allocated) and deduplication of blocks.</dd> 
<dt><code>--bin</code>=(<code>lsize</code>|<code>psize</code>|<code>asize</code>)</dt> 
<dd>When used with <code>-bb</code>, sort blocks into all three bins according to the given size (instead of binning a block for each size separately). <p>For instance, with <code>--bin</code>=<code>lsize</code>, a block with lsize of 16K and psize of 4K will be added to the 16K bin in all three columns.</p> </dd> 
<dt><code>--class</code>=(<code>normal</code>|<code>special</code>|<code>dedup</code>|<code>other</code>)[,…]</dt> 
<dd>When used with <code>-bb</code>, only consider blocks from these allocation classes.</dd> 
<dt><code>-B</code>, <code>--backup</code></dt> 
<dd>Generate a backup stream, similar to <code>zfs</code> <code>send</code>, but for the numeric objset ID, and without opening the dataset. This can be useful in recovery scenarios if dataset metadata has become corrupted but the dataset itself is readable. The optional <var>flags</var> argument is a string of one or more of the letters <b>e</b>, <b>L</b>, <b>c</b>, and <b>w</b>, which correspond to the same flags in zfs-send(8).</dd> 
<dt><code>-c</code>, <code>--checksum</code></dt> 
<dd>Verify the checksum of all metadata blocks while printing block statistics (see <code>-b</code>). <p>If specified multiple times, verify the checksums of all blocks.</p> </dd> 
<dt><code>-C</code>, <code>--config</code></dt> 
<dd>Display information about the configuration. If specified with no other options, instead display information about the cache file (/etc/zfs/zpool.cache). To specify the cache file to display, see <code>-U</code>. <p>If specified multiple times, and a pool name is also specified display both the cached configuration and the on-disk configuration. If specified multiple times with <code>-e</code> also display the configuration that would be used were the pool to be imported.</p> </dd> 
<dt><code>-d</code>, <code>--datasets</code></dt> 
<dd>Display information about datasets. Specified once, displays basic dataset information: ID, create transaction, size, and object count. See <code>-N</code> for determining if <var>poolname</var>[/<var>dataset</var>|<var>objset-ID</var>] is to use the specified <var>dataset</var>|<var>objset-ID</var> as a string (dataset name) or a number (objset ID) when datasets have numeric names. <p>If specified multiple times provides greater and greater verbosity.</p> <p>If object IDs or object ID ranges are specified, display information about those specific objects or ranges only.</p> <p>An object ID range is specified in terms of a colon-separated tuple of the form ⟨start⟩:⟨end⟩[:⟨flags⟩]. The fields <var>start</var> and <var>end</var> are integer object identifiers that denote the upper and lower bounds of the range. An <var>end</var> value of -1 specifies a range with no upper bound. The <var>flags</var> field optionally specifies a set of flags, described below, that control which object types are dumped. By default, all object types are dumped. A minus sign (-) negates the effect of the flag that follows it and has no effect unless preceded by the <var>A</var> flag. For example, the range 0:-1:A-d will dump all object types except for directories.</p>  <dl> 
<dt><b>A</b></dt> 
<dd>Dump all objects (this is the default)</dd> 
<dt><b>d</b></dt> 
<dd>Dump ZFS directory objects</dd> 
<dt><b>f</b></dt> 
<dd>Dump ZFS plain file objects</dd> 
<dt><b>m</b></dt> 
<dd>Dump SPA space map objects</dd> 
<dt><b>z</b></dt> 
<dd>Dump ZAP objects</dd> 
<dt><b>-</b></dt> 
<dd>Negate the effect of next flag</dd> </dl> </dd> 
<dt><code>-D</code>, <code>--dedup-stats</code></dt> 
<dd>Display deduplication statistics, including the deduplication ratio (<b>dedup</b>), compression ratio (<b>compress</b>), inflation due to the zfs copies property (<b>copies</b>), and an overall effective ratio (<b>dedup</b> × <b>compress</b> / <b>copies</b>).</dd> 
<dt><code>-DD</code></dt> 
<dd>Display a histogram of deduplication statistics, showing the allocated (physically present on disk) and referenced (logically referenced in the pool) block counts and sizes by reference count.</dd> 
<dt><code>-DDD</code></dt> 
<dd>Display the statistics independently for each deduplication table.</dd> 
<dt><code>-DDDD</code></dt> 
<dd>Dump the contents of the deduplication tables describing duplicate blocks.</dd> 
<dt><code>-DDDDD</code></dt> 
<dd>Also dump the contents of the deduplication tables describing unique blocks.</dd> 
<dt><code>-E</code>, <code>--embedded-block-pointer</code>=<var>word0</var>:<var>word1</var>:…:<var>word15</var></dt> 
<dd>Decode and display block from an embedded block pointer specified by the <var>word</var> arguments.</dd> 
<dt><code>-h</code>, <code>--history</code></dt> 
<dd>Display pool history similar to <code>zpool</code> <code>history</code>, but include internal changes, transaction, and dataset information.</dd> 
<dt><code>-i</code>, <code>--intent-logs</code></dt> 
<dd>Display information about intent log (ZIL) entries relating to each dataset. If specified multiple times, display counts of each intent log transaction type.</dd> 
<dt><code>-k</code>, <code>--checkpointed-state</code></dt> 
<dd>Examine the checkpointed state of the pool. Note, the on disk format of the pool is not reverted to the checkpointed state.</dd> 
<dt><code>-l</code>, <code>--label</code>=<var>device</var></dt> 
<dd>Read the vdev labels and L2ARC header from the specified device. <code>zdb</code> <code>-l</code> will return 0 if valid label was found, 1 if error occurred, and 2 if no valid labels were found. The presence of L2ARC header is indicated by a specific sequence (L2ARC_DEV_HDR_MAGIC). If there is an accounting error in the size or the number of L2ARC log blocks <code>zdb</code> <code>-l</code> will return 1. Each unique configuration is displayed only once.</dd> 
<dt><code>-ll</code> <var>device</var></dt> 
<dd>In addition display label space usage stats. If a valid L2ARC header was found also display the properties of log blocks used for restoring L2ARC contents (persistent L2ARC).</dd> 
<dt><code>-lll</code> <var>device</var></dt> 
<dd>Display every configuration, unique or not. If a valid L2ARC header was found also display the properties of log entries in log blocks used for restoring L2ARC contents (persistent L2ARC). <p>If the <code>-q</code> option is also specified, don't print the labels or the L2ARC header.</p> <p>If the <code>-u</code> option is also specified, also display the uberblocks on this device. Specify multiple times to increase verbosity.</p> </dd> 
<dt><code>-L</code>, <code>--disable-leak-tracking</code></dt> 
<dd>Disable leak detection and the loading of space maps. By default, <code>zdb</code> verifies that all non-free blocks are referenced, which can be very expensive.</dd> 
<dt><code>-m</code>, <code>--metaslabs</code></dt> 
<dd>Display the offset, spacemap, free space of each metaslab, all the log spacemaps and their obsolete entry statistics.</dd> 
<dt><code>-mm</code></dt> 
<dd>Also display information about the on-disk free space histogram associated with each metaslab.</dd> 
<dt><code>-mmm</code></dt> 
<dd>Display the maximum contiguous free space, the in-core free space histogram, and the percentage of free space in each space map.</dd> 
<dt><code>-mmmm</code></dt> 
<dd>Display every spacemap record.</dd> 
<dt><code>-M</code>, <code>--metaslab-groups</code></dt> 
<dd>Display all &quot;normal&quot; vdev metaslab group information - per-vdev metaslab count, fragmentation, and free space histogram, as well as overall pool fragmentation and histogram.</dd> 
<dt><code>-MM</code></dt> 
<dd>&quot;Special&quot; vdevs are added to -M's normal output. Also display information about the maximum contiguous free space and the percentage of free space in each space map.</dd> 
<dt><code>-MMM</code></dt> 
<dd>Display every spacemap record.</dd> 
<dt><code>-N</code></dt> 
<dd>Same as <code>-d</code> but force zdb to interpret the [<var>dataset</var>|<var>objset-ID</var>] in [<var>poolname</var>[/<var>dataset</var>|<var>objset-ID</var>]] as a numeric objset ID.</dd> 
<dt><code>-O</code>, <code>--object-lookups</code>=<var>dataset path</var></dt> 
<dd>Look up the specified <var>path</var> inside of the <var>dataset</var> and display its metadata and indirect blocks. Specified <var>path</var> must be relative to the root of <var>dataset</var>. This option can be combined with <code>-v</code> for increasing verbosity.</dd> 
<dt><code>-r</code>, <code>--copy-object</code>=<var>dataset path destination</var></dt> 
<dd>Copy the specified <var>path</var> inside of the <var>dataset</var> to the specified destination. Specified <var>path</var> must be relative to the root of <var>dataset</var>. When used with <code>-O</code>, the <var>path</var> argument is interpreted as an object identifier, not a path. This option can be combined with <code>-v</code> for increasing verbosity.</dd> 
<dt><code>-R</code>, <code>--read-block</code>=<var>poolname vdev</var>:<var>offset</var>:[<var>lsize</var>/]<var>psize</var>[:<var>flags</var>]</dt> 
<dd>Read and display a block from the specified device. By default the block is displayed as a hex dump, but see the description of the <b>r</b> flag, below. <p>The block is specified in terms of a colon-separated tuple <var>vdev</var> (an integer vdev identifier) <var>offset</var> (the offset within the vdev) <var>size</var> (the physical size, or logical size / physical size) of the block to read and, optionally, <var>flags</var> (a set of flags, described below).</p>  <dl> 
<dt><b>b</b> <var>offset</var></dt> 
<dd>Print block pointer at hex offset</dd> 
<dt><b>c</b></dt> 
<dd>Calculate and display checksums</dd> 
<dt><b>d</b></dt> 
<dd>Decompress the block. Set environment variable <code>ZDB_NO_ZLE</code> to skip zle when guessing.</dd> 
<dt><b>e</b></dt> 
<dd>Byte swap the block</dd> 
<dt><b>g</b></dt> 
<dd>Dump gang block header</dd> 
<dt><b>i</b></dt> 
<dd>Dump indirect block</dd> 
<dt><b>r</b></dt> 
<dd>Dump raw uninterpreted block data</dd> 
<dt><b>v</b></dt> 
<dd>Verbose output for guessing compression algorithm</dd> </dl> </dd> 
<dt><code>-s</code>, <code>--io-stats</code></dt> 
<dd>Report statistics on <code>zdb</code> I/O. Display operation counts, bandwidth, and error counts of I/O to the pool from <code>zdb</code>.</dd> 
<dt><code>-S</code>, <code>--simulate-dedup</code></dt> 
<dd>Simulate the effects of deduplication, constructing a DDT and then display that DDT as with <code>-DD</code>.</dd> 
<dt><code>-T</code>, <code>--brt-stats</code></dt> 
<dd>Display block reference table (BRT) statistics, including the size of uniques blocks cloned, the space saving as a result of cloning, and the saving ratio.</dd> 
<dt><code>-TT</code></dt> 
<dd>Display the per-vdev BRT statistics, including total references.</dd> 
<dt><code>-TTT</code></dt> 
<dd>Display histograms of per-vdev BRT refcounts.</dd> 
<dt><code>-TTTT</code></dt> 
<dd>Dump the contents of the block reference tables.</dd> 
<dt><code>-u</code>, <code>--uberblock</code></dt> 
<dd>Display the current uberblock.</dd>
</dl>
<p>Other options:</p>
<dl> 
<dt><code>-A</code>, <code>--ignore-assertions</code></dt> 
<dd>Do not abort should any assertion fail.</dd> 
<dt><code>-AA</code></dt> 
<dd>Enable panic recovery, certain errors which would otherwise be fatal are demoted to warnings.</dd> 
<dt><code>-AAA</code></dt> 
<dd>Do not abort if asserts fail and also enable panic recovery.</dd> 
<dt><code>-e</code>, <code>--exported</code>=[<code>-p</code> <var>path</var>]…</dt> 
<dd>Operate on an exported pool, not present in /etc/zfs/zpool.cache. The <code>-p</code> flag specifies the path under which devices are to be searched.</dd> 
<dt><code>-x</code>, <code>--dump-blocks</code>=<var>dumpdir</var></dt> 
<dd>All blocks accessed will be copied to files in the specified directory. The blocks will be placed in sparse files whose name is the same as that of the file or device read. <code>zdb</code> can be then run on the generated files. Note that the <code>-bbc</code> flags are sufficient to access (and thus copy) all metadata on the pool.</dd> 
<dt><code>-F</code>, <code>--automatic-rewind</code></dt> 
<dd>Attempt to make an unreadable pool readable by trying progressively older transactions.</dd> 
<dt><code>-G</code>, <code>--dump-debug-msg</code></dt> 
<dd>Dump the contents of the zfs_dbgmsg buffer before exiting <code>zdb</code>. zfs_dbgmsg is a buffer used by ZFS to dump advanced debug information.</dd> 
<dt><code>-I</code>, <code>--inflight</code>=<var>inflight-I/O-ops</var></dt> 
<dd>Limit the number of outstanding checksum I/O operations to the specified value. The default value is 200. This option affects the performance of the <code>-c</code> option.</dd> 
<dt><code>-K</code>, <code>--key</code>=<var>key</var></dt> 
<dd>Decryption key needed to access an encrypted dataset. This will cause <code>zdb</code> to attempt to unlock the dataset using the encryption root, key format and other encryption parameters on the given dataset. <code>zdb</code> can still inspect pool and dataset structures on encrypted datasets without unlocking them, but will not be able to access file names and attributes and object contents. <b>WARNING:</b> The raw decryption key and any decrypted data will be in user memory while <code>zdb</code> is running. Other user programs may be able to extract it by inspecting <code>zdb</code> as it runs. Exercise extreme caution when using this option in shared or uncontrolled environments.</dd> 
<dt><code>-o</code>, <code>--option</code>=<var>var</var>=<var>value</var>…</dt> 
<dd>Set the given tunable to the provided value.</dd> 
<dt><code>-o</code>, <code>--option</code>=<var>var</var>…</dt> 
<dd>Show the value of the given tunable.</dd> 
<dt><code>-o</code>, <code>--option</code>=show</dt> 
<dd>Show all tunables and their values.</dd> 
<dt><code>-o</code>, <code>--option</code>=info=<var>value</var>…</dt> 
<dd>Show info about a tunable, including their name, type and description.</dd> 
<dt><code>-o</code>, <code>--option</code>=info</dt> 
<dd>Show info about all tunables.</dd> 
<dt><code>-P</code>, <code>--parseable</code></dt> 
<dd>Print numbers in an unscaled form more amenable to parsing, e.g. <b>1000000</b> rather than <b>1M</b>.</dd> 
<dt><code>-t</code>, <code>--txg</code>=<var>transaction</var></dt> 
<dd>Specify the highest transaction to use when searching for uberblocks. See also the <code>-u</code> and <code>-l</code> options for a means to see the available uberblocks and their associated transaction numbers.</dd> 
<dt><code>-U</code>, <code>--cachefile</code>=<var>cachefile</var></dt> 
<dd>Use a cache file other than /etc/zfs/zpool.cache.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Enable verbosity. Specify multiple times for increased verbosity.</dd> 
<dt><code>-V</code>, <code>--verbatim</code></dt> 
<dd>Attempt verbatim import. This mimics the behavior of the kernel when loading a pool from a cachefile. Only usable with <code>-e</code>.</dd> 
<dt><code>-X</code>, <code>--extreme-rewind</code></dt> 
<dd>Attempt &quot;extreme&quot; transaction rewind, that is attempt the same recovery as <code>-F</code> but read transactions otherwise deemed too old.</dd> 
<dt><code>-Y</code>, <code>--all-reconstruction</code></dt> 
<dd>Attempt all possible combinations when reconstructing indirect split blocks. This flag disables the individual I/O deadman timer in order to allow as much time as required for the attempted reconstruction.</dd> 
<dt><code>-y</code>, <code>--livelist</code></dt> 
<dd>Perform validation for livelists that are being deleted. Scans through the livelist and metaslabs, checking for duplicate entries and compares the two, checking for potential double frees. If it encounters issues, warnings will be printed, but the command will not necessarily fail.</dd>
</dl>
<p>Specifying a display option more than once enables verbosity for only that option, with more occurrences enabling more verbosity.</p>
<p>If no options are specified, all information about the named pool will be displayed at default verbosity.</p> <h2>EXIT STATUS</h2>
<p>The <code>zdb</code> utility exits <b>0</b> on success, <b>1</b> if a fatal error occurs, <b>2</b> if invalid command line options were specified, or <b>3</b> if on-disk corruption was detected, but was not fatal.</p> <h2>EXAMPLES</h2> <h3>Example 1: Display the configuration of imported pool <var>rpool</var></h3> <pre># <code>zdb</code> <code>-C</code> <var>rpool</var>
MOS Configuration:
        version: 28
        name: 'rpool'
 …</pre> <h3>Example 2: Display basic dataset information about <var>rpool</var></h3> <pre># <code>zdb</code> <code>-d</code> <var>rpool</var>
Dataset mos [META], ID 0, cr_txg 4, 26.9M, 1051 objects
Dataset rpool/swap [ZVOL], ID 59, cr_txg 356, 486M, 2 objects
 …</pre> <h3>Example 3: Display basic information about object 0 in <var>rpool/export/home</var></h3> <pre># <code>zdb</code> <code>-d</code> <var>rpool/export/home 0</var>
Dataset rpool/export/home [ZPL], ID 137, cr_txg 1546, 32K, 8 objects

    Object  lvl   iblk   dblk  dsize  lsize   %full  type
         0    7    16K    16K  15.0K    16K   25.00  DMU dnode</pre> <h3>Example 4: Display the predicted effect of enabling deduplication on <var>rpool</var></h3> <pre># <code>zdb</code> <code>-S</code> <var>rpool</var>
Simulated DDT histogram:

bucket              allocated                       referenced
______   ______________________________   ______________________________
refcnt   blocks   LSIZE   PSIZE   DSIZE   blocks   LSIZE   PSIZE   DSIZE
------   ------   -----   -----   -----   ------   -----   -----   -----
     1     694K   27.1G   15.0G   15.0G     694K   27.1G   15.0G   15.0G
     2    35.0K   1.33G    699M    699M    74.7K   2.79G   1.45G   1.45G
 …
dedup = 1.11, compress = 1.80, copies = 1.00, dedup * compress / copies = 2.00</pre> <h2>SEE ALSO</h2>
<p>zfs(8), zpool(8)</p>
