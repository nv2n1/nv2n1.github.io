---
title: "DBIx::Class::Manual::Intro(3)"
name: "dbix-class-manual-intro"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-manual-intro/"
description: "DBIx::Class::Manual::Intro – Introduction to DBIx::Class"
---

<p>DBIx::Class::Manual::Intro – Introduction to DBIx::Class</p> <h2>INTRODUCTION</h2>
<p>You're bored with SQL, and want a native Perl interface for your database? Or you've been doing this for a while with Class::DBI, and think there's a better way? You've come to the right place.</p> <h2>THE DBIx::Class WAY</h2>
<p>Here are a few simple tips that will help you get your bearings with DBIx::Class.</p> <h3>Tables become Result classes</h3>
<p>DBIx::Class needs to know what your Table structure looks like. You do that by defining Result classes. Result classes are defined by calling methods proxied to DBIx::Class::ResultSource. Each Result class defines one Table, which defines the Columns it has, along with any Relationships it has to other tables. (And oh, so much more besides) The important thing to understand:</p>

<pre>  A Result class == Table
</pre>
<p>(most of the time, but just bear with my simplification)</p> <h3>It's all about the ResultSet</h3>
<p>So, we've got some ResultSources defined. Now, we want to actually use those definitions to help us translate the queries we need into handy perl objects!</p>
<p>Let's say we defined a ResultSource for an &quot;album&quot; table with three columns: &quot;albumid&quot;, &quot;artist&quot;, and &quot;title&quot;. Any time we want to query this table, we'll be creating a DBIx::Class::ResultSet from its ResultSource. For example, the results of:</p>

<pre>  SELECT albumid, artist, title FROM album;
</pre>
<p>Would be retrieved by creating a ResultSet object from the album table's ResultSource, likely by using the &quot;search&quot; method.</p>
<p>DBIx::Class doesn't limit you to creating only simple ResultSets -- if you wanted to do something like:</p>

<pre>  SELECT title FROM album GROUP BY title;
</pre>
<p>You could easily achieve it.</p>
<p>The important thing to understand:</p>

<pre>  Any time you would reach for a SQL query in DBI, you are
  creating a DBIx::Class::ResultSet.
</pre> <h3>Search is like &quot;prepare&quot;</h3>
<p>DBIx::Class tends to wait until it absolutely must fetch information from the database. If you are returning a ResultSet, the query won't execute until you use a method that wants to access the data. (Such as &quot;next&quot;, or &quot;first&quot;)</p>
<p>The important thing to understand:</p>

<pre>  Setting up a ResultSet does not execute the query; retrieving
  the data does.
</pre> <h3>Search results are returned as Rows</h3>
<p>Rows of the search from the database are blessed into Result objects.</p> <h2>SETTING UP DBIx::Class</h2>
<p>Let's look at how you can set and use your first native DBIx::Class tree.</p>
<p>First we'll see how you can set up your classes yourself. If you want them to be auto-discovered, just skip to the next section, which shows you how to use DBIx::Class::Schema::Loader.</p> <h3>Setting it up manually</h3>
<p>First, you should create your base schema class, which inherits from DBIx::Class::Schema:</p>

<pre>  package My::Schema;
  use base qw/DBIx::Class::Schema/;
</pre>
<p>In this class you load your result_source (&quot;table&quot;, &quot;model&quot;) classes, which we will define later, using the <b>load_namespaces()</b> method:</p>

<pre>  # load My::Schema::Result::* and their resultset classes
  __PACKAGE__-&gt;load_namespaces();
</pre>
<p>By default this loads all the Result (Row) classes in the My::Schema::Result:: namespace, and also any resultset classes in the My::Schema::ResultSet:: namespace (if missing, the resultsets are defaulted to be DBIx::Class::ResultSet objects). You can change the result and resultset namespaces by using options to the &quot;load_namespaces&quot; in DBIx::Class::Schema call.</p>
<p>It is also possible to do the same things manually by calling &quot;load_classes&quot; for the Row classes and defining in those classes any required resultset classes.</p>
<p>Next, create each of the classes you want to load as specified above:</p>

<pre>  package My::Schema::Result::Album;
  use base qw/DBIx::Class::Core/;
</pre>
<p>Load any additional components you may need with the <b>load_components()</b> method, and provide component configuration if required. For example, if you want automatic row ordering:</p>

<pre>  __PACKAGE__-&gt;load_components(qw/ Ordered /);
  __PACKAGE__-&gt;position_column('rank');
</pre>
<p>Ordered will refer to a field called 'position' unless otherwise directed. Here you are defining the ordering field to be named 'rank'. (NOTE: Insert errors may occur if you use the Ordered component, but have not defined a position column or have a 'position' field in your row.)</p>
<p>Set the table for your class:</p>

<pre>  __PACKAGE__-&gt;table('album');
</pre>
<p>Add columns to your class:</p>

<pre>  __PACKAGE__-&gt;add_columns(qw/ albumid artist title rank /);
</pre>
<p>Each column can also be set up with its own accessor, data_type and other pieces of information that it may be useful to have -- just pass &quot;add_columns&quot; a hash:</p>

<pre>  __PACKAGE__-&gt;add_columns(albumid =&gt;
                            { accessor  =&gt; 'album',
                              data_type =&gt; 'integer',
                              size      =&gt; 16,
                              is_nullable =&gt; 0,
                              is_auto_increment =&gt; 1,
                            },
                          artist =&gt;
                            { data_type =&gt; 'integer',
                              size      =&gt; 16,
                              is_nullable =&gt; 0,
                            },
                          title  =&gt;
                            { data_type =&gt; 'varchar',
                              size      =&gt; 256,
                              is_nullable =&gt; 0,
                            },
                          rank =&gt;
                            { data_type =&gt; 'integer',
                              size      =&gt; 16,
                              is_nullable =&gt; 0,
                              default_value =&gt; 0,
                            }
                         );
</pre>
<p>DBIx::Class doesn't directly use most of this data yet, but various related modules such as HTML::FormHandler::Model::DBIC make use of it. Also it allows you to create your database tables from your Schema, instead of the other way around. See &quot;deploy&quot; in DBIx::Class::Schema for details.</p>
<p>See DBIx::Class::ResultSource for more details of the possible column attributes.</p>
<p>Accessors are created for each column automatically, so My::Schema::Result::Album will have <b>albumid()</b> (or <b>album()</b>, when using the accessor), <b>artist()</b> and <b>title()</b> methods.</p>
<p>Define a primary key for your class:</p>

<pre>  __PACKAGE__-&gt;set_primary_key('albumid');
</pre>
<p>If you have a multi-column primary key, just pass a list instead:</p>

<pre>  __PACKAGE__-&gt;set_primary_key( qw/ albumid artistid / );
</pre>
<p>Define this class' relationships with other classes using either &quot;belongs_to&quot; to describe a column which contains an ID of another Table, or &quot;has_many&quot; to make a predefined accessor for fetching objects that contain this Table's foreign key:</p>

<pre>  # in My::Schema::Result::Artist
  __PACKAGE__-&gt;has_many('albums', 'My::Schema::Result::Album', 'artist');
</pre>
<p>See DBIx::Class::Relationship for more information about the various types of available relationships and how you can design your own.</p> <h3>Using DBIx::Class::Schema::Loader</h3>
<p>This module (DBIx::Class::Schema::Loader) is an external module, and not part of the DBIx::Class distribution. It inspects your database, and automatically creates classes for all the tables in your schema.</p>
<p>The simplest way to use it is via the dbicdump script from the DBIx::Class::Schema::Loader distribution. For example:</p>

<pre>    $ dbicdump -o dump_directory=./lib \
        -o components='[&quot;InflateColumn::DateTime&quot;]' \
        MyApp::Schema dbi:mysql:mydb user pass
</pre>
<p>If you have a mixed-case database, use the &quot;preserve_case&quot; option, e.g.:</p>

<pre>    $ dbicdump -o dump_directory=./lib -o preserve_case=1 \
        -o components='[&quot;InflateColumn::DateTime&quot;]' \
        MyApp::Schema dbi:mysql:mydb user pass
</pre>
<p>If you are using Catalyst, then you can use the helper that comes with Catalyst::Model::DBIC::Schema:</p>

<pre>    $ script/myapp_create.pl model MyModel DBIC::Schema MyApp::Schema \
        create=static moniker_map='{ foo =&gt; &quot;FOO&quot; }' dbi:SQLite:./myapp.db \
        on_connect_do='PRAGMA foreign_keys=ON' quote_char='&quot;'
</pre>
<p>See Catalyst::Helper::Model::DBIC::Schema for more information on this helper.</p>
<p>See the DBIx::Class::Schema::Loader and DBIx::Class::Schema::Loader::Base documentation for more information on the many loader options.</p> <h3>Connecting</h3>
<p>To connect to your Schema, you need to provide the connection details or a database handle.</p>
<p><i>Via connection details</i></p>
<p>The arguments are the same as for &quot;connect&quot; in DBI:</p>

<pre>  my $schema = My::Schema-&gt;connect('dbi:SQLite:/home/me/myapp/my.db');
</pre>
<p>You can create as many different schema instances as you need. So if you have a second database you want to access:</p>

<pre>  my $other_schema = My::Schema-&gt;connect( $dsn, $user, $password, $attrs );
</pre>
<p>Note that DBIx::Class::Schema does not cache connections for you. If you use multiple connections, you need to do this manually.</p>
<p>To execute some SQL statements on every connect you can add them as an option in a special fifth argument to connect:</p>

<pre>  my $another_schema = My::Schema-&gt;connect(
      $dsn,
      $user,
      $password,
      $attrs,
      { on_connect_do =&gt; \@on_connect_sql_statments }
  );
</pre>
<p>See &quot;connect_info&quot; in DBIx::Class::Storage::DBI for more information about this and other special &quot;connect&quot;-time options.</p>
<p><i>Via a database handle</i></p>
<p>The supplied coderef is expected to return a single connected database handle (e.g. a DBI $dbh)</p>

<pre>  my $schema = My::Schema-&gt;connect (
    sub { Some::DBH::Factory-&gt;connect },
    \%extra_attrs,
  );
</pre> <h3>Basic usage</h3>
<p>Once you've defined the basic classes, either manually or using DBIx::Class::Schema::Loader, you can start interacting with your database.</p>
<p>To access your database using your $schema object, you can fetch a &quot;ResultSet&quot; in DBIx::Class::Manual::Glossary representing each of your tables by calling the &quot;resultset&quot; method.</p>
<p>The simplest way to get a record is by primary key:</p>

<pre>  my $album = $schema-&gt;resultset('Album')-&gt;find(14);
</pre>
<p>This will run a &quot;SELECT&quot; with &quot;albumid = 14&quot; in the &quot;WHERE&quot; clause, and return an instance of &quot;My::Schema::Result::Album&quot; that represents this row. Once you have that row, you can access and update columns:</p>

<pre>  $album-&gt;title('Physical Graffiti');
  my $title = $album-&gt;title; # $title holds 'Physical Graffiti'
</pre>
<p>If you prefer, you can use the &quot;set_column&quot; and &quot;get_column&quot; accessors instead:</p>

<pre>  $album-&gt;set_column('title', 'Presence');
  $title = $album-&gt;get_column('title');
</pre>
<p>Just like with Class::DBI, you call &quot;update&quot; to save your changes to the database (by executing the actual &quot;UPDATE&quot; statement):</p>

<pre>  $album-&gt;update;
</pre>
<p>If needed, you can throw away your local changes:</p>

<pre>  $album-&gt;discard_changes if $album-&gt;is_changed;
</pre>
<p>As you can see, &quot;is_changed&quot; allows you to check if there are local changes to your object.</p> <h3>Adding and removing rows</h3>
<p>To create a new record in the database, you can use the &quot;create&quot; method. It returns an instance of &quot;My::Schema::Result::Album&quot; that can be used to access the data in the new record:</p>

<pre>  my $new_album = $schema-&gt;resultset('Album')-&gt;create({
    title  =&gt; 'Wish You Were Here',
    artist =&gt; 'Pink Floyd'
  });
</pre>
<p>Now you can add data to the new record:</p>

<pre>  $new_album-&gt;label('Capitol');
  $new_album-&gt;year('1975');
  $new_album-&gt;update;
</pre>
<p>Likewise, you can remove it from the database:</p>

<pre>  $new_album-&gt;delete;
</pre>
<p>You can also remove records without retrieving them first, by calling delete directly on a ResultSet object.</p>

<pre>  # Delete all of Falco's albums
  $schema-&gt;resultset('Album')-&gt;search({ artist =&gt; 'Falco' })-&gt;delete;
</pre> <h3>Finding your objects</h3>
<p>DBIx::Class provides a few different ways to retrieve data from your database. Here's one example:</p>

<pre>  # Find all of Santana's albums
  my $rs = $schema-&gt;resultset('Album')-&gt;search({ artist =&gt; 'Santana' });
</pre>
<p>In scalar context, as above, &quot;search&quot; returns a DBIx::Class::ResultSet object. It can be used to peek at the first album returned by the database:</p>

<pre>  my $album = $rs-&gt;first;
  print $album-&gt;title;
</pre>
<p>You can loop over the albums and update each one:</p>

<pre>  while (my $album = $rs-&gt;next) {
    print $album-&gt;artist . ' - ' . $album-&gt;title;
    $album-&gt;year(2001);
    $album-&gt;update;
  }
</pre>
<p>Or, you can update them all at once:</p>

<pre>  $rs-&gt;update({ year =&gt; 2001 });
</pre>
<p>In list context, the &quot;search&quot; method returns all of the matching rows:</p>

<pre>  # Fetch immediately all of Carlos Santana's albums
  my @albums = $schema-&gt;resultset('Album')-&gt;search(
    { artist =&gt; 'Carlos Santana' }
  );
  foreach my $album (@albums) {
    print $album-&gt;artist . ' - ' . $album-&gt;title;
  }
</pre>
<p>We also provide a handy shortcut for doing a &quot;LIKE&quot; search:</p>

<pre>  # Find albums whose artist starts with 'Jimi'
  my $rs = $schema-&gt;resultset('Album')-&gt;search_like({ artist =&gt; 'Jimi%' });
</pre>
<p>Or you can provide your own &quot;WHERE&quot; clause:</p>

<pre>  # Find Peter Frampton albums from the year 1986
  my $where = 'artist = ? AND year = ?';
  my @bind  = ( 'Peter Frampton', 1986 );
  my $rs    = $schema-&gt;resultset('Album')-&gt;search_literal( $where, @bind );
</pre>
<p>The preferred way to generate complex queries is to provide a SQL::Abstract::Classic-compatible construct to &quot;search&quot;:</p>

<pre>  my $rs = $schema-&gt;resultset('Album')-&gt;search({
    artist  =&gt; { '!=', 'Janis Joplin' },
    year    =&gt; { '&lt;' =&gt; 1980 },
    albumid =&gt; { '-in' =&gt; [ 1, 14, 15, 65, 43 ] }
  });
</pre>
<p>This results in something like the following &quot;WHERE&quot; clause:</p>

<pre>  WHERE artist != 'Janis Joplin'
    AND year &lt; 1980
    AND albumid IN (1, 14, 15, 65, 43)
</pre>
<p>For more examples of complex queries, see DBIx::Class::Manual::Cookbook.</p>
<p>The search can also be modified by passing another hash with attributes:</p>

<pre>  my @albums = My::Schema-&gt;resultset('Album')-&gt;search(
    { artist =&gt; 'Bob Marley' },
    { rows =&gt; 2, order_by =&gt; { -desc =&gt; 'year' } }
  );
</pre>
<p>@albums then holds the two most recent Bob Marley albums.</p>
<p>For more information on what you can do with a DBIx::Class::ResultSet, see &quot;METHODS&quot; in DBIx::Class::ResultSet.</p>
<p>For a complete overview of the available attributes, see &quot;ATTRIBUTES&quot; in DBIx::Class::ResultSet.</p> <h2>NOTES</h2> <h3>The Significance and Importance of Primary Keys</h3>
<p>The concept of a primary key in DBIx::Class warrants special discussion. The formal definition (which somewhat resembles that of a classic RDBMS) is <i>a unique constraint that is least</i> <i>likely to change after initial row creation</i>. However this is where the similarity ends. Any time you call a CRUD operation on a row (e.g. delete, update, discard_changes, etc.) DBIx::Class will use the values of the primary key columns to populate the &quot;WHERE&quot; clause necessary to accomplish the operation. This is why it is important to declare a primary key on all your result sources <b>even if the underlying RDBMS does not have one</b>. In a pinch one can always declare each row identifiable by all its columns:</p>

<pre> __PACKAGE__-&gt;set_primary_key(__PACKAGE__-&gt;columns);
</pre>
<p>Note that DBIx::Class is smart enough to store a copy of the PK values before any row-object changes take place, so even if you change the values of PK columns the &quot;WHERE&quot; clause will remain correct.</p>
<p>If you elect not to declare a &quot;primary key&quot;, DBIx::Class will behave correctly by throwing exceptions on any row operation that relies on unique identifiable rows. If you inherited datasets with multiple identical rows in them, you can still operate with such sets provided you only utilize DBIx::Class::ResultSet CRUD methods: search, update, delete</p>
<p>For example, the following would not work (assuming &quot;People&quot; does not have a declared PK):</p>

<pre> my $result = $schema-&gt;resultset('People')
                   -&gt;search({ last_name =&gt; 'Dantes' })
                    -&gt;next;
 $result-&gt;update({ children =&gt; 2 }); # &lt;-- exception thrown because $result isn't
                                  # necessarily unique
</pre>
<p>So instead the following should be done:</p>

<pre> $schema-&gt;resultset('People')
         -&gt;search({ last_name =&gt; 'Dantes' })
          -&gt;update({ children =&gt; 2 }); # &lt;-- update's ALL Dantes to have children of 2
</pre> <h3>Problems on RHEL5/CentOS5</h3>
<p>There used to be an issue with the system perl on Red Hat Enterprise Linux 5, some versions of Fedora and derived systems. Further information on this can be found in DBIx::Class::Manual::Troubleshooting</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>DBIx::Class::Manual::Cookbook</dd>
</dl> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
