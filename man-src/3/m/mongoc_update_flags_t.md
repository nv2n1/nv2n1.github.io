---
title: "mongoc_update_flags_t(3)"
name: "mongoc_update_flags_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_update_flags_t/"
description: "Flags for update operations"
---

<p>Flags for update operations</p> <h2>SYNOPSIS</h2>
<pre><code>typedef enum {
   MONGOC_UPDATE_NONE = 0,
   MONGOC_UPDATE_UPSERT = 1 &lt;&lt; 0,
   MONGOC_UPDATE_MULTI_UPDATE = 1 &lt;&lt; 1,
} mongoc_update_flags_t;
#define MONGOC_UPDATE_NO_VALIDATE (1U &lt;&lt; 31)</code></pre><h2>DESCRIPTION</h2>
<p>These flags correspond to the MongoDB wire protocol. They may be bitwise or'd together. The allow for modifying the way an update is performed in the MongoDB server.</p> <h2>FLAG VALUES</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_UPDATE_NONE</td> <td>No update flags set.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_UPDATE_UPSERT</td> <td>If an upsert should be performed.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_UPDATE_MULTI_UPDATE</td> <td>If more than a single matching document should be updated. By default only the first document is updated.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_UPDATE_NO_VALIDATE</td> <td>Do not perform client side BSON validations when performing an update. This is useful if you already know your BSON documents are valid.</td> </tr>
</table> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
