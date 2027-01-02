---
title: "DBIx::Class::Storage::DBI::InterBase(3)"
name: "dbix-class-storage-dbi-interbase"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-storage-dbi-interbase/"
description: "DBIx::Class::Storage::DBI::InterBase – Driver for the Firebird RDBMS via DBD::InterBase"
---

<p>DBIx::Class::Storage::DBI::InterBase – Driver for the Firebird RDBMS via DBD::InterBase</p> <h2>DESCRIPTION</h2>
<p>This driver is a subclass of DBIx::Class::Storage::DBI::Firebird::Common for use with DBD::InterBase, see that driver for general details.</p>
<p>You need to use either the disable_sth_caching option or &quot;connect_call_use_softcommit&quot; (see &quot;CAVEATS&quot;) for your code to function correctly with this driver. Otherwise you will likely get bizarre error messages such as &quot;no statement executing&quot;. The alternative is to use the ODBC driver, which is more suitable for long running processes such as under Catalyst.</p>
<p>To turn on DBIx::Class::InflateColumn::DateTime support, see &quot;connect_call_datetime_setup&quot;.</p> <h3>connect_call_use_softcommit</h3>
<p>Used as:</p>

<pre>  on_connect_call =&gt; 'use_softcommit'
</pre>
<p>In connect_info to set the DBD::InterBase &quot;ib_softcommit&quot; option.</p>
<p>You need either this option or &quot;disable_sth_caching =&gt; 1&quot; for DBIx::Class code to function correctly (otherwise you may get &quot;no statement executing&quot; errors.) Or use the ODBC driver.</p>
<p>The downside of using this option is that your process will <b>NOT</b> see UPDATEs, INSERTs and DELETEs from other processes for already open statements.</p> <h3>connect_call_datetime_setup</h3>
<p>Used as:</p>

<pre>  on_connect_call =&gt; 'datetime_setup'
</pre>
<p>In connect_info to set the date and timestamp formats using:</p>

<pre>  $dbh-&gt;{ib_time_all} = 'ISO';
</pre>
<p>See DBD::InterBase for more details.</p>
<p>The &quot;TIMESTAMP&quot; data type supports up to 4 digits after the decimal point for second precision. The full precision is used.</p>
<p>The &quot;DATE&quot; data type stores the date portion only, and it <b>MUST</b> be declared with:</p>

<pre>  data_type =&gt; 'date'
</pre>
<p>in your Result class.</p>
<p>Timestamp columns can be declared with either &quot;datetime&quot; or &quot;timestamp&quot;.</p>
<p>You will need the DateTime::Format::Strptime module for inflation to work.</p>
<p>For DBIx::Class::Storage::DBI::ODBC::Firebird, this is a noop.</p> <h2>CAVEATS</h2>
<dl> 
<dt>•</dt> 
<dd>with &quot;connect_call_use_softcommit&quot;, you will not be able to see changes made to data in other processes. If this is an issue, use disable_sth_caching as a workaround for the &quot;no statement executing&quot; errors, this of course adversely affects performance. <p>Alternately, use the ODBC driver.</p> </dd>
</dl> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
