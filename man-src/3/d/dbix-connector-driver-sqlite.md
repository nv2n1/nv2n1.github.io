---
title: "DBIx::Connector::Driver::SQLite(3)"
name: "dbix-connector-driver-sqlite"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-connector-driver-sqlite/"
description: "DBIx::Connector::Driver::SQLite – SQLite-specific connection interface"
---

<p>DBIx::Connector::Driver::SQLite – SQLite-specific connection interface</p> <h2>DESCRIPTION</h2>
<p>This subclass of DBIx::Connector::Driver provides SQLite-specific implementations of the following methods:</p>
<dl> 
<dt>&quot;savepoint&quot;</dt> 
 
<dt>&quot;release&quot;</dt> 
 
<dt>&quot;rollback_to&quot;</dt> 

</dl>
<p>Note that they only work with SQLite 3.6.8 or higher; older versions of SQLite will fallback on the exception-throwing implementation of these methods in DBIx::Connector::Driver.</p> <h2>AUTHORS</h2>
<p>This module was written by:</p>
<dl> 
<dt>David E. Wheeler &lt;david@kineticode.com&gt;</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2009-2013 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
