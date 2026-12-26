---
title: "mongoc_remove_flags_t(3)"
name: "mongoc_remove_flags_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_remove_flags_t/"
description: "Flags for deletion operations"
---

<p>Flags for deletion operations</p> <h2>SYNOPSIS</h2>
<pre><code>typedef enum {
   MONGOC_REMOVE_NONE = 0,
   MONGOC_REMOVE_SINGLE_REMOVE = 1 &lt;&lt; 0,
} mongoc_remove_flags_t;</code></pre><h2>DESCRIPTION</h2>
<p>These flags correspond to the MongoDB wire protocol. They may be bitwise or'd together. They may change the number of documents that are removed during a remove command.</p> <h2>FLAG VALUES</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_REMOVE_NONE</td> <td>Specify no removal flags. All matching documents will be removed.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_REMOVE_SINGLE_REMOVE</td> <td>Only remove the first matching document from the selector.</td> </tr>
</table> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
