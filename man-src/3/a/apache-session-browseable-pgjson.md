---
title: "Apache::Session::Browseable::PgJSON(3)"
name: "apache-session-browseable-pgjson"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-browseable-pgjson/"
description: "Apache::Session::Browseable::PgJSON – Hstore type support for Apache::Session::Browseable::Postgres"
---

<p>Apache::Session::Browseable::PgJSON – Hstore type support for Apache::Session::Browseable::Postgres</p> <h2>SYNOPSIS</h2>
<p>Create table:</p><pre><code>  CREATE UNLOGGED TABLE sessions (
      id varchar(64) not null primary key,
      a_session jsonb,
  );</code></pre><p>Optionally, add indexes on some fields. Example for Lemonldap::NG:</p><pre><code>  CREATE INDEX uid1 ON sessions USING BTREE ( (a_session -&gt;&gt; '_whatToTrace') );
  CREATE INDEX  s1  ON sessions ( (a_session -&gt;&gt; '_session_kind') );
  CREATE INDEX  u1  ON sessions ( ( cast(a_session -&gt;&gt; '_utime' AS bigint) ) );
  CREATE INDEX ip1  ON sessions USING BTREE ( (a_session -&gt;&gt; 'ipAddr') );</code></pre><p>Use it like Apache::Session::Browseable::Postgres except that you don't need to declare indexes</p><h2>DESCRIPTION</h2>
<p>Apache::Session::Browseable provides some class methods to manipulate all sessions and add the capability to index some fields to make research faster.</p>
<p>Apache::Session::Browseable::PgJSON implements it for PosqtgreSQL databases using &quot;json&quot; or &quot;jsonb&quot; type to be able to browse sessions.</p> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org&gt;, Apache::Session::Postgres</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>2009-2025 by Xavier Guimard</dt> 
 
<dt>2013-2025 by Clément Oudot</dt> 
 
<dt>2019-2025 by Maxime Besson</dt> 
 
<dt>2013-2025 by Worteks</dt> 
 
<dt>2023-2025 by Linagora</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
