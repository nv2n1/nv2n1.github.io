---
title: "Search::Xapian::DatabaseModifiedError(3)"
name: "search-xapian-databasemodifiederror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-databasemodifiederror/"
description: "Search::Xapian::DatabaseModifiedError – DatabaseModifiedError indicates a database was modified."
---

<p>Search::Xapian::DatabaseModifiedError – DatabaseModifiedError indicates a database was modified.</p> <h2>DESCRIPTION</h2>
<pre>  To recover after catching this error, you need to call
  Xapian::Database::reopen() on the Database and repeat the operation
  which failed.
</pre>
