---
title: "pg_tapgen(1)"
name: "pg_tapgen"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_tapgen/"
description: "pg_tapgen – Generate schema TAP tests from an existing database"
---

<p>pg_tapgen - Generate schema TAP tests from an existing database</p> <h2>Usage</h2>
<pre>  pg_tapgen -d template1 &gt; schema_test.sql
</pre> <h2>Description</h2>
<p>&quot;pg_tapgen&quot; is a command-line utility to generate pgTAP tests to validate a database schema by reading an existing database and generating the tests to match. Its use requires the installation of the DBI and DBD::Pg from CPAN or via a package distribution.</p>
<p><b>Warning:</b> These prerequisites are not validated by the pgTAP &quot;Makefile&quot;, so you'll need to install them yourself. As a result, inclusion of this script in the pgTAP distribution is experimental. It may be moved to its own distribution in the future.</p> <h2>Options</h2>
<pre>  -d --dbname DBNAME        Database to which to connect.
  -U --username USERNAME    Username with which to connect.
  -h --host HOST            Host to which to connect.
  -p --port PORT            Port to which to connect.
  -v --verbose              Display output of test scripts while running them.
  -N --exclude-schema       Exclude a schema from the generated tests.
  -c --create-extension     Include CREATE EXTENSION pgtap statement.
     --no-create-extension  Excluce CREATE EXTENSION pgtap statement.
     --directory DIRECTORY  Directory to which to write the test files.
  -H --help                 Print a usage statement and exit.
  -m --man                  Print the complete documentation and exit.
  -V --version              Print the version number and exit.
</pre> <h2>Options Details</h2>
<dl> 
<dt>&quot;-d&quot;</dt> 
 
<dt>&quot;--dbname&quot;</dt> 
<dd> <pre>  pg_tapgen --dbname try
  pg_tapgen -d postgres
    </pre> <p>The name of database to which to connect. Defaults to the value of the $PGDATABASE environment variable or to the system username.</p> </dd> 
<dt>&quot;-U&quot;</dt> 
 
<dt>&quot;--username&quot;</dt> 
<dd> <pre>  pg_tapgen --username foo
  pg_tapgen -U postgres
    </pre> <p>PostgreSQL user name to connect as. Defaults to the value of the $PGUSER environment variable or to the operating system name of the user running the application. Password can be specified with $PGPASSWORD.</p> </dd> 
<dt>&quot;-h&quot;</dt> 
 
<dt>&quot;--host&quot;</dt> 
<dd> <pre>  pg_tapgen --host pg.example.com
  pg_tapgen -h dev.local
    </pre> <p>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix-domain socket. Defaults to the value of the $PGHOST environment variable or localhost.</p> </dd> 
<dt>&quot;-p&quot;</dt> 
 
<dt>&quot;--port&quot;</dt> 
<dd> <pre>  pg_tapgen --port 1234
  pg_tapgen -p 666
    </pre> <p>Specifies the TCP port or the local Unix-domain socket file extension on which the server is listening for connections. Defaults to the value of the $PGPORT environment variable or, if not set, to the port specified at compile time, usually 5432.</p> </dd> 
<dt>&quot;--dir&quot;</dt> 
 
<dt>&quot;--directory&quot;</dt> 
<dd>Directory to which to write test files. Defaults to the current directory.</dd> 
<dt>&quot;-c&quot;</dt> 
 
<dt>&quot;--create-extension&quot;</dt> 
 
<dt>&quot;--no-create-extension&quot;</dt> 
<dd> <pre>  pg_tapgen --create-exension
  pg_tapgen -c
  pg_tapgen --no-create-exension
    </pre> <p>Enable or disable the inclusion of &quot;CREATE EXTENSION pgtap;&quot; statements in the generated test files. Enabled by default.</p> </dd> 
<dt>&quot;-v&quot;</dt> 
 
<dt>&quot;--verbose&quot;</dt> 
<dd> <pre>  pg_tapgen --verbose
  pg_tapgen -v
    </pre> <p>Display standard output of test scripts while running them. This behavior can also be triggered by setting the $TEST_VERBOSE environment variable to a true value.</p> </dd> 
<dt>&quot;-N&quot;</dt> 
 
<dt>&quot;--exclude-schema&quot;</dt> 
<dd> <pre>  pg_tapgen --exclude-schema contrib
  pg_tapgen -N testing -N temporary
    </pre> <p>Exclude a schema from the test generation. &quot;pg_tapgen&quot; always ignores &quot;information_schema&quot;, as it is also ignored by pgTAP. But if there are other schemas in the database that you don't need or want to test for in the database (because you run the tests on another database without those schemas, for example), use &quot;--exclude-schema&quot; to omit them. May be used more than once to exclude more than one schema.</p> </dd> 
<dt>&quot;-H&quot;</dt> 
 
<dt>&quot;--help&quot;</dt> 
<dd> <pre>  pg_tapgen --help
  pg_tapgen -H
    </pre> <p>Outputs a brief description of the options supported by &quot;pg_tapgen&quot; and exits.</p> </dd> 
<dt>&quot;-m&quot;</dt> 
 
<dt>&quot;--man&quot;</dt> 
<dd> <pre>  pg_tapgen --man
  pg_tapgen -m
    </pre> <p>Outputs this documentation and exits.</p> </dd> 
<dt>&quot;-V&quot;</dt> 
 
<dt>&quot;--version&quot;</dt> 
<dd> <pre>  pg_tapgen --version
  pg_tapgen -V
    </pre> <p>Outputs the program name and version and exits.</p> </dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;dwheeler@cpan.org&gt;</p> <h2>Copyright</h2>
<p>Copyright (c) 2009-2025 David E. Wheeler. Some Rights Reserved.</p>
