---
title: "pmempool-transform(1)"
name: "pmempool-transform"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmempool-transform/"
description: "pmempool-transform – Modify internal structure of a pool set."
---

<p><b>pmempool-transform</b> - Modify internal structure of a pool set.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>pmempool transform [options] &lt;poolset_file_src&gt; &lt;poolset_file_dst&gt;
    </pre> </dd>
</dl><h2>NOTE</h2> <p>NOTICE: The <b>libpmemblk</b> and <b>libpmemlog</b> libraries are deprecated since PMDK 1.13.0 release.</p> <h2>DESCRIPTION</h2>
<p>The <b>pmempool transform</b> command modifies internal structure of a pool set defined by the poolset_file_src file, according to a structure described in the poolset_file_dst file.</p>
<p>The following operations are supported:</p>
<dl> 
<dt>•</dt> 
<dd>adding replicas - one or more new replicas can be added and synchronized with other replicas in the pool set,</dd> 
<dt>•</dt> 
<dd>removing replicas - one or more replicas can be removed from the pool set ,</dd> 
<dt>•</dt> 
<dd>adding or removing pool set options.</dd>
</dl>
<p>Only one of the above operations can be performed at a time.</p>
<p>Currently adding and removing replicas are allowed only for <b>pmemobj</b> pools (see <b>libpmemobj</b>(7)).</p>
<p>The <i>poolset_file_src</i> argument provides the source pool set to be changed.</p>
<p>The <i>poolset_file_dst</i> argument points to the target pool set.</p> <h3>Available options:</h3>
<dl> 
<dt><b></b><b>-d, --dry-run</b><b></b></dt> 
<dd>Enable dry run mode. In this mode no changes are applied, only check for viability of the operation is performed.</dd> 
<dt><b></b><b>-v, --verbose</b><b></b></dt> 
<dd>Increase verbosity level.</dd> 
<dt><b></b><b>-h, --help</b><b></b></dt> 
<dd>Display help message and exit.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1.</h3>
<p>Let files /path/poolset_file_src and /path/poolset_file_dst have the following contents:</p>
<dl> 
 
<dd> <pre>PMEMPOOLSET
20M /0/partfile1
20M /0/partfile2
25M /0/partfile3
REPLICA
40M /1/partfile1
20M /1/partfile2
    </pre> </dd> 
 
<dd> <pre>PMEMPOOLSET
20M /0/partfile1
20M /0/partfile2
25M /0/partfile3
REPLICA
40M /1/partfile1
20M /1/partfile2
REPLICA
50M /2/partfile1
20M /2/partfile2
    </pre> </dd>
</dl>
<p>Then, the command</p>
<p>pmempool transform /path/poolset_file_src /path/poolset_file_dst</p>
<p>adds a replica to the pool set. All other replicas remain unchanged and the size of the pool remains 60M.</p> <h3>Example 2.</h3>
<p>Let files /path/poolset_file_src and /path/poolset_file_dst have the following contents:</p>
<dl> 
 
<dd> <pre>PMEMPOOLSET
20M /0/partfile1
20M /0/partfile2
25M /0/partfile3
REPLICA
40M /1/partfile1
20M /1/partfile2
    </pre> </dd> 
 
<dd> <pre>PMEMPOOLSET
20M /0/partfile1
20M /0/partfile2
25M /0/partfile3
    </pre> </dd>
</dl>
<p>Then</p>
<p>pmempool_transform /path/poolset_file_src /path/poolset_file_dst</p>
<p>deletes the second replica from the pool set. The first replica remains unchanged and the size of the pool is still 60M.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmempool/">pmempool</a>(1)</b>, <b>libpmemblk(7)</b>, <b>libpmemlog(7)</b>, <b>libpmempool(7)</b> and <b>&lt;https://pmem.io&gt;</b></p>
