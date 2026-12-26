---
title: "mongoc_query_flags_t(3)"
name: "mongoc_query_flags_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_query_flags_t/"
description: "Flags for query operations"
---

<p>Flags for query operations</p> <h2>SYNOPSIS</h2>
<pre><code>typedef enum {
   MONGOC_QUERY_NONE = 0,
   MONGOC_QUERY_TAILABLE_CURSOR = 1 &lt;&lt; 1,
   MONGOC_QUERY_SECONDARY_OK = 1 &lt;&lt; 2,
   MONGOC_QUERY_OPLOG_REPLAY = 1 &lt;&lt; 3,
   MONGOC_QUERY_NO_CURSOR_TIMEOUT = 1 &lt;&lt; 4,
   MONGOC_QUERY_AWAIT_DATA = 1 &lt;&lt; 5,
   MONGOC_QUERY_EXHAUST = 1 &lt;&lt; 6,
   MONGOC_QUERY_PARTIAL = 1 &lt;&lt; 7,
} mongoc_query_flags_t;</code></pre><h2>DESCRIPTION</h2>
<p>These flags correspond to the MongoDB wire protocol. They may be bitwise or'd together. They may modify how a query is performed in the MongoDB server.</p> <h2>FLAG VALUES</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_NONE</td> <td>Specify no query flags.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_TAILABLE_CURSOR</td> <td>Cursor will not be closed when the last data is retrieved. You can resume this cursor later.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_SECONDARY_OK</td> <td>Allow query of replica set secondaries.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_OPLOG_REPLAY</td> <td>Used internally by MongoDB.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_NO_CURSOR_TIMEOUT</td> <td>The server normally times out an idle cursor after an inactivity period (10 minutes). This prevents that.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_AWAIT_DATA</td> <td>Use with MONGOC_QUERY_TAILABLE_CURSOR. Block rather than returning no data. After a period, time out.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_QUERY_EXHAUST</td> <td>Unused.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_QUERY_PARTIAL</td> <td>Get partial results from mongos if some shards are down (instead of throwing an error).</td> </tr>
</table> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
