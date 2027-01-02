---
title: "pmempool_feature_disable(3)"
name: "pmempool_feature_disable"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmempool_feature_disable/"
description: "pmempool_feature_query(), pmempool_feature_enable(), pmempool_feature_disable() – toggle or query pool set features"
---

<p><b>pmempool_feature_query</b>(), <b>pmempool_feature_enable</b>(), <b>pmempool_feature_disable</b>() - toggle or query pool set features</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmempool.h&gt;
int pmempool_feature_query(const char *path, enum pmempool_feature feature, unsigned flags);
int pmempool_feature_enable(const char *path, enum pmempool_feature feature, unsigned flags);
int pmempool_feature_disable(const char *path, enum pmempool_feature feature, unsigned flags);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>feature</i> argument accepts following values:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMPOOL_FEAT_SINGLEHDR</b> - only the first part in each replica contains the pool part internal metadata. This value can be used only with <b>pmempool_feature_query</b>(). It can not be enabled or disabled. For details see <b><a href="/docs/linux/man/5-poolset/">poolset</a></b>(5).</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_FEAT_CKSUM_2K</b> - only the first 2KiB of pool part internal metadata is checksummed. Other features may depend on this one to store additional metadata in otherwise unused second 2KiB part of a header. When <b>PMEMPOOL_FEAT_CKSUM_2K</b> is disabled whole 4KiB is checksummed.</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_FEAT_SHUTDOWN_STATE</b> - enables additional check performed during pool open which verifies pool consistency in the presence of dirty shutdown. <b>PMEMPOOL_FEAT_CKSUM_2K</b> has to be enabled prior to <b>PMEMPOOL_FEAT_SHUTDOWN_STATE</b> otherwise enabling <b>PMEMPOOL_FEAT_SHUTDOWN_STATE</b> will fail.</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_FEAT_CHECK_BAD_BLOCKS</b> - enables checking bad blocks performed during opening a pool and fixing bad blocks performed by pmempool-sync during syncing a pool. For details see <b><a href="/docs/linux/man/1-pmempool-feature/">pmempool-feature</a></b>(1).</dd>
</dl>
<p>The <b>pmempool_feature_query</b>() function checks state of <i>feature</i> in the pool set pointed by <i>path</i>.</p>
<p>The <b>pmempool_feature_enable</b>() function enables <i>feature</i> in the pool set pointed by <i>path</i>.</p>
<p>The <b>pmempool_feature_disable</b>() function disables <i>feature</i> in the pool set pointed by <i>path</i>.</p> <h2>COMPATIBILITY</h2>
<p>Poolsets with features not defined in this document (e.g. enabled by the newer software version) are not supported.</p> <h2>DISCLAIMER</h2>
<p><b>pmempool_feature_query</b>(), <b>pmempool_feature_enable</b>() and <b>pmempool_feature_disable</b>() are not fail safe.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pmempool_feature_query</b>() returns 0 if <i>feature</i> is disabled or 1 if it is enabled. On error, it returns -1 and sets <i>errno</i> accordingly.</p>
<p>On success, <b>pmempool_feature_enable</b>() returns 0. On error, it returns -1 and sets <i>errno</i> accordingly.</p>
<p>On success, <b>pmempool_feature_disable</b>() returns 0. On error, it returns -1 and sets <i>errno</i> accordingly.</p>
<p>If non zero <i>flags</i> are provided <b>errno</b> is set to EINVAL and function returns -1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-poolset/">poolset</a></b>(5) and <b>&lt;https://pmem.io&gt;</b></p>
