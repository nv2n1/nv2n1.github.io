---
title: "Parse::Dia::SQL::Output::MySQL(3)"
name: "parse-dia-sql-output-mysql"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dia-sql-output-mysql/"
description: "Parse::Dia::SQL::Output::MySQL – Create SQL for MySQL base class"
---

<p>Parse::Dia::SQL::Output::MySQL – Create SQL for MySQL base class</p> <h2>DESCRIPTION</h2>
<p>Note that MySQL has support for difference storage engines. Each storage engine has its' own properties and the respective SQL differs.</p> <h2>SEE ALSO</h2>
<pre> Parse::Dia::SQL::Output::MySQL::MyISAM
 Parse::Dia::SQL::Output::MySQL::InnoDB
</pre> <h3>new</h3>
<p>The constructor.</p> <h3>_get_drop_index_sql</h3>
<p>create drop index for index on table with given name. Note that the tablename is not used here, but many of the overriding subclasses use it, so we include both the tablename and the indexname as arguments to keep the interface consistent.</p>
