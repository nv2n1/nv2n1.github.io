---
title: "Class::DBI::Pg(3)"
name: "class-dbi-pg"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-pg/"
description: "Class::DBI::Pg – Class::DBI extension for Postgres"
---

<p>Class::DBI::Pg – Class::DBI extension for Postgres</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use base qw(Class::DBI::Pg);
  __PACKAGE__-&gt;set_db(Main =&gt; 'dbi:Pg:dbname=dbname', 'user', 'password');
  __PACKAGE__-&gt;set_up_table('film');</code></pre><h2>DESCRIPTION</h2>
<p>Class::DBI::Pg automate the setup of Class::DBI columns and primary key for Postgres.</p>
<p>select Postgres system catalog and find out all columns, primary key and SERIAL type column.</p>
<p>create table.</p>

<pre> CREATE TABLE cd (
     id SERIAL NOT NULL PRIMARY KEY,
     title TEXT,
     artist TEXT,
     release_date DATE
 );
</pre>
<p>setup your class.</p>

<pre> package CD;
 use strict;
 use base qw(Class::DBI::Pg);
 __PACKAGE__-&gt;set_db(Main =&gt; 'dbi:Pg:dbname=db', 'user', 'password');
 __PACKAGE__-&gt;set_up_table('cd');
</pre>
<p>This is almost the same as the following way.</p>

<pre> package CD;
 use strict;
 use base qw(Class::DBI);
 __PACKAGE__-&gt;set_db(Main =&gt; 'dbi:Pg:dbname=db', 'user', 'password');
 __PACKAGE__-&gt;table('cd');
 __PACKAGE__-&gt;columns(Primary =&gt; 'id');
 __PACKAGE__-&gt;columns(All =&gt; qw(id title artist release_date));
 __PACKAGE__-&gt;sequence('cd_id_seq');
</pre> <h2>METHODS</h2> <h3>set_up_table TABLENAME HASHREF</h3>
<p>Declares the Class::DBI class specified by TABLENAME. HASHREF can specify options to when setting up the table.</p>
<dl> 
<dt>ColumnGroup</dt> 
<dd>You can specify the column group that you want your columns to be in.  <pre>   $class-&gt;set_up_table($table,  { ColumnGroup =&gt; 'Essential' });
    </pre> <p>The default is 'All'</p> </dd> 
<dt>Primary</dt> 
<dd>Overrides primary key setting. This can be useful when working with views instead of tables.</dd>
</dl> <h3>pg_version</h3>
<p>Returns the postgres version that you are currently using.</p> <h2>AUTHOR</h2>
<p>Daisuke Maki &quot;dmaki@cpan.org&quot;</p> <h2>AUTHOR EMERITUS</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot; IKEBE Tomohiro, &quot;ikebe@edge.co.jp&quot;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Class::DBI Class::DBI::mysql DBD::Pg</p>
