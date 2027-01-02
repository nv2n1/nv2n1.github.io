---
title: "Catmandu::Importer::DBI(3)"
name: "catmandu-importer-dbi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-dbi/"
description: "Catmandu::Importer::DBI – Catmandu module to import data from any DBI source"
---

<p>Catmandu::Importer::DBI – Catmandu module to import data from any DBI source</p> <h2>LIMITATIONS</h2>
<p>Text columns are assumed to be utf-8.</p> <h2>SYNOPSIS</h2>
<pre><code> # From the command line 
 $ catmandu convert DBI --dsn dbi:mysql:foobar --user foo --password bar --query "select * from table"
 # From Perl code
 use Catmandu;
 my %attrs = (
        dsn =&gt; 'dbi:mysql:foobar' ,
        user =&gt; 'foo' ,
        password =&gt; 'bar' ,
        query =&gt; 'select * from table'
 );
 my $importer = Catmandu-&gt;importer('DBI',%attrs);
 # Optional set extra parameters on the database handle
 # $importer-&gt;dbh-&gt;{LongReadLen} = 1024 * 64;
 $importer-&gt;each(sub {
        my $row_hash = shift;
        ...
 });</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Importer can be used to access data stored in a relational database. Given a database handle and a SQL query an export of hits will be exported.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>dsn</dt> 
<dd>Required. The connection parameters to the database. See DBI for more information. <p>Examples:</p>  <pre>      dbi:mysql:foobar   &lt;= a local mysql database 'foobar'
      dbi:Pg:dbname=foobar;host=myserver.org;port=5432 &lt;= a remote PostGres database
      dbi:SQLite:mydb.sqlite &lt;= a local SQLLite file based database mydb.sqlite
      dbi:Oracle:host=myserver.org;sid=data01 &lt;= a remote Oracle database
    </pre> <p>Drivers for each database need to be available on your computer. Install then with:</p>  <pre>    cpanm DBD::mysql
    cpanm DBD::Pg
    cpanm DBD::SQLite
    cpanm DBD::Oracle
    </pre> </dd> 
<dt>user</dt> 
<dd>Optional. A user name to connect to the database</dd> 
<dt>password</dt> 
<dd>Optional. A password for connecting to the database</dd> 
<dt>query</dt> 
<dd>Required. An SQL query to be executed against the datbase.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu, Catmandu::Importer , Catmandu::Store::DBI</p>
