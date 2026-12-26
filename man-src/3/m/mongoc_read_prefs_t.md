---
title: "mongoc_read_prefs_t(3)"
name: "mongoc_read_prefs_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_t/"
description: "A read preference abstraction"
---

<p>A read preference abstraction</p> <h2>SYNOPSIS</h2>
<p>mongoc_read_prefs_t provides an abstraction on top of the MongoDB connection read preferences. It allows for hinting to the driver which nodes in a replica set should be accessed first and how.</p><p>You can specify a read preference mode on connection objects, database objects, collection objects, or per-operation. Generally, it makes the most sense to stick with the global default mode, MONGOC_READ_PRIMARY. All of the other modes come with caveats that won't be covered in great detail here.</p><h2>READ MODES</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_PRIMARY</td> <td>Default mode. All operations read from the current replica set primary.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_SECONDARY</td> <td>All operations read from among the nearest secondary members of the replica set.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_PRIMARY_PREFERRED</td> <td>In most situations, operations read from the primary but if it is unavailable, operations read from secondary members.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_SECONDARY_PREFERRED</td> <td>In most situations, operations read from among the nearest secondary members, but if no secondaries are available, operations read from the primary.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_READ_NEAREST</td> <td>Operations read from among the nearest members of the replica set, irrespective of the member's type.</td> </tr>
</table> <h2>TAG SETS</h2>
<p>Tag sets allow you to specify custom read preferences and write concerns so that your application can target operations to specific members.</p>
<p>Custom read preferences and write concerns evaluate tags sets in different ways: read preferences consider the value of a tag when selecting a member to read from, while write concerns ignore the value of a tag when selecting a member, except to consider whether or not the value is unique.</p>
<p>You can specify tag sets with the following read preference modes:</p> <ul> <li>primaryPreferred</li> <li>secondary</li> <li>secondaryPreferred</li> <li>nearest</li>
</ul><p>Tags are not compatible with <b>MONGOC_READ_PRIMARY</b> and, in general, only apply when selecting a secondary member of a set for a read operation. However, the nearest read mode, when combined with a tag set, will select the nearest member that matches the specified tag set, which may be a primary or secondary.</p>
<p>Tag sets are represented as a comma-separated list of colon-separated key-value pairs when provided as a connection string, e.g. dc:ny,rack:1.</p>
<p>To specify a list of tag sets, using multiple readPreferenceTags, e.g.</p> 
<pre>readPreferenceTags=dc:ny,rack:1;readPreferenceTags=dc:ny;readPreferenceTags=
</pre>
<p>Note the empty value for the last one, which means &quot;match any secondary as a last resort&quot;.</p>
<p>Order matters when using multiple readPreferenceTags.</p>
<p>Tag Sets can also be configured using mongoc_read_prefs_set_tags().</p>
<p>All interfaces use the same member selection logic to choose the member to which to direct read operations, basing the choice on read preference mode and tag sets.</p> <h2>MAX STALENESS</h2>
<p>When connected to replica set running MongoDB 3.4 or later, the driver estimates the staleness of each secondary based on lastWriteDate values provided in server hello responses.</p>
<p>Max Staleness is the maximum replication lag in seconds (wall clock time) that a secondary can suffer and still be eligible for reads. The default is <b>MONGOC_NO_MAX_STALENESS</b>, which disables staleness checks. Otherwise, it must be a positive integer at least <b>MONGOC_SMALLEST_MAX_STALENESS_SECONDS</b> (90 seconds).</p>
<p>Max Staleness is also supported by sharded clusters of replica sets if all servers run MongoDB 3.4 or later.</p> <h2>HEDGED READS</h2>
<p>Deprecated since version MongoDB: Server 8.0</p>
<p>Hedged reads are deprecated in MongoDB version 8.0 and will be removed in a future release.</p>

<p>When connecting to a sharded cluster running MongoDB 4.4 or later, reads can be sent in parallel to the two &quot;best&quot; hosts. Once one result returns, any other outstanding operations that were part of the hedged read are cancelled.</p>
<p>When the read preference mode is <b>MONGOC_READ_NEAREST</b> and the sharded cluster is running MongoDB 4.4 or later, hedged reads are enabled by default. Additionally, hedged reads may be explicitly enabled or disabled by calling mongoc_read_prefs_set_hedge() with a BSON document, e.g.</p> 
<pre>{
   enabled: true
}
</pre>
<p>Appropriate values for the <b>enabled</b> key are <b>true</b> or <b>false</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
