---
title: "DBIx::Class::Storage::DBI::ODBC::Microsoft_SQL_Server(3)"
name: "dbix-class-storage-dbi-odbc-microsoft_sql_server"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-odbc-microsoft_sql_server/"
description: "DBIx::Class::Storage::DBI::ODBC::Microsoft_SQL_Server – Support specific to Microsoft SQL Server over ODBC"
---

<p>DBIx::Class::Storage::DBI::ODBC::Microsoft_SQL_Server – Support specific to Microsoft SQL Server over ODBC</p> <h2>DESCRIPTION</h2>
<p>This class implements support specific to Microsoft SQL Server over ODBC. It is loaded automatically by DBIx::Class::Storage::DBI::ODBC when it detects a MSSQL back-end.</p>
<p>Most of the functionality is provided from the superclass DBIx::Class::Storage::DBI::MSSQL.</p> <h2>USAGE NOTES</h2> <h3>Basic Linux Setup (Debian)</h3>
<pre>  sudo aptitude install tdsodbc libdbd-odbc-perl unixodbc
</pre>
<p>In case it is not already there put the following (adjust for non-64bit arch) in &quot;/etc/odbcinst.ini&quot;:</p>

<pre>  [FreeTDS]
  Description = FreeTDS
  Driver      = /usr/lib/x86_64-linux-gnu/odbc/libtdsodbc.so
  Setup       = /usr/lib/x86_64-linux-gnu/odbc/libtdsS.so
  UsageCount  = 1
</pre>
<p>Set your $dsn in connect_info as follows:</p>

<pre>  dbi:ODBC:server=&lt;my.host.name&gt;;port=1433;driver=FreeTDS;tds_version=8.0
</pre>
<p>If you use the EasySoft driver (&lt;http://www.easysoft.com&gt;):</p>

<pre>  dbi:ODBC:server=&lt;my.host.name&gt;;port=1433;driver=Easysoft ODBC-SQL Server
</pre> <h3>Basic Windows Setup</h3>
<p>Use the following $dsn for the Microsoft ODBC driver:</p>

<pre>  dbi:ODBC:driver={SQL Server};server=SERVER\SQL_SERVER_INSTANCE_NAME
</pre>
<p>And for the Native Client:</p>

<pre>  dbi:ODBC:driver={SQL Server Native Client 10.0};server=SERVER\SQL_SERVER_INSTANCE_NAME
</pre>
<p>Go into Control Panel -&gt; System and Security -&gt; Administrative Tools -&gt; Data Sources (ODBC) to check driver names and to set up data sources.</p>
<p>Use System DSNs, not User DSNs if you want to use DSNs.</p>
<p>If you set up a DSN, use the following $dsn for connect_info:</p>

<pre>  dbi:ODBC:dsn=MY_DSN
</pre> <h2>MULTIPLE ACTIVE STATEMENTS</h2>
<p>The following options are alternative ways to enable concurrent executing statement support. Each has its own advantages and drawbacks and works on different platforms. Read each section carefully.</p>
<p>For more details about using MAS in MSSQL over DBD::ODBC see this excellent document provided by EasySoft: &lt;http://www.easysoft.com/developer/languages/perl/multiple-active-statements.html&gt;.</p>
<p>In order of preference, they are:</p>
<ul> <li>mars</li> <li>dynamic_cursors</li> <li>server_cursors</li>
</ul> <h2>METHODS</h2> <h3>connect_call_use_mars</h3>
<p>Use as:</p>

<pre>  on_connect_call =&gt; 'use_mars'
</pre>
<p>in your connection info, or alternatively specify it directly:</p>

<pre>  Your::Schema-&gt;connect (
    $original_dsn . '; MARS_Connection=Yes',
    $user,
    $pass,
    \%attrs,
  )
</pre>
<p>Use to enable a feature of SQL Server 2005 and later, &quot;Multiple Active Result Sets&quot;. See &quot;Does DBD::ODBC support Multiple Active Statements?&quot; in DBD::ODBC::FAQ for more information.</p>
<p>This does not work on FreeTDS drivers at the time of this writing, and only works with the Native Client, later versions of the Windows MS ODBC driver, and the Easysoft driver.</p> <h3>connect_call_use_dynamic_cursors</h3>
<p>Use as:</p>

<pre>  on_connect_call =&gt; 'use_dynamic_cursors'
</pre>
<p>Which will add &quot;odbc_cursortype =&gt; 2&quot; to your DBI connection attributes, or alternatively specify the necessary flag directly:</p>

<pre>  Your::Schema-&gt;connect (@dsn, { ... odbc_cursortype =&gt; 2 })
</pre>
<p>See &quot;odbc_cursortype&quot; in DBD::ODBC for more information.</p>
<p>If you're using FreeTDS, &quot;tds_version&quot; must be set to at least 8.0.</p>
<p>This will not work with CODE ref connect_info's.</p>
<p><b>WARNING:</b> on FreeTDS (and maybe some other drivers) this will break SCOPE_IDENTITY(), and &quot;SELECT @@IDENTITY&quot; will be used instead, which on SQL Server 2005 and later will return erroneous results on tables which have an on insert trigger that inserts into another table with an &quot;IDENTITY&quot; column.</p>
<p><b>WARNING:</b> on FreeTDS, changes made in one statement (e.g. an insert) may not be visible from a following statement (e.g. a select.)</p>
<p><b>WARNING:</b> FreeTDS versions &gt; 0.82 seem to have completely broken the ODBC protocol. DBIC will not allow dynamic cursor support with such versions to protect your data. Please hassle the authors of FreeTDS to act on the bugs that make their driver not overly usable with DBD::ODBC.</p> <h3>connect_call_use_server_cursors</h3>
<p>Use as:</p>

<pre>  on_connect_call =&gt; 'use_server_cursors'
</pre>
<p>May allow multiple active select statements. See &quot;odbc_SQL_ROWSET_SIZE&quot; in DBD::ODBC for more information.</p>
<p>Takes an optional parameter for the value to set the attribute to, default is 2.</p>
<p><b>WARNING</b>: this does not work on all versions of SQL Server, and may lock up your database!</p>
<p>At the time of writing, this option only works on Microsoft's Windows drivers, later versions of the ODBC driver and the Native Client driver.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
