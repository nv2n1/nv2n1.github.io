---
title: "URI::mssql(3)"
name: "uri-mssql"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-mssql/"
description: "URI::mssql – Microsoft SQL Server database URI"
---

<p>URI::mssql - Microsoft SQL Server database URI</p> <h2>Description</h2>
<p>URI::db format for Microsoft SQL Server.</p> <h2>Interface</h2>
<p>The following differences exist compared to the &quot;URI::db&quot; interface:</p> <h3>Instance Methods</h3>
<p><i>&quot;dbi_dsn&quot;</i><i></i></p>

<pre>  my $dsn = $uri-&gt;dbi_dsn;
 $dsn = $uri-&gt;dbi_dsn($driver);
</pre>
<p>Extends the implementation of &quot;dbi_dsn&quot; to support a driver argument. By default, &quot;dbi_dsn&quot; returns a DSN appropriate for use with DBD::ODBC. Pass &quot;sybase&quot; or &quot;ado&quot; to instead get a DSN appropriate to DBD::Sybase or DBD::ADO, respectively. Note that DBD::ADO value is experimental and subject to change. Feedback wanted &lt;https://github.com/theory/uri-db/issues/11&gt;.</p>
