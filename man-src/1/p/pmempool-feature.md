---
title: "pmempool-feature(1)"
name: "pmempool-feature"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmempool-feature/"
description: "pmempool-feature – toggle or query pool set features"
---

<p><b>pmempool-feature</b> - toggle or query pool set features</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>$ pmempool feature (-e|-d|-q feature-name) [options] &lt;file&gt;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmempool feature</b> command enables / disables or queries pool set features.</p>
<p>Available pool <i>feature-names</i> are:</p>
<dl> 
<dt>•</dt> 
<dd><b>SINGLEHDR</b> - only the first part in each replica contains the pool part internal metadata. This value can be used only with <b>-q</b>. It can not be enabled or disabled. For details see <b><a href="/docs/linux/man/5-poolset/">poolset</a></b>(5).</dd> 
<dt>•</dt> 
<dd><b>CHECKSUM_2K</b> - only the first 2KiB of pool part internal metadata is checksummed. Other features may depend on this one to store additional metadata in otherwise unused second 2KiB part of a header. When <b>CHECKSUM_2K</b> is disabled whole 4KiB is checksummed.</dd> 
<dt>•</dt> 
<dd><b>SHUTDOWN_STATE</b> - enables additional check performed during pool open which verifies pool consistency in the presence of dirty shutdown. <b>CHECKSUM_2K</b> has to be enabled prior to <b>SHUTDOWN_STATE</b> otherwise enabling <b>SHUTDOWN_STATE</b> will fail.</dd> 
<dt>•</dt> 
<dd><b>CHECK_BAD_BLOCKS</b> - enables checking bad blocks performed during opening a pool and fixing bad blocks performed by pmempool-sync during syncing a pool. Currently (Linux kernel v4.19, libndctl v62) checking and fixing bad blocks require read access to the following resource files (containing physical addresses) of NVDIMM devices which only root can read by default:</dd> 
 
<dd> <pre>/sys/bus/nd/devices/ndbus*/region*/resource
/sys/bus/nd/devices/ndbus*/region*/dax*/resource
/sys/bus/nd/devices/ndbus*/region*/pfn*/resource
/sys/bus/nd/devices/ndbus*/region*/namespace*/resource
    </pre> </dd>
</dl>
<p>It is possible to use poolset as <i>file</i> argument.</p> <h3>Available options:</h3>
<p>-h, --help</p>
<p>Print help message.</p>
<p>-v, --verbose</p>
<p>Increase verbosity level.</p>
<p>-e, --enable feature-name</p>
<p>Enable feature for pool set.</p>
<p>-d, --disable feature-name</p>
<p>Disable feature for pool set.</p>
<p>-q, --query feature-name</p>
<p>Print feature status.</p> <h2>COMPATIBILITY</h2>
<p>Poolsets with features not defined in this document (e.g. enabled by the newer software version) are not supported.</p> <h2>DISCLAIMER</h2>
<p>pmempool feature command is not fail safe.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>$ pmempool feature --enable CHECKSUM_2K pool.set
    </pre> </dd>
</dl>
<p>Enables POOL_FEAT_CKSUM_2K incompat feature flag.</p>
<dl> 
 
<dd> <pre>$ pmempool feature --disable CHECKSUM_2K pool.set
    </pre> </dd>
</dl>
<p>Disables POOL_FEAT_CKSUM_2K incompat feature flag.</p>
<dl> 
 
<dd> <pre>$ pmempool feature --query CHECKSUM_2K pool.set
0
    </pre> </dd>
</dl>
<p>Prints POOL_FEAT_CKSUM_2K incompat feature flag value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-poolset/">poolset</a></b>(5) and <b>&lt;https://pmem.io&gt;</b></p>
