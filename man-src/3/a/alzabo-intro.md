---
title: "Alzabo::Intro(3)"
name: "alzabo-intro"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-intro/"
description: "Alzabo::Intro – Introductory information about Alzabo"
---

<p>Alzabo::Intro – Introductory information about Alzabo</p> <h2>DESCRIPTION</h2>
<p>This document provides an introduction to the basics of using Alzabo, primarily focused on the RDBMS-OO mapping functionality.</p> <h2>CREATING A SCHEMA</h2>
<p>The first thing you'll want to do is create a schema. The easiest way to do this is to reverse engineer an existing schema. The Mason GUI, available in the separate &quot;Alzabo::GUI::Mason&quot; distribution, provides another means of creating a schema.</p>
<p>And of course, you can create one through a custom Perl script which uses the various &quot;Alzabo::Create::*&quot; classes. Here's the beginning of such a script:</p>

<pre>  use Alzabo::Create::Schema;
  eval
  {
      my $s = Alzabo::Create::Schema-&gt;new( name  =&gt; 'foo',
                                           rdbms =&gt; 'MySQL' );
      my $table = $s-&gt;make_table( name =&gt; 'some_table' );
      my $a_col = $table-&gt;make_column( name =&gt; 'a_column',
                                       type =&gt; 'int',
                                       nullable   =&gt; 0,
                                       sequenced  =&gt; 0,
                                       attributes =&gt; [ 'unsigned' ] );
      $table-&gt;add_primary_key($a_col);
      my $b_col = $table-&gt;make_column( name =&gt; 'b_column',
                                       type =&gt; 'varchar',
                                       length   =&gt; 240,
                                       nullable =&gt; 0 );
      $table-&gt;make_index( columns =&gt; [ { column =&gt; $b_col,
                                         prefix =&gt; 10 } ] );
      ...
      $s-&gt;save_to_file;
  };
  if ($@) { handle exceptions }
</pre> <h2>USAGE EXAMPLES</h2>
<p>Alzabo is a powerful tool but as with many powerful tools it can also be a bit overwhelming at first. The easiest way to understand some of its basic capabilities is through some examples. Let's first assume that you've created the following schema:</p>

<pre>  TABLE: Movie
  movie_id                 tinyint      -- primary key
  title                    varchar(200)
  release_year             year
  TABLE: Person
  person_id                tinyint      -- primary key
  name                     varchar(200)
  birthdate                date
  birthplace_location_id   tinyint      -- foreign key to location
  TABLE: Job
  job_id                   tinyint      -- primary key
  job                      varchar(200) -- something like 'actor' or 'director'
  TABLE: Credit
  movie_id                 tinyint      -- primary key part 1, foreign key to movie
  person_id                tinyint      -- primary key part 2, foreign key to person
  job_id                   tinyint      -- primary key part 3, foreign key to job
  TABLE: Location
  location_id              tinyint      -- primary key
  location                 varchar(200) -- 'New York City' or 'USA'
  parent_location_id       tinyint      -- foreign key to location
</pre> <h3>Fetching data</h3>
<p>In Alzabo, data is returned in the form of a row object. This object can be used to access the data for an individual row.</p>
<p>Unless you are retrieving a row via a unique identifier (usually its primary key), you will be given a cursor object. This is quite similar to how &quot;DBI&quot; uses statement handles and is done for similar reasons.</p>
<p>First of all, let's do something simple. Let's assume I have a person_id value and I want to find all the movies that they were in and print the title, year of release, and the job they did in the movie. Here's what it looks like:</p>

<pre>  my $schema = Alzabo::Runtime::Schema-&gt;load_from_file( name =&gt; 'movies' );
  my $person_t = $schema-&gt;table('Person');
  my $credit_t = $schema-&gt;table('Credit');
  my $movie_t  = $schema-&gt;table('Movie');
  my $job_t    = $schema-&gt;table('Job');
  # returns a row representing this person.
  my $person = $person_t-&gt;row_by_pk( pk =&gt; 42 );
  # all the rows in the credit table that have the person_id of 42.
  my $cursor =
      $person-&gt;rows_by_foreign_key
          ( foreign_key =&gt;
            $person_t-&gt;foreign_keys_by_table($credit_t) );
  print $person-&gt;select('name'), &quot; was in the following films:\n\n&quot;;
  while (my $credit = $cursor-&gt;next)
  {
      # rows_by_foreign_key returns a RowCursor object.  We immediately
      # call its next method, knowing it will only have one row (if
      # it doesn't then our referential integrity is in trouble!)
      my $movie =
          $credit-&gt;rows_by_foreign_key
              ( foreign_key =&gt;
                $credit_t-&gt;foreign_keys_by_table($movie_t) )-&gt;next;
      my $job =
          $credit-&gt;rows_by_foreign_key
              ( foreign_key =&gt;
                $credit_t-&gt;foreign_keys_by_table($job_t) )-&gt;next;
      print $movie-&gt;select('title'), &quot; released in &quot;, $movie-&gt;select('release_year'), &quot;\n&quot;;
      print '  ', $job-&gt;('job'), &quot;\n&quot;;
  }
</pre>
<p>A more sophisticated version of this code would take into account that a person can do more than one job in the same movie.</p>
<p>The method names are quite verbose, so let's redo the example using &quot;Alzabo::MethodMaker&quot;:</p>

<pre>  # Assume that the method_namer() subroutine pluralizes things as one
  # would expect.
  use Alzabo::MethodMaker( schema      =&gt; 'movies',
                           all         =&gt; 1,
                           name_maker  =&gt; \&amp;method_namer );
  my $schema = Alzabo::Runtime::Schema-&gt;load_from_file( name =&gt; 'movies' );
  # instantiates a row representing this person.
  my $person = $schema-&gt;Person-&gt;row_by_pk( pk =&gt; 42 );
  # all the rows in the credit table that have the person_id of 42.
  my $cursor = $person-&gt;Credits;
  print $person-&gt;name, &quot; was in the following films:\n\n&quot;;
  while (my $credit = $cursor-&gt;next)
  {
      my $movie = $credit-&gt;Movie;
      my $job = $credit-&gt;Job;
      print $movie-&gt;title, &quot; released in &quot;, $movie-&gt;release_year, &quot;\n&quot;;
      print '  ', $job-&gt;job, &quot;\n&quot;;
  }
</pre> <h3>Updating data</h3>
<p>Updates are done by calling the &quot;update()&quot; method on a row object:</p>

<pre>  $movie-&gt;update( title =&gt; 'Chungking Express',
                  year  =&gt; 1994 );
</pre>
<p>If you are using &quot;Alzabo::MethodMaker&quot;, the per-column accessors it generates for row objects can be used to set a column's value:</p>

<pre>  $movie-&gt;title('Chungking Express');
</pre>
<p>Be careful with this, though, because updates are done immediately against the RDBMS, meaning each call to a setter method issues an &quot;UPDATE&quot; query. It's much more efficient to call the &quot;update()&quot; method once with multiple values.</p> <h3>Deleting data</h3>
<p>To delete a row, just call it's &quot;delete()&quot; method:</p>

<pre>  $movie-&gt;delete;
</pre> <h3>Validating data</h3>
<p>Let's assume that we've been passed a hash of values representing an update to the location table. Here's a way of making sure that that this update won't lead to a loop in terms of the parent/child relationships.</p>

<pre>  sub update_location
  {
      my $self = shift; # this is the row object
      my %data = @_;
      if ( $data{parent_location_id} )
      {
          my $parent_location_id = $data{parent_location_id};
          my $location_t = $schema-&gt;table('Location');
          while ( my $location =
                  $location_t-&gt;row_by_pk( pk =&gt; $parent_location_id ) )
          {
              die &quot;Insert into location would create loop&quot;
                  if $location-&gt;select('parent_location_id') == $data{location_id};
              $parent_location_id = $location-&gt;select('parent_location_id');
          }
      }
  }
</pre>
<p>Once again, let's rewrite the code to use &quot;Alzabo::MethodMaker&quot;:</p>

<pre>  sub update_location
  {
      my $self = shift; # this is the row object
      my %data = @_;
      if ( $data{parent_location_id} )
      {
          my $location = $self;
          while ( my $location = $location-&gt;parent )
          {
              die &quot;Insert into location would create loop&quot;
                  if $location-&gt;parent_location_id == $data{location_id};
          }
      }
  }
</pre> <h3>Using SQL functions</h3>
<p>Each subclass of Alzabo::SQLMaker is capable of exporting functions that allow you to use all the SQL functions that your RDBMS provides. These functions are normal Perl functions. They take as arguments normal scalars (strings and numbers), &quot;Alzabo::Column&quot; objects, or the return value of another SQL function. They may be used to select data via the &quot;select()&quot; and &quot;function()&quot; methods in both the &quot;Alzabo::Runtime::Table&quot; and &quot;Alzabo::Runtime::Schema&quot; classes. They may also be used as part of updates, inserts, and where clauses in any place that is valid SQL.</p>
<p>Examples:</p>

<pre> use Alzabo::SQLMaker::MySQL qw(MAX NOW PI);
 my $max =
     $table-&gt;function( select =&gt; MAX( $table-&gt;column('budget') ),
                       where  =&gt; [ $table-&gt;column('country'), '=', 'USA' ] );
 $table-&gt;insert( values =&gt; { create_date =&gt; NOW() } );
 $row-&gt;update( pi =&gt; PI() );
 my $cursor =
     $table-&gt;rows_where( where =&gt;
                         [ $table-&gt;column('expire_date'), '&lt;=', NOW() ] );
 my $cursor =
     $table-&gt;rows_where( where =&gt;
                         [ LENGTH( $table-&gt;column('password') ), '&lt;=', 5 ] );
</pre>
<p>The documentation for the Alzabo::SQLMaker subclass for your RDBMS will contain a detailed list of all exportable functions.</p> <h3>Row Objects Not in the Database</h3>
<p>Sometimes you'll want to create an object with the row object API, but which does not represent a row in the database. See the &quot;Alzabo::Runtime::Row&quot; documentation for details on how these objects can be created.</p> <h3>Changing the schema</h3>
<p>In MySQL, there are a number of various types of integers. The type &quot;TINYINT&quot; can hold values from -128 to 127. But what if have more than 127 movies? And if that's the case we might have more than 127 people too.</p>
<p>For safety's sake, it might be best to make all of the primary key integer columns &quot;INT&quot; columns instead. And while we're at it we want to make them &quot;UNSIGNED&quot; as well, as we don't need to insert negative numbers into these columns.</p>
<p>You could break out the RDBMS manual (because you probably forgot the exact &quot;ALTER TABLE&quot; syntax you'll need). Or you could use Alzabo. Note that this time we use a &quot;Alzabo::Create::Schema&quot; object, not &quot;Alzabo::Runtime::Schema&quot;.</p>

<pre>  my $schema = Alzabo::Create::Schema-&gt;load_from_file( name =&gt; 'movies' );
  foreach my $t ( $schema-&gt;tables )
  {
      foreach my $c ( $t-&gt;columns )
      {
           if ( $c-&gt;is_primary_key and lc $c-&gt;type eq 'tinyint' )
           {
                $c-&gt;set_type('int');
                $c-&gt;add_attribute('unsigned');
           }
      }
  }
  $schema-&gt;create( user =&gt; 'user', password =&gt; 'password' );
  $schema-&gt;save_to_file;
</pre>
<p>Because Alzabo keeps track of the schema's state the last time it was created in the RDBMS, the &quot;create()&quot; method here will generate the appropriate SQL to alter the RDBMS schema so that it matches the schema as defined in Alzabo.</p> <h2>TRANSACTIONS</h2>
<p>Alzabo uses transactions internally in order to guarantee consistency. Obviously, if you are using a database such as MySQL (without InnoDB) that does not support transactions, this is not possible.</p>
<p>If you would like to use transactions explicitly in your code, please make sure to use the &quot;Alzabo::Schema&quot; class's &quot;begin_work()&quot;, &quot;commit()&quot;, and &quot;rollback()&quot; methods.</p> <h2>EXCEPTIONS</h2>
<p>Alzabo uses exceptions as its error reporting mechanism. This means that all calls to its methods should be wrapped in &quot;eval{}&quot;. This is less onerous than it sounds. In general, there's no reason not to wrap all of your calls in one large eval block. Then at the end of the block simply check the value of $@.</p>
<p>Also see the &quot;Alzabo::Exceptions&quot; documentation, which lists all of the different exception used by Alzabo.</p>
<p>This is similar to using &quot;DBI&quot; with the &quot;RaiseError&quot; attribute set to a true value.</p>
<p>Its important to note that some methods (such as the driver's &quot;rollback()&quot; method) may use &quot;eval&quot; internally. This means that if you intend to use them as part of the cleanup after an exception, you may need to store the original exception in another variable, as $@ will be overwritten at the next &quot;eval&quot;.</p>
<p>In addition, some methods you might use during cleanup can throw exceptions of their own.</p>
<p>This is the point where I start wishing Perl had a <b>real</b> exception handling mechanism built into the language.</p> <h2>BACKWARDS COMPATIBILITY</h2>
<p>Because Alzabo saves the schema objects to disk as raw data structures using the &quot;Storable&quot; module, it is possible for a new version of Alzabo to be incompatible with a saved schema.</p>
<p>As of Alzabo version 0.65, Alzabo can now detect older schemas and will attempt to update them if possible.</p>
<p>When you attempt to load a schema, whether of the &quot;Alzabo::Create::Schema&quot; or &quot;Alzabo::Runtime::Schema&quot; classes, Alzabo will determine what version of Alzabo created that schema.</p>
<p>If updates are necessary, Alzabo will first back up your existing files with the extension <i>.bak.v{version}</i>, where &quot;{version}&quot; is the version of Alzabo which created the schema.</p>
<p>Then it will alter the schema as necessary and save it to disk.</p>
<p>This will all happen transparently, as long as the process which initiated this process can write to the schema files and the directory they are in.</p>
<p>Alzabo will need the &quot;Alzabo::Create::*&quot; classes to update the schema. If these have not been loaded already, Alzabo will do so and issue a warning to say that this has happened, in case you would like to restart the process without these classes loaded.</p> <h2>MULTIPLE COPIES OF THE SAME SCHEMA</h2>
<p>It is possible to use the same schema definition with multiple copies of that schema in the RDBMS. This can be done by setting the &quot;schema_name&quot; parameter whenever you call a method that connects to the RDBMS, such as &quot;Alzabo::Create::Schema-&gt;create&quot; or &quot;Alzabo::Runtime::Schema-&gt;connect&quot;. This will override the default, the schema's name as given when it was first created via &quot;Alzabo::Create::Schema-&gt;new&quot;.</p>
<p>Every time you call &quot;create()&quot; or &quot;sync_backend()&quot;, the schema will consider itself to have been instantiated. This means that if you call &quot;create()&quot; twice, each time with a different &quot;schema_name&quot; parameter, then you will probably not be able to generate useful diffs via the &quot;make_sql()&quot; method in the future.</p>
<p>This is a bug that is unlikely to be fixed.</p> <h2>MULTIPLE RDBMS SUPPORT</h2>
<p>Alzabo aims to be as cross-platform as possible. To that end, RDBMS specific operations are contained in several module hierarchies. The goal here is to isolate RDBMS-specific behavior and try to provide generic wrappers around it, inasmuch as is possible.</p>
<p>The first, the &quot;Alzabo::Driver::*&quot; hierarchy, is used to handle communication with the database. It uses &quot;DBI&quot; and the appropriate &quot;DBD::*&quot; module to handle communications. It provides a higher level of abstraction than &quot;DBI&quot;, requiring that the RDBMS specific modules implement methods to do such things as create databases or return the next value in a sequence.</p>
<p>The second, the &quot;Alzabo::RDBMSRules::*&quot; hierarchy, is used during schema creation in order to validate user input such as schema and table names. It also generates DDL SQL to create the database or turn one schema into another (sort of a SQL diff). Finally, it also handles reverse engineering of an existing database.</p>
<p>The &quot;Alzabo::SQLMaker::*&quot; hierarchy is used to generate DML SQL and handle bound parameters.</p>
<p>The RDBMS to be used is specified when creating the schema. Currently, there is no easy way to convert a schema from one RDBMS to another, though this is a future goal.</p> <h2>REFERENTIAL INTEGRITY</h2>
<p>Alzabo can maintain referential integrity in your database based on the relationships you have defined. This can be toggled via the &quot;Alzabo::Runtime::Schema-&gt;set_referential_integrity()&quot; method.</p>
<p>Alzabo enforces these referential integrity rules:</p>
<ul> <li>Inserts <p>An attempt to insert a value into a table's foreign key column(s) will fail if the value does not exist in the foreign table.</p> <p>If a table is dependent on another table, any columns from the dependent table involved in the relationship will be treated as not nullable.</p> <p>If the relationship is one-to-one, all columns involved in the foreign key will be treated as if they had a unique constraint on them (as a group if there is more than one) unless any of the columns being inserted are NULL.</p> <p>The exception to this rule is that no attempt is made to enforce constraints on a table's primary key, as that could conceivably make it impossible to insert a row into the table.</p> </li> <li>Updates <p>Updates follow the same rules as inserts.</p> </li> <li>Deletes <p>When a row is deleted, foreign tables which are dependent on the one being deleted will have the relevant rows deleted. Otherwise, the foreign table's related column(s) will simply be set to NULL.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
