---
title: "mongoc_read_concern_t(3)"
name: "mongoc_read_concern_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_concern_t/"
description: "Read Concern abstraction"
---

<p>Read Concern abstraction</p> <h2>SYNOPSIS</h2>
<p>New in MongoDB 3.2.</p><p>The mongoc_read_concern_t allows clients to choose a level of isolation for their reads. The default, MONGOC_READ_CONCERN_LEVEL_LOCAL, is right for the great majority of applications.</p><p>You can specify a read concern on connection objects, database objects, or collection objects.</p><p>See readConcern &lt;https://www.mongodb.com/docs/master/reference/readConcern/&gt; on the MongoDB website for more information.</p><p>Read Concern is only sent to MongoDB when it has explicitly been set by mongoc_read_concern_set_level() to anything other than NULL.</p><h2>READ CONCERN LEVELS</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Macro</td> <td style="border-right-style: solid;">Description</td> <td>First MongoDB version</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_CONCERN_LEVEL_LOCAL</td> <td style="border-right-style: solid;">Level &quot;local&quot;, the default.</td> <td>3.2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_CONCERN_LEVEL_MAJORITY</td> <td style="border-right-style: solid;">Level &quot;majority&quot;.</td> <td>3.2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_CONCERN_LEVEL_LINEARIZABLE</td> <td style="border-right-style: solid;">Level &quot;linearizable&quot;.</td> <td>3.4</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_READ_CONCERN_LEVEL_AVAILABLE</td> <td style="border-right-style: solid;">Level &quot;available&quot;.</td> <td>3.6</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_READ_CONCERN_LEVEL_SNAPSHOT</td> <td style="border-right-style: solid;">Level &quot;snapshot&quot;.</td> <td>4.0</td> </tr>
</table>
<p>For the sake of compatibility with future versions of MongoDB, mongoc_read_concern_set_level() allows any string, not just this list of known read concern levels.</p>
<p>See Read Concern Levels &lt;https://www.mongodb.com/docs/manual/reference/read-concern/#read-concern-levels&gt; in the MongoDB manual for more information about the individual read concern levels.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
