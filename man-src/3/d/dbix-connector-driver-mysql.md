---
title: "DBIx::Connector::Driver::mysql(3)"
name: "dbix-connector-driver-mysql"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-connector-driver-mysql/"
description: "DBIx::Connector::Driver::mysql – MySQL-specific connection interface"
---

<p>DBIx::Connector::Driver::mysql – MySQL-specific connection interface</p> <h2>DESCRIPTION</h2>
<p>This subclass of DBIx::Connector::Driver provides MySQL-specific implementations of the following methods:</p>
<dl> 
<dt>&quot;savepoint&quot;</dt> 
 
<dt>&quot;release&quot;</dt> 
 
<dt>&quot;rollback_to&quot;</dt> 

</dl>
<p>It also modifies the connection attributes as follows:</p>
<dl> 
<dt>&quot;mysql_auto_reconnect&quot;</dt> 
<dd>Will always be set to false. This is to prevent MySQL's auto-reconnection feature from interfering with DBIx::Connector's auto-reconnection functionality in &quot;fixup&quot; mode.</dd>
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
