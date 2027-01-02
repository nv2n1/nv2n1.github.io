---
title: "UR::Manual::Tutorial(3)"
name: "ur-manual-tutorial"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-manual-tutorial/"
description: "UR::Manual::Tutorial – Step-by-step guide to building a set of classes for a simple database schema"
---

<p>UR::Manual::Tutorial – Step-by-step guide to building a set of classes for a simple database schema</p> <h2>Overview</h2>
<p>We'll use the familiar &quot;Music Database&quot; example used in many ORM tutorials:</p>
<p>Our database has the following basic entities and relationships:</p>
<ul> <li>One artist can have many CDs</li> <li>One CD belongs to one artist</li> <li>one CD can have many tracks</li> <li>one track belongs to one CD</li>
</ul> <h2>The &quot;ur&quot; command-line program</h2>
<p>The tool for working with UR from the command line is 'ur' . It is installed with the UR module suite.</p>
<p>Just type &quot;ur&quot; and hit enter, to see a list of valid ur commands: <br/> &gt; ur <br/> Sub-commands for ur: <br/> init NAMESPACE [DB] initialize a new UR app in one command <br/> define ... define namespaces, data sources and classes <br/> describe CLASSES-OR-MODULES show class properties, relationships, meta-data <br/> update ... update parts of the source tree of a UR namespace <br/> list ... list objects, classes, modules <br/> sys ... service launchers <br/> test ... tools for testing and debugging</p>
<p>The &quot;ur&quot; command works a lot like the &quot;svn&quot; command: it is the entry point for a list of other subordinate commands.</p>
<ul> <li>Typing something like &quot;ur browser&quot; will run the browser tool.</li> <li>Typing something like &quot;ur define&quot; will give another list, of even more granular commands which are under &quot;ur define&quot;:</li>
</ul>

<pre>  &gt; ur define
  Sub-commands for ur define:
   namespace  NSNAME               create a new namespace tree and top-level module 
   db         URI NAME             add a data source to the current namespace       
   class      --extends=? [NAMES]  Add one or more classes to the current namespace
</pre>
<p>At any point, you can put '--help' as a command line argument and get some (hopefully) helpful documentation.</p>
<p>In many cases, the output also resembles svn's output where the first column is a character like 'A' to represent something being added, 'D' for deleted, etc.</p>
<p>(NOTE: The &quot;ur&quot; command, uses the Command API, an API for objects which follow the command-pattern. See UR::Command for more details on writing tools like this.</p> <h2>Define a UR Namespace</h2>
<p>A UR namespace is the top-level object that represents your data's class structure in the most general way. For this new project, we'll need to create a new namespace, perhaps within a testing directory.</p>

<pre>  ur define namespace Music
</pre>
<p>And you should see output like this:</p>

<pre>  A   Music (UR::Namespace)
  A   Music::Vocabulary (UR::Vocabulary)
  A   Music::DataSource::Meta (UR::DataSource::Meta)
  A   Music/DataSource/Meta.sqlite3-dump (Metadata DB skeleton)
</pre>
<p>showing that it created 3 classes for you, Music, Music::Vocabulary and Music::DataSource::Meta, and shows what classes those inherit from. In addition, it has also created a file to hold your metadata. Other parts of the documentation give a more thorough description of Vocabulary and Metadata classes.</p> <h2>Define a Data Source</h2>
<p>A UR DataSource is an object representing the location of your data. It's roughly analogous to a Schema class in DBIx::Class, or the &quot;Base class&quot; in Class::DBI.</p>
<p>Note: Because UR can be used with objects which do NOT live in a database, using a data source is optional, but is the most common case.</p>
<p>Most ur commands operate in the context of a Namespace, including the one to create a datasource, so you need to be within the Music's Namespace's directory:</p>

<pre>  cd Music
</pre>
<p>and then define the datasource. We specify the data source's type as a sub-command, and the name with the --dsname argument. For this example, we'll use a brand new SQLite database. For some other, perhaps already existing database, give its connect string instead.</p>

<pre>  ur define db dbi:SQLite:/var/lib/music.sqlite3 Example
</pre>
<p>which generates this output:</p>

<pre>  A   Music::DataSource::Example (UR::DataSource::SQLite,UR::Singleton)
     ...connecting...
     ....ok
</pre>
<p>and creates a symlink to the database at: <br/> Music/DataSource/Example.sqlite3</p>
<p>and shows that it created a class for your data source called Music::DataSource::Example, which inherits from UR::DataSource::SQLite. It also created an empty database file and connected to it to confirm that everything is OK.</p> <h2>Create the database tables</h2>
<p>Here are the table creation statements for our example database. Put them into a file with your favorite editor and call it example-db.schema.txt:</p>

<pre>  CREATE TABLE artist (
     artist_id INTEGER NOT NULL PRIMARY KEY,
     name TEXT NOT NULL
  );
  CREATE TABLE cd (
     cd_id INTEGER NOT NULL PRIMARY KEY,
     artist_id INTEGER NOT NULL CONSTRAINT CD_ARTIST_FK REFERENCES artist(artist_id),
     title TEXT NOT NULL,
     year INTEGER
  );
  CREATE TABLE track (
     track_id INTEGER NOT NULL PRIMARY KEY,
     cd_id INTEGER NOT NULL CONSTRAINT TRACK_CD_FK REFERENCES cd(cd_id),
     title TEXT NOT NULL
  );
</pre>
<p>This new SQLite data source assumes the database file will have the pathname Music/DataSource/Example.sqlite3. You can populate the database schema like this:</p>

<pre>  sqlite3 DataSource/Example.sqlite3 &lt; example-db.schema.txt
</pre> <h2>Create your data classes</h2>
<p>Now we're ready to create the classes that will store your data in the database.</p>
<p>You could write those classes by hand, but it's easiest to start with an autogenerated group built from the database schema:</p>

<pre>  ur update classes-from-db
</pre>
<p>is the command that performs all the magic. You'll see it go through several steps:</p>
<dl> 
<dt>1. Find all the defined datasources within the current namespace</dt> 
 
<dt>2. Query the data sources about what tables, columns, constraints and foreign keys are present</dt> 
 
<dt>3. Load up all the classes in the current namespace</dt> 
 
<dt>4. Figure out what the differences are between the database schema and the class structure</dt> 
 
<dt>5. Alter the class metadata to match the database schema</dt> 
 
<dt>6. Use the new class metadata to write headers on the Perl module files in the namespace</dt> 

</dl>
<p>There will now be a Perl module for each database table. For example, in Cd.pm:</p>

<pre>  package Music::Cd;
  
  use strict;
  use warnings;
  
  use Music;
  class Music::Cd {
      table_name =&gt; 'CD',
      id_by =&gt; [
          cd_id =&gt; { is =&gt; 'INTEGER' },
      ],
      has =&gt; [
          artist    =&gt; { is =&gt; 'Music::Artist', id_by =&gt; 'artist_id', constraint_name =&gt; 'CD_ARTIST_FK' },
          artist_id =&gt; { is =&gt; 'INTEGER' },
          title     =&gt; { is =&gt; 'TEXT' },
          year      =&gt; { is =&gt; 'INTEGER', is_optional =&gt; 1 },
      ],
      schema_name =&gt; 'Example',
      data_source =&gt; 'Music::DataSource::Example',
  };
  
  1;
</pre>
<p>The first few lines are what you would see in any Perl module. The keyword &quot;class&quot; tells the UR system to define a new class, and lists the properties of the new class. Some of the important parts are that instances of this class come from the Music::DataSource::Example datasource, in the table 'CD'. This class has 4 direct properties (cd_id, artist_id, title and year), and one indirect property (artist). Instances are identified by the cd_id property.</p>
<p>Methods are automatically created to match the property names. If you have an instance of a CD, say $cd, you can get the value of the title with &quot;$cd-&gt;title&quot;. To get back the artist object that is related to that CD, &quot;$cd-&gt;artist&quot;.</p> <h2>CRUD (Create, Read, Update, Delete)</h2> <h3>Create</h3>
<p>Creating new object instances is done with the create method; its arguments are key-value pairs of properties and their values.</p>

<pre>  #!/usr/bin/perl
  use strict;
  use Music;
  my $obj1 = Music::Artist-&gt;create(name =&gt; 'Elvis');
  my $obj2 = Music::Artist-&gt;create(name =&gt; 'The Beatles');
  UR::Context-&gt;commit();
</pre>
<p>And that's it. After this script runs, there will be 2 rows in the Artist table.</p>
<p>Just a short aside about that last line... All the changes to your objects while the program runs (creates, updates, deletes) exist only in memory. The current &quot;Context&quot; manages that knowledge. Those changes are finally pushed out to the underlying data sources with that last line.</p> <h3>Read</h3>
<p>Retrieving object instances from the database is done with the get() method. A get() with no arguments will return a list of all the objects in the table.</p>

<pre>  @all_cds = Music::Cd-&gt;get();
</pre>
<p>If you know the &quot;id&quot; (primary key) value of the objects you're interested in, you can pass that &quot;id&quot; value as a single argument to get:</p>

<pre>  $cd = Music::Cd-&gt;get(3);
</pre>
<p>An arrayref of identity values can be passed-in as well. Note that if you query is going to return more than one item, and it is called in scalar context, it will generate an exception.</p>

<pre>  @some_cds = Music::Cd-&gt;get([1, 2, 4]);
</pre>
<p>To filter the return list by a property other than the ID property, give a list of key-value pairs:</p>

<pre>  @some_cds = Music::Cd-&gt;get(artist_id =&gt; 3);
</pre>
<p>This will return all the CDs with the artist ID 5, 6 or 10.</p>

<pre>  @some_cds = Music::Cd-&gt;get(artist_id =&gt; [5, 6, 10]);
</pre>
<p><b>get()</b> filters support operators other than strict equality. This will return a list of CDs with artist ID 2 and have the word 'Ticket' somewhere in the title.</p>

<pre>  @some_cds = Music::Cd-&gt;get(artist_id=&gt; 2, title =&gt; { operator =&gt; 'like', value =&gt; '%Ticket%'} );
</pre>
<p>To search for NULL fields, use undef as the value:</p>

<pre>  @cds_with_no_year = Music::Cd-&gt;get(year =&gt; undef);
</pre> <h3>get_or_create</h3>
<p>get_or_create() is used to retrieve an instance from the database if it exists, or create a new one if it does not.</p>

<pre>  $possibly_new = Music::Artist-&gt;get_or_create(name =&gt; 'The Band');
</pre> <h3>Update</h3>
<p>All the properties of an object are also mutators. To change the object's property, just call the method for that property with the new value.</p>

<pre>  $cd-&gt;year(1990);
</pre>
<p>Remember that any changes made while the program runs are not saved in the database until you commit the changes with &quot;UR::Context-&gt;commit&quot;.</p> <h3>Delete</h3>
<p>The delete() method does just what it says.</p>

<pre>  @all_tracks = Music::Track-&gt;get();
  foreach my $track ( @all_tracks ) {
     $track-&gt;delete();
  }
</pre>
<p>Again, the corresponding database rows will not be removed until you commit.</p> <h2>Relationships</h2>
<p>After running ur update classes, it will automatically create indirect properties for all the foreign keys defined in the schema, but not for the reverse relationships. You can add other relationships in yourself and they will persist even after you run ur update classes again. For example, there is a foreign key that forces a track to be related to one CD. If you edit the file Cd.pm, you can define a relationship so that CDs can have many tracks:</p>

<pre>  class Music::Cd {
     table_name =&gt; 'CD',
     id_by =&gt; [
         cd_id =&gt; { is =&gt; 'INTEGER' },
     ],
     has =&gt; [
         artist   =&gt; { is =&gt; 'Music::Artist', id_by =&gt; 'artist_id', constraint_name =&gt; 'CD_ARTIST_FK' },
         artist_id =&gt; { is =&gt; 'INTEGER' },
         title    =&gt; { is =&gt; 'TEXT' },
         year     =&gt; { is =&gt; 'INTEGER' },
         tracks   =&gt; { is =&gt; 'Music::Track', reverse_as =&gt; 'cd', is_many =&gt; 1 },  # This is the new line
     ],
     schema_name =&gt; 'Example',
     data_source =&gt; 'Music::DataSource::Example',
  };
</pre>
<p>This tells the system that there is a new property called 'tracks' which returns items of the class Music::Track. It links them to the acting CD object through the Track's cd property.</p>
<p>After that is in place, you can ask for a list of all the tracks belonging to a CD with the line</p>

<pre>  @tracks = $cd-&gt;tracks()
</pre>
<p>You can also define indirect relationships through other indirect relationships. For example, if you edit Artist.pm to add a couple of lines:</p>

<pre>  class Music::Artist {
      table_name =&gt; 'ARTIST',
      id_by =&gt; [
          artist_id =&gt; { is =&gt; 'INTEGER' },
      ],
      has =&gt; [
          name     =&gt; { is =&gt; 'TEXT' },
          cds      =&gt; { is =&gt; 'Music::Cd', reverse_as =&gt; 'artist', is_many =&gt; 1 },
          tracks   =&gt; { is =&gt; 'Music::Track', via =&gt; 'cds', to =&gt; 'tracks', is_many =&gt; 1},
      ],
      schema_name =&gt; 'Example',
      data_source =&gt; 'Music::DataSource::Example',
  };
</pre>
<p>This defines a relationship 'cds' to return all the CDs from the acting artist. It also defines a relationship called 'tracks' that will, behind the scenes, first look up all the CDs from the acting artist, and then find and return all the tracks from those CDs.</p>
<p>Additional arguments can be passed to these indirect accessors to get a subset of the data</p>

<pre>  @cds_in_1990s = $artist-&gt;cds(year =&gt; { operator =&gt; 'between',
                                         value =&gt; [1990,1999] } );
</pre>
<p>would get all the CDs from that artist where the year is between 1990 and 1999, inclusive.</p>
<p>Note that is_many relationships should always be named with plural words. The system will auto-create other accessors based on the singular name for adding and removing items in the relationship. For example:</p>

<pre>  $artist-&gt;add_cd(year =&gt; 1998, title =&gt; 'Cool Jams' );
</pre>
<p>would create a new Music::Cd object with the given year and title. The cd_id will be autogenerated by the system, and the artist_id will be automatically set to the artist_id of $artist.</p> <h2>Custom SQL</h2>
<p>It's possible to use <b>get()</b> with custom SQL to retrieve objects, as long as the select clause includes all the ID properties of the class. To find Artist objects that have no CDs, you might do this:</p>

<pre>  my @artists_with_no_cds =
         Music::Artist-&gt;get(sql =&gt; 'select artist.artist_id,
                                               count(cd.artist_id)
                                        from artist
                                        left join cd on cd.artist_id = artist.artist_id
                                        group by artist.artist_id
                                        having count(cd.artist_id) = 0'
                                );
</pre>
