---
title: "poolset(5)"
name: "poolset"
section: "5"
letter: "p"
url: "/docs/linux/man/5-poolset/"
description: "poolset – persistent memory pool configuration file format"
---

<p>poolset – persistent memory pool configuration file format</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>mypool.set
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Depending on the configuration of the system, the available non-volatile memory space may be divided into multiple memory devices. In such case, the maximum size of the transactional object store could be limited by the capacity of a single memory device. Therefore, <b>libpmemobj</b>(7), <b>libpmemblk</b>(7) and <b>libpmemlog</b>(7) allow building object stores spanning multiple memory devices by creation of persistent memory pools consisting of multiple files, where each part of such a <i>pool set</i> may be stored on a different pmem-aware filesystem.</p>
<p>To improve reliability and eliminate single point of failure, <b>libpmemobj</b>(7) also allows all the data written to a persistent memory pool to be copied to local pool <i>replicas</i>, thereby providing backup for the persistent memory pool by producing a <i>mirrored pool set</i>. In practice, the pool replicas may be considered as binary copies of the “master” pool set. Data replication is not supported in <b>libpmemblk</b>(7) and <b>libpmemlog</b>(7).</p>
<p>The <i>set</i> file for each type of pool is a plain text file. Lines in the file are formatted as follows:</p>
<dl> 
<dt>•</dt> 
<dd>The first line of the file must be the literal string “PMEMPOOLSET”</dd> 
<dt>•</dt> 
<dd>The pool parts are specified, one per line, in the format:</dd>
</dl> <p><i>size</i> <i>pathname</i></p> <dl> 
<dt>•</dt> 
<dd><i>Replica</i> sections, if any, start with the literal string “REPLICA”. See <b>REPLICAS</b>, below, for further details.</dd> 
<dt>•</dt> 
<dd>Pool set options, if any, start with literal string <i>OPTION</i>. See <b>POOL SET OPTIONS</b> below for details.</dd> 
<dt>•</dt> 
<dd>Lines starting with “#” are considered comments and are ignored.</dd>
</dl>
<p>The <i>size</i> must be compliant with the format specified in IEC 80000-13, IEEE 1541 or the Metric Interchange Format. These standards accept SI units with obligatory B - kB, MB, GB, ... (multiplier by 1000) suffixes, and IEC units with optional “iB” - KiB, MiB, GiB, ..., K, M, G, ... - (multiplier by 1024) suffixes.</p>
<p><i>pathname</i> must be an absolute pathname.</p>
<p>The <i>pathname</i> of a part can point to a Device DAX. Device DAX is the device-centric analogue of Filesystem DAX. It allows memory ranges to be allocated and mapped without need of an intervening file system.</p>
<p>Pools created on Device DAX have additional options and restrictions:</p>
<dl> 
<dt>•</dt> 
<dd>The <i>size</i> may be set to “AUTO”, in which case the size of the device will be automatically resolved at pool creation time.</dd> 
<dt>•</dt> 
<dd>To concatenate more than one Device DAX device into a single pool set, the configured internal alignment of the devices must be 4KiB, unless the <i>SINGLEHDR</i> or <i>NOHDRS</i> option is used in the pool set file. See <b>POOL SET OPTIONS</b> below for details.</dd>
</dl>
<p>Please see <b><a href="/docs/linux/man/1-ndctl-create-namespace/">ndctl-create-namespace</a></b>(1) for more information on Device DAX, including how to configure desired alignment.</p>
<p>The minimum file size of each part of the pool set is defined as follows:</p>
<dl> 
<dt>•</dt> 
<dd>For block pools, as <b>PMEMBLK_MIN_PART</b> in <b>&lt;libpmemblk.h&gt;</b></dd> 
<dt>•</dt> 
<dd>For object pools, as <b>PMEMOBJ_MIN_PART</b> in <b>&lt;libpmemobj.h&gt;</b></dd> 
<dt>•</dt> 
<dd>For log pools, as <b>PMEMLOG_MIN_PART</b> in <b>&lt;libpmemlog.h&gt;</b></dd>
</dl>
<p>The net pool size of the pool set is equal to:</p>
<dl> 
 
<dd> <pre>net_pool_size = sum_over_all_parts(page_aligned_part_size - 4KiB) + 4KiB
    </pre> </dd>
</dl>
<p>where</p>
<dl> 
 
<dd> <pre>page_aligned_part_size = part_size &amp; ~(page_size - 1)
    </pre> </dd>
</dl>
<p>Note that page size is OS specific. For more information please see <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3).</p>
<p>The minimum net pool size of a pool set is defined as follows:</p>
<dl> 
<dt>•</dt> 
<dd>For block pools, as <b>PMEMBLK_MIN_POOL</b> in <b>&lt;libpmemblk.h&gt;</b></dd> 
<dt>•</dt> 
<dd>For object pools, as <b>PMEMOBJ_MIN_POOL</b> in <b>&lt;libpmemobj.h&gt;</b></dd> 
<dt>•</dt> 
<dd>For log pools, as <b>PMEMLOG_MIN_POOL</b> in <b>&lt;libpmemlog.h&gt;</b></dd>
</dl>
<p>Here is an example “mypool.set” file:</p>
<dl> 
 
<dd> <pre>PMEMPOOLSET
OPTION NOHDRS
100G /mountpoint0/myfile.part0
200G /mountpoint1/myfile.part1
400G /mountpoint2/myfile.part2
    </pre> </dd>
</dl>
<p>The files in the set may be created by running one of the following commands. To create a block pool:</p>
<dl> 
 
<dd> <pre>$ pmempool create blk &lt;bsize&gt; mypool.set
    </pre> </dd>
</dl>
<p>To create a log pool:</p>
<dl> 
 
<dd> <pre>$ pmempool create log mypool.set
    </pre> </dd>
</dl> <h2>REPLICAS</h2>
<p>Sections defining replica sets are optional. There may be multiple replica sections.</p>
<p>Replica sections begin with a line containing only the literal string “REPLICA”, followed by one or more pool part lines as described above.</p>
<p>Here is an example “myobjpool.set” file with replicas:</p>
<dl> 
 
<dd> <pre>PMEMPOOLSET
100G /mountpoint0/myfile.part0
200G /mountpoint1/myfile.part1
400G /mountpoint2/myfile.part2
# local replica
REPLICA
500G /mountpoint3/mymirror.part0
200G /mountpoint4/mymirror.part1
    </pre> </dd>
</dl>
<p>The files in the object pool set may be created by running the following command:</p>
<dl> 
 
<dd> <pre>$ pmempool create --layout=&quot;mylayout&quot; obj myobjpool.set
    </pre> </dd>
</dl> <h2>POOL SET OPTIONS</h2>
<p>Pool set options can appear anywhere after the line with <i>PMEMPOOLSET</i> string. Pool set file can contain several pool set options. The following options are supported:</p>
<dl> 
<dt>•</dt> 
<dd><i>SINGLEHDR</i></dd>
</dl>
<p>If the <i>SINGLEHDR</i> option is used, only the first part in each replica contains the pool part internal metadata. In that case the effective size of a replica is the sum of sizes of all its part files decreased once by 4096 bytes.</p>
<p>When using the <i>SINGLEHDR</i> option, one can concatenate more than one Device DAX devices with any internal alignments in one replica.</p>
<p>Using the <i>SINGLEHDR</i> option has important implications for data integrity checking and recoverability in case of a pool set damage. See <b>pmempool_sync</b>() API for more information about pool set recovery.</p> <h2>DIRECTORIES</h2>
<p>Providing a directory as a part’s <i>pathname</i> allows the pool to dynamically create files and consequently removes the user-imposed limit on the size of the pool.</p>
<p>The <i>size</i> argument of a part in a directory poolset becomes the size of the address space reservation required for the pool. In other words, the size argument is the maximum theoretical size of the mapping. This value can be freely increased between instances of the application, but decreasing it below the real required space will result in an error when attempting to open the pool.</p>
<p>The directory must NOT contain user created files with extension <i>.pmem</i>, otherwise the behavior is undefined. If a file created by the library within the directory is in any way altered (resized, renamed) the behavior is undefined.</p>
<p>A directory poolset must exclusively use directories to specify paths - combining files and directories will result in an error. A single replica can consist of one or more directories. If there are multiple directories, the address space reservation is equal to the sum of the sizes.</p>
<p>The order in which the files are created is unspecified, but the library will try to maintain equal usage of the directories.</p>
<p>By default pools grow in 128 megabyte increments.</p>
<p>Only poolsets with the <i>SINGLEHDR</i> option can safely use directories.</p> <h2>NOTES</h2>
<p>Creation of all the parts of the pool set and the associated replica sets can be done with the <b>pmemobj_create</b>(3), <b>pmemblk_create</b>(3) or <b>pmemlog_create</b>(3) function, or by using the <b><a href="/docs/linux/man/1-pmempool/">pmempool</a></b>(1) utility.</p>
<p>Restoring data from a replica can be done by using the <b>pmempool-sync</b>(1) command or the <b>pmempool_sync</b>() API from the <b>libpmempool</b>(7) library.</p>
<p>Modifications of a pool set file configuration can be done by using the <b>pmempool-transform</b>(1) command or the <b>pmempool_transform</b>() API from the <b>libpmempool</b>(7) library.</p>
<p>When creating a pool set consisting of multiple files, or when creating a replicated pool set, the <i>path</i> argument passed to <b>pmemobj_create</b>(3), <b>pmemblk_create</b>(3) or <b>pmemlog_create</b>(3) must point to the special <i>set</i> file that defines the pool layout and the location of all the parts of the pool set.</p>
<p>When opening a pool set consisting of multiple files, or when opening a replicated pool set, the <i>path</i> argument passed to <b>pmemobj_open</b>(3), <b>pmemblk_open</b>(3) or <b>pmemlog_open</b>(3) must point to the same <i>set</i> file that was used for pool set creation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ndctl-create-namespace/">ndctl-create-namespace</a></b>(1), <b>pmemblk_create</b>(3), <b>pmemlog_create</b>(3), <b>pmemobj_create</b>(3), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3), <b>libpmemblk</b>(7), <b>libpmemlog</b>(7), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
