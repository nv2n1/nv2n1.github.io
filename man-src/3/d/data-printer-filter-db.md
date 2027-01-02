---
title: "Data::Printer::Filter::DB(3)"
name: "data-printer-filter-db"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer-filter-db/"
description: "Data::Printer::Filter::DB – pretty-printing database objects (DBI, DBIx::Class, etc)"
---

<p>Data::Printer::Filter::DB – pretty-printing database objects (DBI, DBIx::Class, etc)</p> <h2>SYNOPSIS</h2>
<p>In your ".dataprinter" file:</p><pre><code>    filters = DB</code></pre><p>You may also customize the look and feel with the following options (defaults shown):</p><pre><code>    ### DBH settings:
    # expand database handle objects
    filter_db.connection_details = 1
    ### DBIx::Class settings:
    # signal when a result column is dirty:
    filter_db.show_updated_label = 1
    # signal when result rows contain extra columns:
    filter_db.show_extra_label = 1
    # override class.expand for schema dump
    filter_db.schema.expand = 1
    # expand DBH handle on schema dump (may touch DB)
    filter_db.schema.show_handle = 0
    # show source details (connected tables) on schema dump
    # (may be set to 'names', 'details' or 'none')
    filter_db.schema.loaded_sources = names
    # show source table name ResultSource objects
    filter_db.show_source_table = 1
    # show source columns ('names', 'details' or 'none'):
    filter_db.column_info = details
    # this plugin honors theme colors where applicable
    # and provides the following custom colors for you to use:
    colors.filter_db_connected    = #a0d332
    colors.filter_db_disconnected = #b3422d</code></pre><p>That's it!</p><h2>DESCRIPTION</h2>
<p>This is a filter plugin for Data::Printer that displays (hopefully) more relevant information on database objects than a regular dump.</p> <h3>Parsed Modules</h3>
<p><i>DBI</i></p>
<p>If it's a database handle, for example, this filter may show you something like this:</p>

<pre>    SQLite Database Handle (connected) {
        dbname: file.db
        Auto Commit: 1
        Statement Handles: 2 (1 active)
        Last Statement: SELECT * FROM some_table
    }
</pre>
<p>You can show less information by setting this option on your &quot;.dataprinter&quot;:</p>

<pre>    filter_db.connection_details = 0
</pre>
<p>If you have a statement handler like this (for example):</p>

<pre>    my $sth = $dbh-&gt;prepare('SELECT * FROM foo WHERE bar = ?');
    $sth-&gt;execute(42);
    use DDP; p $sth;
</pre>
<p>This is what you'll get:</p>

<pre>    SELECT * FROM foo WHERE bar = ?  (42)
</pre>
<p>Note that if your driver does not support holding of parameter values, you'll get a &quot;bindings unavailable&quot; message instead of the bound values.</p>
<p><i>DBIx::Class</i></p>
<p>This filter is able to pretty-print many common DBIx::Class objects for inspection. Unless otherwrise noted, none of those calls will touch the database.</p>
<p><b>DBIx::Class::Schema</b> objects are dumped by default like this:</p>

<pre>    MyApp::Schema {
        connection: MySQL Database Handle (connected)
        replication lag: 4
        loaded sources: ResultName1, ResultName2, ResultName3
    }
</pre>
<p>If your &quot;.dataprinter&quot; settings have &quot;class.expand&quot; set to 0, it will only show this:</p>

<pre>    MyApp::Schema (MySQL - connected)
</pre>
<p>You may override this with &quot;filter_db.schema.expand = 1&quot; (or 0). Other available options for the schema are (default values shown):</p>

<pre>    # if set to 1, expands 'connection' into a complete DBH dump
    # NOTE: this may touch the database as it could try to reconnect
    # to fetch a healthy DBH:
    filter_db.schema.show_handle = 0
    # set to 'details' to view source details, or 'none' to skip it:
    filter_db.schema.loaded_sources = names
</pre>
<p><b>DBIx::Class::ResultSource</b> objects will be expanded to show details of what that source represents on the database (as perceived by DBIx::Class), including column information and whether the table is virtual or not.</p>

<pre>    User ResultSource {
        table: &quot;user&quot;
        columns:
            user_id integer not null auto_increment (primary),
            email varchar(100),
            bio text
        non-primary uniques:
            (email) as 'user_email'
    }
</pre>
<p>Ever got bit by DBIx::Class?</p>
<p>Let us know if we can help by creating an issue on Data::Printer's Github. Patches are welcome!</p> <h2>SEE ALSO</h2>
<p>Data::Printer</p>
