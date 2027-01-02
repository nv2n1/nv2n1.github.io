---
title: "DBIx::Class::Schema::Loader(3)"
name: "dbix-class-schema-loader"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader/"
description: "DBIx::Class::Schema::Loader – Create a DBIx::Class::Schema based on a database"
---

<p>DBIx::Class::Schema::Loader – Create a DBIx::Class::Schema based on a database</p> <h2>SYNOPSIS</h2>
<pre><code>    ### use this module to generate a set of class files
    # in a script
    use DBIx::Class::Schema::Loader qw/ make_schema_at /;
    make_schema_at(
        'My::Schema',
        { debug =&gt; 1,
          dump_directory =&gt; './lib',
        },
        [ 'dbi:Pg:dbname="foo"', 'myuser', 'mypassword',
           { loader_class =&gt; 'MyLoader' } # optionally
        ],
    );
    # from the command line or a shell script with dbicdump (distributed
    # with this module).  Do `perldoc dbicdump` for usage.
    dbicdump -o dump_directory=./lib \
             -o components='["InflateColumn::DateTime"]' \
             -o debug=1 \
             My::Schema \
             'dbi:Pg:dbname=foo' \
             myuser \
             mypassword
    ### or generate and load classes at runtime
    # note: this technique is not recommended
    # for use in production code
    package My::Schema;
    use base qw/DBIx::Class::Schema::Loader/;
    __PACKAGE__-&gt;loader_options(
        constraint              =&gt; '^foo.*',
        # debug                 =&gt; 1,
    );
    #### in application code elsewhere:
    use My::Schema;
    my $schema1 = My::Schema-&gt;connect( $dsn, $user, $password, $attrs);
    # -or-
    my $schema1 = "My::Schema"; $schema1-&gt;connection(as above);</code></pre><h2>DESCRIPTION</h2>
<p>DBIx::Class::Schema::Loader automates the definition of a DBIx::Class::Schema by scanning database table definitions and setting up the columns, primary keys, unique constraints and relationships.</p>
<p>See dbicdump for the &quot;dbicdump&quot; utility.</p>
<p>DBIx::Class::Schema::Loader currently supports only the DBI storage type. It has explicit support for DBD::Pg, DBD::mysql, DBD::DB2, DBD::Firebird, DBD::InterBase, DBD::Informix, DBD::SQLAnywhere, DBD::SQLite, DBD::Sybase (for Sybase ASE and MSSSQL), DBD::ODBC (for MSSQL, MSAccess, Firebird and SQL Anywhere) DBD::ADO (for MSSQL and MSAccess) and DBD::Oracle. Other DBI drivers may function to a greater or lesser degree with this loader, depending on how much of the DBI spec they implement, and how standard their implementation is.</p>
<p>Patches to make other DBDs work correctly welcome.</p>
<p>See DBIx::Class::Schema::Loader::DBI::Writing for notes on writing your own vendor-specific subclass for an unsupported DBD driver.</p>
<p>This module requires DBIx::Class 0.08127 or later, and obsoletes the older DBIx::Class::Loader.</p>
<p>See DBIx::Class::Schema::Loader::Base for available options.</p> <h2>METHODS</h2> <h3>loader</h3>
<p>The loader object, as class data on your Schema. For methods available see DBIx::Class::Schema::Loader::Base and DBIx::Class::Schema::Loader::DBI.</p> <h3>loader_class</h3>
<dl> 
<dt>Argument: $loader_class</dt> 

</dl>
<p>Set the loader class to be instantiated when &quot;connection&quot; is called. If the classname starts with &quot;::&quot;, &quot;DBIx::Class::Schema::Loader&quot; is prepended. Defaults to &quot;storage_type&quot; in DBIx::Class::Schema (which must start with &quot;::&quot; when using DBIx::Class::Schema::Loader).</p>
<p>This is mostly useful for subclassing existing loaders or in conjunction with &quot;dump_to_dir&quot;.</p> <h3>loader_options</h3>
<dl> 
<dt>Argument: \%loader_options</dt> 

</dl>
<p>Example in Synopsis above demonstrates a few common arguments. For detailed information on all of the arguments, most of which are only useful in fairly complex scenarios, see the DBIx::Class::Schema::Loader::Base documentation.</p>
<p>If you intend to use &quot;loader_options&quot;, you must call &quot;loader_options&quot; before any connection is made, or embed the &quot;loader_options&quot; in the connection information itself as shown below. Setting &quot;loader_options&quot; after the connection has already been made is useless.</p> <h3>connection</h3>
<dl> 
<dt>Arguments: @args</dt> 
 
<dt>Return Value: $new_schema</dt> 

</dl>
<p>See &quot;connection&quot; in DBIx::Class::Schema for basic usage.</p>
<p>If the final argument is a hashref, and it contains the keys &quot;loader_options&quot; or &quot;loader_class&quot;, those keys will be deleted, and their values value will be used for the loader options or class, respectively, just as if set via the &quot;loader_options&quot; or &quot;loader_class&quot; methods above.</p>
<p>The actual auto-loading operation (the heart of this module) will be invoked as soon as the connection information is defined.</p> <h3>clone</h3>
<p>See &quot;clone&quot; in DBIx::Class::Schema.</p> <h3>dump_to_dir</h3>
<dl> 
<dt>Argument: $directory</dt> 

</dl>
<p>Calling this as a class method on either DBIx::Class::Schema::Loader or any derived schema class will cause all schemas to dump manual versions of themselves to the named directory when they are loaded. In order to be effective, this must be set before defining a connection on this schema class or any derived object (as the loading happens as soon as both a connection and loader_options are set, and only once per class).</p>
<p>See &quot;dump_directory&quot; in DBIx::Class::Schema::Loader::Base for more details on the dumping mechanism.</p>
<p>This can also be set at module import time via the import option &quot;dump_to_dir:/foo/bar&quot; to DBIx::Class::Schema::Loader, where &quot;/foo/bar&quot; is the target directory.</p>
<p>Examples:</p>

<pre>    # My::Schema isa DBIx::Class::Schema::Loader, and has connection info
    #   hardcoded in the class itself:
    perl -MDBIx::Class::Schema::Loader=dump_to_dir:/foo/bar -MMy::Schema -e1
    # Same, but no hard-coded connection, so we must provide one:
    perl -MDBIx::Class::Schema::Loader=dump_to_dir:/foo/bar -MMy::Schema -e 'My::Schema-&gt;connection(&quot;dbi:Pg:dbname=foo&quot;, ...)'
    # Or as a class method, as long as you get it done *before* defining a
    #  connection on this schema class or any derived object:
    use My::Schema;
    My::Schema-&gt;dump_to_dir('/foo/bar');
    My::Schema-&gt;connection(........);
    # Or as a class method on the DBIx::Class::Schema::Loader itself, which affects all
    #   derived schemas
    use My::Schema;
    use My::OtherSchema;
    DBIx::Class::Schema::Loader-&gt;dump_to_dir('/foo/bar');
    My::Schema-&gt;connection(.......);
    My::OtherSchema-&gt;connection(.......);
    # Another alternative to the above:
    use DBIx::Class::Schema::Loader qw| dump_to_dir:/foo/bar |;
    use My::Schema;
    use My::OtherSchema;
    My::Schema-&gt;connection(.......);
    My::OtherSchema-&gt;connection(.......);
</pre> <h3>make_schema_at</h3>
<dl> 
<dt>Arguments: $schema_class_name, \%loader_options, \@connect_info</dt> 
 
<dt>Return Value: $schema_class_name</dt> 

</dl>
<p>This function creates a DBIx::Class schema from an existing RDBMS schema. With the &quot;dump_directory&quot; option, generates a set of DBIx::Class classes from an existing database schema read from the given dsn. Without a &quot;dump_directory&quot;, creates schema classes in memory at runtime without generating on-disk class files.</p>
<p>For a complete list of supported loader_options, see DBIx::Class::Schema::Loader::Base</p>
<p>The last hashref in the &quot;\@connect_info&quot; can specify the &quot;loader_class&quot;.</p>
<p>This function can be imported in the usual way, as illustrated in these Examples:</p>

<pre>    # Simple example, creates as a new class 'New::Schema::Name' in
    #  memory in the running perl interpreter.
    use DBIx::Class::Schema::Loader qw/ make_schema_at /;
    make_schema_at(
        'New::Schema::Name',
        { debug =&gt; 1 },
        [ 'dbi:Pg:dbname=&quot;foo&quot;','postgres','',
          { loader_class =&gt; 'MyLoader' } # optionally
        ],
    );
    # Inside a script, specifying a dump directory in which to write
    # class files
    use DBIx::Class::Schema::Loader qw/ make_schema_at /;
    make_schema_at(
        'New::Schema::Name',
        { debug =&gt; 1, dump_directory =&gt; './lib' },
        [ 'dbi:Pg:dbname=&quot;foo&quot;','postgres','',
          { loader_class =&gt; 'MyLoader' } # optionally
        ],
    );
</pre>
<p>The last hashref in the &quot;\@connect_info&quot; is checked for loader arguments such as &quot;loader_options&quot; and &quot;loader_class&quot;, see &quot;connection&quot; for more details.</p> <h3>rescan</h3>
<dl> 
<dt>Return Value: @new_monikers</dt> 

</dl>
<p>Re-scans the database for newly added tables since the initial load, and adds them to the schema at runtime, including relationships, etc. Does not process drops or changes.</p>
<p>Returns a list of the new monikers added.</p> <h3>naming</h3>
<dl> 
<dt>Arguments: \%opts | $ver</dt> 

</dl>
<p>Controls the naming options for backward compatibility, see &quot;naming&quot; in DBIx::Class::Schema::Loader::Base for details.</p>
<p>To upgrade a dynamic schema, use:</p>

<pre>    __PACKAGE__-&gt;naming('current');
</pre>
<p>Can be imported into your dump script and called as a function as well:</p>

<pre>    naming('v4');
</pre> <h3>use_namespaces</h3>
<dl> 
<dt>Arguments: 1|0</dt> 

</dl>
<p>Controls the use_namespaces options for backward compatibility, see &quot;use_namespaces&quot; in DBIx::Class::Schema::Loader::Base for details.</p>
<p>To upgrade a dynamic schema, use:</p>

<pre>    __PACKAGE__-&gt;use_namespaces(1);
</pre>
<p>Can be imported into your dump script and called as a function as well:</p>

<pre>    use_namespaces(1);
</pre> <h2>KNOWN ISSUES</h2> <h3>Multiple Database Schemas</h3>
<p>See &quot;db_schema&quot; in DBIx::Class::Schema::Loader::Base.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Matt S Trout, all of the #dbix-class folks, and everyone who's ever sent in a bug report or suggestion.</p>
<p>Based on DBIx::Class::Loader by Sebastian Riedel</p>
<p>Based upon the work of IKEBE Tomohiro</p> <h2>AUTHORS</h2>
<p>Caelum: Rafael Kitover &lt;rkitover@cpan.org&gt;</p>
<p>Dag-Erling Smørgrav &lt;des@des.no&gt;</p>
<p>Matias E. Fernandez &lt;mfernandez@pisco.ch&gt;</p>
<p>SineSwiper: Brendan Byrd &lt;byrd.b@insightcom.com&gt;</p>
<p>TSUNODA Kazuya &lt;drk@drk7.jp&gt;</p>
<p>acmoore: Andrew Moore &lt;amoore@cpan.org&gt;</p>
<p>alnewkirk: Al Newkirk &lt;awncorp@cpan.org&gt;</p>
<p>andrewalker: André Walker &lt;andre@andrewalker.net&gt;</p>
<p>angelixd: Paul C. Mantz &lt;pcmantz@cpan.org&gt;</p>
<p>arc: Aaron Crane &lt;arc@cpan.org&gt;</p>
<p>arcanez: Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</p>
<p>ash: Ash Berlin &lt;ash@cpan.org&gt;</p>
<p>blblack: Brandon Black &lt;blblack@gmail.com&gt;</p>
<p>bphillips: Brian Phillips &lt;bphillips@cpan.org&gt;</p>
<p>btilly: Ben Tilly &lt;btilly@gmail.com&gt;</p>
<p>domm: Thomas Klausner &lt;domm@plix.at&gt;</p>
<p>ether: Karen Etheridge &lt;ether@cpan.org&gt;</p>
<p>gugu: Andrey Kostenko &lt;a.kostenko@rambler-co.ru&gt;</p>
<p>hobbs: Andrew Rodland &lt;arodland@cpan.org&gt;</p>
<p>ilmari: Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</p>
<p>jhannah: Jay Hannah &lt;jay@jays.net&gt;</p>
<p>jnap: John Napiorkowski &lt;jjn1056@yahoo.com&gt;</p>
<p>kane: Jos Boumans &lt;kane@cpan.org&gt;</p>
<p>mattp: Matt Phillips &lt;mattp@cpan.org&gt;</p>
<p>mephinet: Philipp Gortan &lt;philipp.gortan@apa.at&gt;</p>
<p>moritz: Moritz Lenz &lt;moritz@faui2k3.org&gt;</p>
<p>mst: Matt S. Trout &lt;mst@shadowcatsystems.co.uk&gt;</p>
<p>mstratman: Mark A. Stratman &lt;stratman@gmail.com&gt;</p>
<p>oalders: Olaf Alders &lt;olaf@wundersolutions.com&gt;</p>
<p>rbo: Robert Bohne &lt;rbo@cpan.org&gt;</p>
<p>rbuels: Robert Buels &lt;rbuels@gmail.com&gt;</p>
<p>ribasushi: Peter Rabbitson &lt;ribasushi@cpan.org&gt;</p>
<p>schwern: Michael G. Schwern &lt;mschwern@cpan.org&gt;</p>
<p>spb: Stephen Bennett &lt;spb@exherbo.org&gt;</p>
<p>timbunce: Tim Bunce &lt;timb@cpan.org&gt;</p>
<p>waawaamilk: Nigel McNie &lt;nigel@mcnie.name&gt;</p>
<p>... and lots of other folks. If we forgot you, please write the current maintainer or RT.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2006 - 2015 by the aforementioned &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class, DBIx::Class::Manual::Intro, DBIx::Class::Tutorial, DBIx::Class::Schema::Loader::Base</p>
