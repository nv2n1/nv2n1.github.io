---
title: "Alzabo::PostgreSQL(3)"
name: "alzabo-postgresql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-postgresql/"
description: "Alzabo::PostgreSQL – Alzabo and PostgreSQL"
---

<p>Alzabo::PostgreSQL – Alzabo and PostgreSQL</p> <h2>DESCRIPTION</h2>
<p>This documentation is about what special support Alzabo has for PostgreSQL, as well as what is lacking.</p>
<p>Postgres support is based on the 7.3.x version of Postgres. Alzabo should work with the 7.1 and 7.2 series, and may even work with the 7.0 series.</p> <h3>Mixed-case Table or Column Names</h3>
<p>By default, Postgres treats table and column names case-insensitively. Because of this, Alzabo always quotes these names when generating DDL SQL. If you are using tables or columns that contain upper-case characters, you should always call &quot;$schema-&gt;set_quote_identifiers(1)&quot; as soon as you load your schema object. Otherwise, any method which generates DML SQL will fail.</p> <h3>Reverse Engineering</h3>
<dl> 
<dt>•</dt> 
<dd>Alzabo cannot determine from the existence of a sequence that the sequence is meant to be used for a particular column unless the sequence was created as a result of making a column's type SERIAL. <p>This is because there is no link between the two in the Postgres' data dictionary tables and will probably never change.</p> </dd>
</dl> <h3>Transactions</h3>
<dl> 
<dt>•</dt> 
<dd>Transactions are fully supported with Postgres.</dd>
</dl> <h3>Outer joins</h3>
<ul> <li>Left and right outer joins are supported.</li> <li>Full outer joins are not supported.</li>
</ul> <h3>Constraints</h3>
<p>Column constraints can be specified as column attributes. Table constraints can be specified as table attributes.</p>
<p>Foreign key constraints are generated automatically based on the relationships defined by your schema.</p>
