---
title: "Apache::Session::Browseable(3)"
name: "apache-session-browseable"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-browseable/"
description: "Apache::Session::Browseable – Add index and search methods to Apache::Session"
---

<p>Apache::Session::Browseable – Add index and search methods to Apache::Session</p> <h2>DESCRIPTION</h2>
<p>Apache::Session::browseable provides some class methods to manipulate all sessions and add the capability to index some fields to make research faster.</p>
<p>It has been written to increase performances of LemonLDAP::NG. Read the chosen module documentation carefully to set the indexes.</p> <h2>AVAILABLE MODULES</h2> <h3>SQL databases</h3>
<p><i>PostgreSQL</i></p>
<dl> 
<dt>Apache::Session::Browseable::Postgres</dt> 
 
<dt>Apache::Session::Browseable::PgHstore: uses &quot;hstore&quot; field</dt> 
 
<dt>Apache::Session::Browseable::PgJSON: uses &quot;json/jsonb&quot; field</dt> 
 
<dt>Apache::Session::Browseable::Patroni: uses &quot;json/jsonb&quot; field and manage connection using Patroni API to find master node of PostgreSQL cluster</dt> 

</dl>
<p><i>MySQL or MariaDB</i></p>
<dl> 
<dt>Apache::Session::Browseable::MySQL: for MySQL and MariaDB</dt> 
 
<dt>Apache::Session::Browseable::MySQLJSON: for MySQL only, uses &quot;json&quot; field</dt> 

</dl>
<p><i>Other</i></p>
<dl> 
<dt>Apache::Session::Browseable::Informix</dt> 
 
<dt>Apache::Session::Browseable::Oracle</dt> 
 
<dt>Apache::Session::Browseable::SQLite</dt> 

</dl> <h3>NoSQL</h3>
<dl> 
<dt>Apache::Session::Browseable::Redis</dt> 
 
<dt>Apache::Session::Browseable::Cassandra</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Apache::Session, &lt;http://lemonldap-ng.org&gt;, &lt;https://lemonldap-ng.org/documentation/2.0/performances#performance_test&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C):</p>
<dl> 
<dt>2009-2025 by Xavier Guimard</dt> 
 
<dt>2013-2025 by Clément Oudot</dt> 
 
<dt>2019-2025 by Maxime Besson</dt> 
 
<dt>2013-2025 by Worteks</dt> 
 
<dt>2023-2025 by Linagora</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
