---
title: "DBIx::Class::Storage::DBI::Sybase::FreeTDS(3)"
name: "dbix-class-storage-dbi-sybase-freetds"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-sybase-freetds/"
description: "DBIx::Class::Storage::DBI::Sybase::FreeTDS – Base class for drivers using DBD::Sybase over FreeTDS."
---

<p>DBIx::Class::Storage::DBI::Sybase::FreeTDS – Base class for drivers using DBD::Sybase over FreeTDS.</p> <h2>DESCRIPTION</h2>
<p>This is the base class for Storages designed to work with DBD::Sybase over FreeTDS.</p>
<p>It is a subclass of DBIx::Class::Storage::DBI::Sybase.</p> <h2>METHODS</h2> <h3>set_textsize</h3>
<p>When using DBD::Sybase with FreeTDS, &quot;$dbh-&gt;{LongReadLen}&quot; is not available, use this function instead. It does:</p>

<pre>  $dbh-&gt;do(&quot;SET TEXTSIZE $bytes&quot;);
</pre>
<p>Takes the number of bytes, or uses the &quot;LongReadLen&quot; value from your connect_info if omitted, lastly falls back to the 32768 which is the DBD::Sybase default.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
