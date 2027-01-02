---
title: "Apache::Session::Browseable::MySQLJSON(3)"
name: "apache-session-browseable-mysqljson"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-browseable-mysqljson/"
description: "Apache::Session::Browseable::MySQL – Add index and search methods to Apache::Session::MySQL"
---

<p>Apache::Session::Browseable::MySQL – Add index and search methods to Apache::Session::MySQL</p> <h2>SYNOPSIS</h2>
<p>Create table with columns for indexed fields. Example for Lemonldap::NG with optional virtual tables and indexes:</p><pre><code>  CREATE TABLE sessions (
      id varchar(64) not null primary key,
      a_session json,
      as_wt varchar(32) AS (a_session-&gt;"$._whatToTrace") VIRTUAL,
      as_sk varchar(12) AS (a_session-&gt;"$._session_kind") VIRTUAL,
      as_ut bigint AS (a_session-&gt;"$._utime") VIRTUAL,
      as_ip varchar(40) AS (a_session-&gt;"$.ipAddr") VIRTUAL,
      KEY as_wt (as_wt),
      KEY as_sk (as_sk),
      KEY as_ut (as_ut),
      KEY as_ip (as_ip)
  ) ENGINE=InnoDB;</code></pre><p>Use it with Perl:</p><pre><code>  use Apache::Session::Browseable::MySQLJSON;
  my $args = {
       DataSource =&gt; 'dbi:mysql:sessions',
       UserName   =&gt; $db_user,
       Password   =&gt; $db_pass,
       LockDataSource =&gt; 'dbi:mysql:sessions',
       LockUserName   =&gt; $db_user,
       LockPassword   =&gt; $db_pass,
       # Choose your browseable fileds
       Index          =&gt; 'uid mail',
  };</code></pre><p>Use it like Apache::Session::Browseable::MySQL</p><h2>DESCRIPTION</h2>
<p>Apache::Session::browseable provides some class methods to manipulate all sessions and add the capability to index some fields to make research faster.</p>
<p>Apache::Session::Browseable::MySQLJSON implements it for MySQL databases using &quot;json&quot; type to be able to browse sessions.</p>
<p>THIS MODULE ISN'T USABLE WITH MARIADB FOR NOW.</p> <h2>SEE ALSO</h2>
<p>Apache::Session, Apache::Session::Browseable::MySQL, &lt;http://lemonldap-ng.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>2009-2025 by Xavier Guimard</dt> 
 
<dt>2013-2025 by Clément Oudot</dt> 
 
<dt>2019-2025 by Maxime Besson</dt> 
 
<dt>2013-2025 by Worteks</dt> 
 
<dt>2023-2025 by Linagora</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
