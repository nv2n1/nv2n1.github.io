---
title: "DBIx::SearchBuilder::Handle::Sybase(3)"
name: "dbix-searchbuilder-handle-sybase"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-searchbuilder-handle-sybase/"
description: "DBIx::SearchBuilder::Handle::Sybase – This module provides a subclass of DBIx::SearchBuilder::Handle that compensates for some of the idiosyncrasies of Sybase."
---

<pre>  DBIx::SearchBuilder::Handle::Sybase -- a Sybase specific Handle object
</pre>  <h2>DESCRIPTION</h2>
<p>This module provides a subclass of DBIx::SearchBuilder::Handle that compensates for some of the idiosyncrasies of Sybase.</p> <h2>METHODS</h2> <h3>Insert</h3>
<p>Takes a table name as the first argument and assumes that the rest of the arguments are an array of key-value pairs to be inserted.</p>
<p>If the insert succeeds, returns the id of the insert, otherwise, returns a Class::ReturnValue object with the error reported.</p> <h3>DatabaseVersion</h3>
<p>return the database version, trimming off any -foo identifier</p> <h3>CaseSensitive</h3>
<p>Returns undef, since Sybase's searches are not case sensitive by default</p> <h3>DistinctQuery STATEMENTREFtakes an incomplete SQL SELECT statement and massages it to return a DISTINCT result set.</h3> <h3>BinarySafeBLOBs</h3>
<p>Return undef, as Oracle doesn't support binary-safe CLOBS</p>
