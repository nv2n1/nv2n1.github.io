---
title: "Parse::Dia::SQL::Output::MySQL::MyISAM(3)"
name: "parse-dia-sql-output-mysql-myisam"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dia-sql-output-mysql-myisam/"
description: "Parse::Dia::SQL::Output::MySQL::MyISAM – Create SQL for MySQL MyISAM."
---

<p>Parse::Dia::SQL::Output::MySQL::MyISAM – Create SQL for MySQL MyISAM.</p> <h2>DESCRIPTION</h2>
<p>Note that MySQL has support for difference storage engines. Each storage engine has its' own properties and the respective SQL differs.</p> <h2>SEE ALSO</h2>
<pre> Parse::Dia::SQL::Output
 Parse::Dia::SQL::Output::MySQL
 Parse::Dia::SQL::Output::MySQL::InnoDB
</pre> <h3>new</h3>
<p>The constructor.</p> <h3>get_view_create</h3>
<p>Views are not supported on MyISAM. Warn and return undef.</p> <h3>get_view_drop</h3>
<p>Views are not supported on MyISAM. Warn and return undef.</p>
