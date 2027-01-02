---
title: "pmempool_transform(3)"
name: "pmempool_transform"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmempool_transform/"
description: "pmempool_sync(), pmempool_transform() – pool set synchronization and transformation"
---

<p><b>pmempool_sync</b>(), <b>pmempool_transform</b>() - pool set synchronization and transformation</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmempool.h&gt;
int pmempool_sync(const char *poolset_file, 
    unsigned flags); (EXPERIMENTAL)
int pmempool_transform(const char *poolset_file_src,
    const char *poolset_file_dst, unsigned flags); (EXPERIMENTAL)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmempool_sync</b>() function synchronizes data between replicas within a pool set.</p>
<p><b>pmempool_sync</b>() accepts two arguments:</p>
<dl> 
<dt>•</dt> 
<dd><i>poolset_file</i> - a path to a pool set file,</dd> 
<dt>•</dt> 
<dd><i>flags</i> - a combination of flags (ORed) which modify how synchronization is performed.</dd>
</dl> <p>NOTE: Only the pool set file used to create the pool should be used for syncing the pool.</p> <p>NOTE: The <b>pmempool_sync</b>() cannot do anything useful if there are no replicas in the pool set. In such case, it fails with an error.</p> <p>NOTE: At the moment, replication is only supported for <b>libpmemobj</b>(7) pools, so <b>pmempool_sync</b>() cannot be used with other pool types (<b>libpmemlog</b>(7), <b>libpmemblk</b>(7)).</p> <p>The following flags are available:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMPOOL_SYNC_DRY_RUN</b> - do not apply changes, only check for viability of synchronization.</dd>
</dl>
<p><b>pmempool_sync</b>() checks that the metadata of all replicas in a pool set is consistent, i.e. all parts are healthy, and if any of them is not, the corrupted or missing parts are recreated and filled with data from one of the healthy replicas.</p>
<p>If a pool set has the option <i>SINGLEHDR</i> (see <b><a href="/docs/linux/man/5-poolset/">poolset</a></b>(5)), the internal metadata of each replica is limited to the beginning of the first part in the replica. If the option <i>NOHDRS</i> is used, replicas contain no internal metadata. In both cases, only the missing parts or the ones which cannot be opened are recreated with the <b>pmempool_sync</b>() function.</p>
<p><b>pmempool_transform</b>() modifies the internal structure of a pool set. It supports the following operations:</p>
<dl> 
<dt>•</dt> 
<dd>adding one or more replicas,</dd> 
<dt>•</dt> 
<dd>removing one or more replicas ,</dd> 
<dt>•</dt> 
<dd>adding or removing pool set options.</dd>
</dl>
<p>Only one of the above operations can be performed at a time.</p>
<p><b>pmempool_transform</b>() accepts three arguments:</p>
<dl> 
<dt>•</dt> 
<dd><i>poolset_file_src</i> - pathname of the pool <i>set</i> file for the source pool set to be changed,</dd> 
<dt>•</dt> 
<dd><i>poolset_file_dst</i> - pathname of the pool <i>set</i> file that defines the new structure of the pool set,</dd> 
<dt>•</dt> 
<dd><i>flags</i> - a combination of flags (ORed) which modify how synchronization is performed.</dd>
</dl>
<p>The following flags are available:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMPOOL_TRANSFORM_DRY_RUN</b> - do not apply changes, only check for viability of transformation.</dd>
</dl> <p>NOTE: At the moment, <i>transform</i> operation is only supported for <b>libpmemobj</b>(7) pools, so <b>pmempool_transform</b>() cannot be used with other pool types (<b>libpmemlog</b>(7), <b>libpmemblk</b>(7)).</p> <h2>RETURN VALUE</h2>
<p><b>pmempool_sync</b>() and <b>pmempool_transform</b>() return 0 on success. Otherwise, they return -1 and set <i>errno</i> appropriately.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b> Invalid format of the input/output pool set file.</p>
<p><b>EINVAL</b> Unsupported <i>flags</i> value.</p>
<p><b>EINVAL</b> There is only master replica defined in the input pool set passed to <b>pmempool_sync</b>().</p>
<p><b>EINVAL</b> The source pool set passed to <b>pmempool_transform</b>() is not a <b>libpmemobj</b> pool.</p>
<p><b>EINVAL</b> The input and output pool sets passed to <b>pmempool_transform</b>() are identical.</p>
<p><b>EINVAL</b> Attempt to perform more than one transform operation at a time.</p> <h2>NOTES</h2>
<p>The <b>pmempool_sync</b>() API is experimental and it may change in future versions of the library.</p>
<p>The <b>pmempool_transform</b>() API is experimental and it may change in future versions of the library.</p> <h2>SEE ALSO</h2>
<p><b>libpmemlog</b>(7), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
