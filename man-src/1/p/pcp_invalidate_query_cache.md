---
title: "pcp_invalidate_query_cache(1)"
name: "pcp_invalidate_query_cache"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_invalidate_query_cache/"
description: "pcp_invalidate_query_cache – invalidate query cache contents"
---

<p>pcp_invalidate_query_cache – invalidate query cache contents</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_invalidate_query_cache [options...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_invalidate_query_cache</b> places a query cache invalidation request on the shared memory area. The request is processed by one of Pgpool-II child process, which corresponds to each pgpool client session, when a message from the client is processed. This means that if there's no client connecting to Pgpool-II, or all clients are sitting idle, the request will not be processed until next message arrives.</p>
<p>Although this command does not modifies the statistics data shown by SHOW POOL_CACHE (<b>SHOW_POOL_CACHE</b>(1)), part of the statistics data is affected since this command invalidate the contents of query cache. <i>num_cache_hits</i> and <i>num_selects</i> continue to increase after the query cache invalidated. <i>used_hash_entries</i>, <i>num_cache_entries</i> and <i>used_cache_entries_size</i> starts off with 0. <i>free_cache_entries_size</i> will increase.</p>
<p>If memory_cache_enabled is false, this command emits an error and exits.</p> <h2>OPTIONS</h2>
<p>See <b>pcp_common_options</b>(1).</p>
