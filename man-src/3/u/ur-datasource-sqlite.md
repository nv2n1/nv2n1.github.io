---
title: "UR::DataSource::SQLite(3)"
name: "ur-datasource-sqlite"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-datasource-sqlite/"
description: "UR::DataSource::SQLite – base class for datasources using the SQLite3 RDBMS"
---

<p>UR::DataSource::SQLite – base class for datasources using the SQLite3 RDBMS</p> <h2>SYNOPSIS</h2>
<p>In the shell:</p><pre><code>    ur define datasource sqlite</code></pre><p>Or write the singleton to represent the source directly:</p><pre><code>    class Acme::DataSource::MyDB1 {
        is =&gt; 'UR::DataSource::SQLite',
        has_constant =&gt; [
            server =&gt; '/var/lib/acme-app/mydb1.sqlitedb'
        ]
    };</code></pre><p>You may also use a directory containing *.sqlite3 files. The primary database must be named main.sqlite3. All the other *.sqlite3 files are attached when the database is opened.</p><pre><code>    class Acme::DataSource::MyDB2 {
        is =&gt; 'UR::DataSource::SQLite',
        has_constant =&gt; [
            server =&gt; '/path/to/directory/'
        ]
    };</code></pre>
