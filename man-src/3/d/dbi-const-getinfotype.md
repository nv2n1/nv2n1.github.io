---
title: "DBI::Const::GetInfoType(3)"
name: "dbi-const-getinfotype"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-const-getinfotype/"
description: "DBI::Const::GetInfoType – Data describing GetInfo type codes"
---

<p>DBI::Const::GetInfoType – Data describing GetInfo type codes</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBI::Const::GetInfoType;</code></pre><h2>DESCRIPTION</h2>
<p>Imports a %GetInfoType hash which maps names for GetInfo Type Codes into their corresponding numeric values. For example:</p>

<pre>  $database_version = $dbh-&gt;get_info( $GetInfoType{SQL_DBMS_VER} );
</pre>
<p>The interface to this module is new and nothing beyond what is written here is guaranteed.</p>
