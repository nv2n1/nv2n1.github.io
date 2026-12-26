---
title: "mongoc_insert_flags_t(3)"
name: "mongoc_insert_flags_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_insert_flags_t/"
description: "Flags for insert operations"
---

<p>Flags for insert operations</p> <h2>SYNOPSIS</h2>
<pre><code>typedef enum {
   MONGOC_INSERT_NONE = 0,
   MONGOC_INSERT_CONTINUE_ON_ERROR = 1 &lt;&lt; 0,
} mongoc_insert_flags_t;
#define MONGOC_INSERT_NO_VALIDATE (1U &lt;&lt; 31)</code></pre><h2>DESCRIPTION</h2>
<p>These flags correspond to the MongoDB wire protocol. They may be bitwise or'd together. They may modify how an insert happens on the MongoDB server.</p> <h2>FLAG VALUES</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_INSERT_NONE</td> <td>Specify no insert flags.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_INSERT_CONTINUE_ON_ERROR</td> <td>Continue inserting documents from the insertion set even if one insert fails.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_INSERT_NO_VALIDATE</td> <td>Do not validate insertion documents before performing an insert. Validation can be expensive, so this can save some time if you know your documents are already valid.</td> </tr>
</table> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
