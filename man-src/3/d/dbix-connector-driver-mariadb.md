---
title: "DBIx::Connector::Driver::MariaDB(3)"
name: "dbix-connector-driver-mariadb"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-connector-driver-mariadb/"
description: "DBIx::Connector::Driver::MariaDB – MariaDB-specific connection interface"
---

<p>DBIx::Connector::Driver::MariaDB – MariaDB-specific connection interface</p> <h2>DESCRIPTION</h2>
<p>This subclass of DBIx::Connector::Driver::mysql modifies the connection attributes as follows:</p>
<dl> 
<dt>&quot;mariadb_auto_reconnect&quot;</dt> 
<dd>Will always be set to false. This is to prevent MariaDB's auto-reconnection feature from interfering with DBIx::Connector's auto-reconnection functionality in &quot;fixup&quot; mode.</dd>
</dl> <h2>AUTHORS</h2>
<p>This module was written by:</p>
<dl> 
<dt>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2024 Aristotle Pagaltzis. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
