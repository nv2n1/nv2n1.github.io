---
title: "af_cachesize(3)"
name: "af_cachesize"
section: "3"
letter: "a"
url: "/docs/linux/man/3-af_cachesize/"
description: "af_savecache, af_cachesize – AtFS derived object cache handling"
---

<p>af_savecache, af_cachesize – AtFS derived object cache handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
int af_savecache (Af_key *busyAso, Af_key* cachedAso, char *attr, int mode)
int af_cachesize (char path, int totalMax, int maxPerName, int maxPerGivenAttr);</code></pre><h2>DESCRIPTION</h2>
<p><i>af_savecache</i> copies a busy attributed software object (<i>busyAso</i>) to a derived object cache. A key for the resulting cached ASO is returned in the buffer <i>cachedAso</i>. Derived object caches are intended to hold derived objects that can be reproduced at any time. Reproducibility is important, because cached ASOs may be deleted automatically due to storage limitations for derived object caches. A cache allows a certain number of versions per name (see function af_cachesize described below) to be stored. When this number is reached, each time a new version arrives, the oldest version (access date) gets cleaned out.</p>
<p>The strategy of cleaning out old versions when space is needed for new ones is influenced by the <i>attr</i> argument. When this is given af_savecache searches for cached versions (with the same name as the new one) carrying the given attribute. If it finds one or more such versions, the oldest (access date) of them will be eliminated.</p>
<p>The <i>mode</i> argument may have one of the following values</p>
<dl> 
<dt>AF_STORE_COMPLETE</dt> 
<dd>(default) The cached file is stored unmodified.</dd> 
<dt>AF_STORE_COMPRESSED</dt> 
<dd>The cached file will be stored in a compressed format.</dd>
</dl>
<p>ASOs that are saved in derived object caches do not automatically get a version number. By means of <i>af_svnum</i> (manual page af_version(3)) you can attach any version number to an ASO stored in a derived object cache.</p>
<p><i>af_cachesize</i> defines the size strategy of the cache in directory <i>path</i>. It sets the maximum cache size for the whole directory (<i>totalMax</i>), the maximum number of versions per name (<i>maxPerName</i>), and the number of versions allowed simultaneously carrying the elimination attribute (see before). A value less or equal zero given for any of the arguments of af_cachesize will cause this argument to be ignored.</p> <h2>DIAGNOSTICS</h2>
<p>Upon error, -1 is returned and <i>af_errno</i> is set to the corresponding error number.</p> <h2>BUGS</h2>
<p>Compression of cached files (mode AF_STORE_COMPRESSED) is not yet supported.</p>
<p>af_cachesize cannot shrink derived object caches yet. Values given must be greater or equal the prevoius size.</p>
