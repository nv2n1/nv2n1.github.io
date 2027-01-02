---
title: "pgsql2sqlite(1)"
name: "pgsql2sqlite"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgsql2sqlite/"
description: "pgsql2sqlite – PostgreSQL/PostGIS to SQLite3 converter"
---

<p>pgsql2sqlite – PostgreSQL/PostGIS to SQLite3 converter</p> <h2>SYNOPSIS</h2>
<pre><code>pgsql2sqlite [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>pgsql2sqlite</b> is a program that converts data from a PostGIS database to SQLite.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-h, --host</b></dt> 
<dd>Allows you to specify connection to a database on a machine other than the default.</dd> 
<dt><b>-p, --port</b></dt> 
<dd>Allows you to specify a database port other than the default.</dd> 
<dt><b>-d, --dbname</b></dt> 
<dd>PostgreSQL database name</dd> 
<dt><b>-u, --user</b></dt> 
<dd>Connect to the database as the specified user.</dd> 
<dt><b>-P, --password</b></dt> 
<dd>Connect to the database with the specified password.</dd> 
<dt><b>-q, --query</b></dt> 
<dd>Name of the table/or query to pass to postmaster</dd> 
<dt><b>-t, --table</b></dt> 
<dd>Name of the output table to create (default: table in query)</dd> 
<dt><b>-f, --file</b></dt> 
<dd>Use this option to specify the name of the file to create.</dd>
</dl>
