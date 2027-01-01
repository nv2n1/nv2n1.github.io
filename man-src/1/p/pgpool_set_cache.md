---
title: "PGPOOL_SET_CACHE(1)"
name: "pgpool_set_cache"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgpool_set_cache/"
description: "PGPOOL_SET_CACHE – delete query cache"
---

<p>PGPOOL_SET_CACHE – delete query cache</p> <h2>SYNOPSIS</h2>
<pre><code>   PGPOOL SET CACHE DELETE 'query'
  </code></pre><h2>DESCRIPTION</h2>
<p>The <b>PGPOOL SET CACHE DELETE</b> command deletes the query cache previously created by the query. The query string must be exactly identical to the previous query, including trailing ';'. Nevertheless if the query includes ' (single quore), it needs to be prefixed by ' like:</p>
 <pre>PGPOOL SET CACHE DELETE 'SELECT ''FOO'';';
   </pre> <p>This command is particularly useful for queries that are not invalidated by the auto cache invalidation feature because the query does not have any reference to tables.</p>
<p>If you do not remember the previous query, you can use <b>pcp_invalidate_query_cache</b>(1) to delete all the query cache including the cache you want to delete. However it requires the Pgpool-II admin privilege.</p>
<p>Upon successful deletion of the query cache, this command emits a notice message:</p>
 <pre>NOTICE:  query cache deleted. query: &quot;query string&quot;
   </pre> <p>If the cache does not exist or query cache is not enabled, it emits a notice message:</p>
 <pre>NOTICE:  query cache does not exist for query: &quot;query string&quot;
   </pre>  <h2>EXAMPLES</h2>
<p>Accidentally created an unwanted query cache. Delete it by using the command.</p>
 <pre>test=# /*FORCE QUERY CACHE*/SELECT current_timestamp;
       current_timestamp       
-------------------------------
 2024-10-18 18:25:07.826423+09
(1 row)
test=# PGPOOL SET CACHE DELETE '/*FORCE QUERY CACHE*/SELECT current_timestamp;';
NOTICE:  query cache deleted. query: &quot;/*FORCE QUERY CACHE*/SELECT current_timestamp;&quot;
SET
    </pre>  <h2>SEE ALSO</h2>
<p><b>pcp_invalidate_query_cache</b>(1)</p>
