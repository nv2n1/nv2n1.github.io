---
title: "Class::DBI::Test::SQLite(3)"
name: "class-dbi-test-sqlite"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-test-sqlite/"
description: "Class::DBI::Test::SQLite – Base class for Class::DBI tests"
---

<p>Class::DBI::Test::SQLite – Base class for Class::DBI tests</p> <h2>SYNOPSIS</h2>
<pre><code>        use base 'Class::DBI::Test::SQLite';
        __PACKAGE__-&gt;set_table('test');
        __PACKAGE__-&gt;columns(All =&gt; qw/id name film salary/);
        sub create_sql { 
                return q{
                        id     INTEGER PRIMARY KEY,
                        name   CHAR(40),
                        film   VARCHAR(255),
                        salary INT
                }
        }</code></pre><h2>DESCRIPTION</h2>
<p>This provides a simple base class for Class::DBI tests using SQLite. Each class for the test should inherit from this, provide a <b>create_sql()</b> method which returns a string representing the SQL used to create the table for the class, and then call <b>set_table()</b> to create the table, and tie it to the class.</p> <h2>METHODS</h2> <h3>set_table</h3>
<pre>        __PACKAGE__-&gt;set_table('test');
</pre>
<p>This combines creating the table with the normal Class::DBI <b>table()</b> call.</p> <h3>create_sql (abstract)</h3>
<pre>        sub create_sql { 
                return q{
                        id     INTEGER PRIMARY KEY,
                        name   CHAR(40),
                        film   VARCHAR(255),
                        salary INT
                }
        }
</pre>
<p>This should return, as a text string, the schema for the table represented by this class.</p>
