---
title: "mongoc_write_concern_t(3)"
name: "mongoc_write_concern_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_t/"
description: "Write Concern abstraction"
---

<p>Write Concern abstraction</p> <h2>SYNOPSIS</h2>
<p>mongoc_write_concern_t tells the driver what level of acknowledgement to await from the server. The default, MONGOC_WRITE_CONCERN_W_DEFAULT, is right for the great majority of applications.</p><p>You can specify a write concern on connection objects, database objects, collection objects, or per-operation. Data-modifying operations typically use the write concern of the object they operate on, and check the server response for a write concern error or write concern timeout. For example, mongoc_collection_drop_index() uses the collection's write concern, and a write concern error or timeout in the response is considered a failure.</p><p>Exceptions to this principle are the generic command functions:</p><ul> <li>mongoc_client_command_simple()</li> <li>mongoc_database_command_simple()</li> <li>mongoc_collection_command_simple()</li>
</ul><p>These generic command functions do not automatically apply a write concern, and they do not check the server response for a write concern error or write concern timeout.</p><p>See Write Concern &lt;https://www.mongodb.com/docs/manual/core/write-concern/&gt; on the MongoDB website for more information.</p><h2>WRITE CONCERN LEVELS</h2>
<p>Set the write concern level with mongoc_write_concern_set_w().</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_WRITE_CONCERN_W_DEFAULT (1)</td> <td>By default, writes block awaiting acknowledgement from MongoDB. Acknowledged write concern allows clients to catch network, duplicate key, and other errors.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_WRITE_CONCERN_W_UNACKNOWLEDGED (0)</td> <td>With this write concern, MongoDB does not acknowledge the receipt of write operation. Unacknowledged is similar to errors ignored; however, mongoc attempts to receive and handle network errors when possible.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_WRITE_CONCERN_W_MAJORITY (majority)</td> <td>Block until a write has been propagated to a majority of the nodes in the replica set.</td> </tr> <tr> <td style="border-right-style: solid;">n</td> <td>Block until a write has been propagated to at least <b>n</b> nodes in the replica set.</td> </tr>
</table> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
