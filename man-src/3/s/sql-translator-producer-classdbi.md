---
title: "SQL::Translator::Producer::ClassDBI(3)"
name: "sql-translator-producer-classdbi"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-classdbi/"
description: "SQL::Translator::Producer::ClassDBI – create Class::DBI classes from schema"
---

<p>SQL::Translator::Producer::ClassDBI – create Class::DBI classes from schema</p> <h2>SYNOPSIS</h2>
<p>Use this producer as you would any other from SQL::Translator. See SQL::Translator for details.</p><p>This package uses SQL::Translator's formatting methods format_package_name(), format_pk_name(), format_fk_name(), and format_table_name() as it creates classes, one per table in the schema provided. An additional base class is also created for database connectivity configuration. See Class::DBI for details on how this works.</p><h2>AUTHORS</h2>
<p>Allen Day &lt;allenday@ucla.edu&gt;, Ying Zhang &lt;zyolive@yahoo.com&gt;, Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p>
