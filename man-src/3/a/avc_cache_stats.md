---

title: "avc_cache_stats(3)"
name: "avc_cache_stats"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avc_cache_stats/"
description: "avc_cache_stats, avc_av_stats, avc_sid_stats – obtain userspace SELinux AVC statistics"
---

<p>avc_cache_stats, avc_av_stats, avc_sid_stats – obtain userspace SELinux AVC statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
#include &lt;selinux/avc.h&gt;
void avc_av_stats(void);
void avc_sid_stats(void);
void avc_cache_stats(struct avc_cache_stats *stats);</code></pre><h2>DESCRIPTION</h2>
<p>The userspace AVC maintains two internal hash tables, one to store security ID's and one to cache access decisions.</p>
<p><b>avc_av_stats</b>() and <b>avc_sid_stats</b>() produce log messages indicating the status of the access decision and SID tables, respectively. The messages contain the number of entries in the table, number of hash buckets and number of buckets used, and maximum number of entries in a single bucket.</p>
<p><b>avc_cache_stats</b>() populates a structure whose fields reflect cache activity:</p>
 <pre>struct avc_cache_stats {
	unsigned	entry_lookups;
	unsigned	entry_hits;
	unsigned	entry_misses;
	unsigned	entry_discards;
	unsigned	cav_lookups;
	unsigned	cav_hits;
	unsigned	cav_probes;
	unsigned	cav_misses;
};</pre> 
<dl> 
<dt><i>entry_lookups</i></dt> 
<dd>Number of queries made.</dd> 
<dt><i>entry_hits</i></dt> 
<dd>Number of times a decision was found in the <i>aeref</i> argument.</dd> 
<dt><i>entry_misses</i></dt> 
<dd>Number of times a decision was not found in the <i>aeref</i> argument.</dd> 
<dt><i>entry_discards</i></dt> 
<dd>Number of times a decision was not found in the <i>aeref</i> argument and the <i>aeref</i> argument was non-NULL.</dd> 
<dt><i>cav_lookups</i></dt> 
<dd>Number of cache lookups.</dd> 
<dt><i>cav_hits</i></dt> 
<dd>Number of cache hits.</dd> 
<dt><i>cav_misses</i></dt> 
<dd>Number of cache misses.</dd> 
<dt><i>cav_probes</i></dt> 
<dd>Number of entries examined while searching the cache.</dd>
</dl> <h2>NOTES</h2>
<p>When the cache is flushed as a result of a call to <b>avc_reset</b>() or a policy change notification, the statistics returned by <b>avc_cache_stats</b>() are reset to zero. The SID table, however, is left unchanged.</p>
<p>When a policy change notification is received, a call to <b>avc_av_stats</b>() is made before the cache is flushed.</p> <h2>AUTHOR</h2>
<p>Eamon Walsh &lt;ewalsh@tycho.nsa.gov&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-avc_init/">avc_init</a></b>(3), <b><a href="/docs/linux/man/3-avc_has_perm/">avc_has_perm</a></b>(3), <b><a href="/docs/linux/man/3-avc_context_to_sid/">avc_context_to_sid</a></b>(3), <b><a href="/docs/linux/man/3-avc_add_callback/">avc_add_callback</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
