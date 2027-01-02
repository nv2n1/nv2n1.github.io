---
title: "DBIx::Connector::Driver::Pg(3)"
name: "dbix-connector-driver-pg"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-connector-driver-pg/"
description: "DBIx::Connector::Driver::Pg – PostgreSQL-specific connection interface"
---

<p>DBIx::Connector::Driver::Pg – PostgreSQL-specific connection interface</p> <h2>DESCRIPTION</h2>
<p>This subclass of DBIx::Connector::Driver provides PostgreSQL-specific implementations of the following methods:</p>
<dl> 
<dt>&quot;savepoint&quot;</dt> 
 
<dt>&quot;release&quot;</dt> 
 
<dt>&quot;rollback_to&quot;</dt> 
<dd><b>NOTE:</b> Due to a bug &lt;https://rt.cpan.org/Ticket/Display.html?id=100648&gt; in the implementation of DBD::Pg's &quot;ping&quot; method, DBD::Pg 3.5.0 or later is strongly recommended.</dd>
</dl> <h2>AUTHORS</h2>
<p>This module was written by:</p>
<dl> 
<dt>David E. Wheeler &lt;david@kineticode.com&gt;</dt> 

</dl>
<p>It is based on code written by:</p>
<dl> 
<dt>Matt S. Trout &lt;mst@shadowcatsystems.co.uk&gt;</dt> 
 
<dt>Peter Rabbitson &lt;rabbit+dbic@rabbit.us&gt;</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2009-2013 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
