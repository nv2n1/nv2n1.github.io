---
title: "DBIx::Class::Manual::QuickStart(3)"
name: "dbix-class-manual-quickstart"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-manual-quickstart/"
description: "DBIx::Class::Manual::QuickStart – up and running with DBIC in 10 minutes"
---

<p>DBIx::Class::Manual::QuickStart – up and running with DBIC in 10 minutes</p> <h2>DESCRIPTION</h2>
<p>This document shows the minimum amount of code to make you a productive DBIC user. It requires you to be familiar with just the basics of database programming (what database tables, rows and columns are) and the basics of Perl object-oriented programming (calling methods on an object instance). It also helps if you already know a bit of SQL and how to connect to a database through DBI.</p>
<p>Follow along with the example database shipping with this distribution, see directory <i>examples/Schema</i>. This database is also used through-out the rest of the documentation.</p> <h3>Preparation</h3>
<p>First, install DBIx::Class like you do with any other CPAN distribution. See &lt;http://www.cpan.org/modules/INSTALL.html&gt; and perlmodinstall.</p>
<p>Then open the distribution in your shell and change to the subdirectory mentioned earlier, the next command will download and unpack it:</p>

<pre>    $ perl -mCPAN -e'CPAN::Shell-&gt;look(&quot;DBIx::Class&quot;)'
    DBIx-Class$ cd examples/Schema
</pre>
<p>Inspect the database:</p>

<pre>    DBIx-Class/examples/Schema$ sqlite3 db/example.db .dump
</pre>
<p>You can also use a GUI database browser such as SQLite Manager &lt;https://addons.mozilla.org/firefox/addon/sqlite-manager&gt;.</p>
<p>Have a look at the schema classes files in the subdirectory <i>MyApp</i>. The &quot;MyApp::Schema&quot; class is the entry point for loading the other classes and interacting with the database through DBIC and the &quot;Result&quot; classes correspond to the tables in the database. DBIx::Class::Manual::Example shows how to write all that Perl code. That is almost never necessary, though. Instead use dbicdump (part of the distribution DBIx::Class::Schema::Loader) to automatically create schema classes files from an existing database. The chapter &quot;Resetting the database&quot; below shows an example invocation.</p> <h3>Connecting to the database</h3>
<p>A schema object represents the database.</p>

<pre>    use MyApp::Schema qw();
    my $schema = MyApp::Schema-&gt;connect('dbi:SQLite:db/example.db');
</pre>
<p>The first four arguments are the same as for &quot;connect&quot; in DBI.</p> <h3>Working with data</h3>
<p>Almost all actions go through a resultset object.</p>
<p><i>Adding data</i></p>
<p>Via intermediate result objects:</p>

<pre>    my $artist_ma = $schema-&gt;resultset('Artist')-&gt;create({
        name =&gt; 'Massive Attack',
    });
    my $cd_mezz = $artist_ma-&gt;create_related(cds =&gt; {
        title =&gt; 'Mezzanine',
    });
    for ('Angel', 'Teardrop') {
        $cd_mezz-&gt;create_related(tracks =&gt; {
            title =&gt; $_
        });
    }
</pre>
<p>Via relation accessors:</p>

<pre>    $schema-&gt;resultset('Artist')-&gt;create({
        name =&gt; 'Metallica',
        cds =&gt; [
            {
                title =&gt; q{Kill 'Em All},
                tracks =&gt; [
                    { title =&gt; 'Jump in the Fire' },
                    { title =&gt; 'Whiplash' },
                ],
            },
            {
                title =&gt; 'ReLoad',
                tracks =&gt; [
                    { title =&gt; 'The Memory Remains' },
                    { title =&gt; 'The Unforgiven II' },
                    { title =&gt; 'Fuel' },
                ],
            },
        ],
    });
</pre>
<p>Columns that are not named are filled with default values. The value &quot;undef&quot; acts as a &quot;NULL&quot; in the database.</p>
<p>See the chapter &quot;Introspecting the schema classes&quot; below to find out where the non-obvious source name strings such as &quot;Artist&quot; and accessors such as &quot;cds&quot; and &quot;tracks&quot; come from.</p>
<p>Set the environment variable &quot;DBI_TRACE='1|SQL'&quot; to see the generated queries.</p>
<p><i>Retrieving data</i></p>
<p>Set up a condition.</p>

<pre>    my $artists_starting_with_m = $schema-&gt;resultset('Artist')-&gt;search(
        {
            name =&gt; { like =&gt; 'M%' }
        }
    );
</pre>
<p>Iterate over result objects of class &quot;MyApp::Schema::Result::Artist&quot;. Result objects represent a row and automatically get accessors for their column names.</p>

<pre>    for my $artist ($artists_starting_with_m-&gt;all) {
        say $artist-&gt;name;
    }
</pre>
<p><i>Changing data</i></p>
<p>Change the release year of all CDs titled <i>ReLoad</i>.</p>

<pre>    $schema-&gt;resultset('Cd')-&gt;search(
        {
            title =&gt; 'ReLoad',
        }
    )-&gt;update_all(
        {
            year =&gt; 1997,
        }
    );
</pre>
<p><i>Removing data</i></p>
<p>Removes all tracks titled <i>Fuel</i> regardless of which CD the belong to.</p>

<pre>    $schema-&gt;resultset('Track')-&gt;search(
        {
            title =&gt; 'Fuel',
        }
    )-&gt;delete_all;
</pre> <h3>Introspecting the schema classes</h3>
<p>This is useful for getting a feel for the naming of things in a REPL or during explorative programming.</p>
<p>From the root to the details:</p>

<pre>    $schema-&gt;sources;                       # returns qw(Cd Track Artist)
    $schema-&gt;source('Cd')-&gt;columns;         # returns qw(cdid artist title year)
    $schema-&gt;source('Cd')-&gt;relationships;   # returns qw(artist tracks)
</pre>
<p>From a detail to the root:</p>

<pre>    $some_result-&gt;result_source;            # returns appropriate source
    $some_resultset-&gt;result_source;
    $some_resultsource-&gt;schema;             # returns appropriate schema
</pre> <h3>Resetting the database</h3>
<pre>    # delete database file
    DBIx-Class/examples/Schema$ rm -f db/example.db
    # create database and set up tables from definition
    DBIx-Class/examples/Schema$ sqlite3 db/example.db &lt; db/example.sql
    # fill them with data
    DBIx-Class/examples/Schema$ perl ./insertdb.pl
    # delete the schema classes files
    DBIx-Class/examples/Schema$ rm -rf MyApp
    # recreate schema classes files from database file
    DBIx-Class/examples/Schema$ dbicdump \
        -o dump_directory=. MyApp::Schema dbi:SQLite:db/example.db
</pre> <h3>Where to go next</h3>
<p>If you want to exercise what you learned with a more complicated schema, load Northwind &lt;http://code.google.com/p/northwindextended/&gt; into your database.</p>
<p>If you want to transfer your existing SQL knowledge, read DBIx::Class::Manual::SQLHackers.</p>
<p>Continue with DBIx::Class::Tutorial and &quot;WHERE TO START READING&quot; in DBIx::Class.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
