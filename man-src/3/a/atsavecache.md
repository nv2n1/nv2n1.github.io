---
title: "atSaveCache(3)"
name: "atsavecache"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atsavecache/"
description: "atSaveCache, atCacheKey – derived object cache handling"
---

<p>atSaveCache, atCacheKey – derived object cache handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
#include &lt;atfstk.h&gt;
int atSaveCache (Af_key *aso, Af_key *cachedAso, char *uniqAttribute, int storeType);
char* atCacheKey (Af_key *aso);</code></pre><h2>DESCRIPTION</h2>
<p><i>atSaveCache</i> adds the given busy object <i>aso</i> to the current derived object cache. It does this by calling af_savecache (manual page af_cache(3)). Prior to that, atSaveCache attaches a key attribute with the name <i>__CacheKey__</i> to <i>aso</i>, by which the resulting cached object can be uniquely identified within the cache. Return values are the same as from af_savecache (manual page af_cache(3)).</p>
<p><i>atCacheKey</i> returns an attribute string consisting of the attribute name <i>__CacheKey__</i> and an attribute value built of the <i>aso</i> modification date, the process number and a (per process unique) serial number. This attribute can (and will) be used to uniquely identify attributed software objects in derived object caches.</p> <h2>SEE ALSO</h2>
<p>af_cache(3)</p>
