---
title: "mongoc_transaction_state_t(3)"
name: "mongoc_transaction_state_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_transaction_state_t/"
description: "Constants for transaction states"
---

<p>Constants for transaction states</p> <h2>SYNOPSIS</h2>
<pre><code>typedef enum {
  MONGOC_TRANSACTION_NONE = 0,
  MONGOC_TRANSACTION_STARTING = 1,
  MONGOC_TRANSACTION_IN_PROGRESS = 2,
  MONGOC_TRANSACTION_COMMITTED = 3,
  MONGOC_TRANSACTION_ABORTED = 4,
} mongoc_transaction_state_t;</code></pre><h2>DESCRIPTION</h2>
<p>These constants describe the current transaction state of a session.</p> <h2>FLAG VALUES</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_TRANSACTION_NONE</td> <td>There is no transaction in progress.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_TRANSACTION_STARTING</td> <td>A transaction has been started, but no operation has been sent to the server.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_TRANSACTION_IN_PROGRESS</td> <td>A transaction is in progress.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_TRANSACTION_COMMITTED</td> <td>The transaction was committed.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_TRANSACTION_ABORTED</td> <td>The transaction was aborted.</td> </tr>
</table> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
