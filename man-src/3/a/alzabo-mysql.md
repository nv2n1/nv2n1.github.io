---
title: "Alzabo::MySQL(3)"
name: "alzabo-mysql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-mysql/"
description: "Alzabo::MySQL – Alzabo and MySQL"
---

<p>Alzabo::MySQL – Alzabo and MySQL</p> <h2>DESCRIPTION</h2>
<p>This documentation is about what special support Alzabo has for MySQL, as well as what is lacking.</p>
<p>MySQL support is based on the 3.23.* release series, with some support for features that are starting to appear in the 4.0.* releases. Earlier versions of MySQL will probably work with Alzabo, though Alzabo cannot magically make these releases support new features like fulltext indexes.</p> <h3>Indexes</h3>
<ul> <li>Alzabo supports the ability to specify prefixes when adding an index. Prefixes are required when attempting to index any sort of text or blob column.</li> <li>Alzabo supports the creation of fulltext indexes and their use in SELECT and WHERE clauses. This includes the ability to get back the score given for a match as part of a select, using the &quot;function&quot; or &quot;select&quot; methods of either table or schema objects.</li>
</ul> <h3>Reverse Engineering</h3>
<ul> <li>When reverse engineering a schema, Alzabo knows that MySQL has &quot;default defaults&quot; for certain column types. For example, if a DATE column is specified as NOT NULL but is not assigned a default, MySQL gives this column a default of '0000-00-00'. <p>Because Alzabo knows about this, it will ignore these defaults when reverse engineering an RDBMS.</p> </li> <li>Similarly, Alzabo knows that MySQL assigns default &quot;lengths&quot; to many column types. For example, if given INTEGER as a column type, MySQL will convert this to INTEGER(11) or INTEGER(10), depending on the version of MySQL being used. <p>Again, Alzabo ignores these lengths when reverse engineering a schema.</p> </li> <li>All of this may lead to apparent inconsistencies when using the with the &quot;Alzabo::Create::Schema-&gt;sync_backend&quot; or &quot;Alzabo::Create::Schema-&gt;sync_backend_sql&quot; methods. If you are using this feature from the web based schema creator, you will see that even immediately after running the &quot;sync_backend()&quot; method, Alzabo may still think there are differences between the two schemas. This is not a problem, as running the SQL Alzabo generates will not actually change your database.</li>
</ul> <h3>Transactions</h3>
<p>Alzabo will try to use transactions whenever appropriate. Unfortunately, there is no way to determine whether or not a given table supports transactions so Alzabo simply calls DBI's &quot;begin_work()&quot; method, whether or not this will actually do anything.</p> <h3>Constraints and Foreign Keys</h3>
<ul> <li>Column constraints are treated as column attributes.</li> <li>Foreign key constraints are not generated when generating SQL for a MySQL schema. This will probably change in the future.</li>
</ul> <h3>Table Types</h3>
<p>These can be specified as a table attribute.</p>
