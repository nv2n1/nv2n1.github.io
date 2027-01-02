---
title: "UR(3)"
name: "ur"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur/"
description: "UR – rich declarative transactional objects"
---

<p>UR – rich declarative transactional objects</p> <h2>VERSION</h2>
<p>This document describes UR version 0.47</p> <h2>SYNOPSIS</h2>
<pre><code>    use UR;
    ## no database
    class Foo { is =&gt; 'Bar', has =&gt; [qw/prop1 prop2 prop3/] };
    $o1 = Foo-&gt;create(prop1 =&gt; 111, prop2 =&gt; 222, prop3 =&gt; 333);
    @o = Foo-&gt;get(prop2 =&gt; 222, prop1 =&gt; [101,111,121], 'prop3 between' =&gt; [200, 400]);
    # returns one object
    $o1-&gt;delete;
    @o = Foo-&gt;get(prop2 =&gt; 222, prop1 =&gt; [101,111,121], 'prop3 between' =&gt; [200, 400]);
    # returns zero objects
    @o = Foo-&gt;get(prop2 =&gt; 222, prop1 =&gt; [101,111,121], 'prop3 between' =&gt; [200, 400]);
    # returns one object again
    ## database
    class Animal {
        has =&gt; [
            favorite_food =&gt; { is =&gt; 'Text', doc =&gt; "what's yummy?" },
        ],
        data_source =&gt; 'MyDB1',
        table_name =&gt; 'Animal'
    };
    class Cat {
        is =&gt; 'Animal',
        has =&gt; [
            feet    =&gt; { is =&gt; 'Number', default_value =&gt; 4 },
            fur     =&gt; { is =&gt; 'Text', valid_values =&gt; [qw/fluffy scruffy/] },
        ],
        data_source =&gt; 'MyDB1',
        table_name =&gt; 'Cat'
    };
    Cat-&gt;create(feet =&gt; 4, fur =&gt; 'fluffy', favorite_food =&gt; 'taters');
    @cats = Cat-&gt;get(favorite_food =&gt; ['taters','sea bass']);
    $c = $cats[0];
    print $c-&gt;feet,"\n";
    $c-&gt;fur('scruffy');
    UR::Context-&gt;commit();</code></pre><h2>DESCRIPTION</h2>
<p>UR is a class framework and object/relational mapper for Perl. It starts with the familiar Perl meme of the blessed hash reference as the basis for object instances, and extends its capabilities with ORM (object-relational mapping) capabilities, object cache, in-memory transactions, more formal class definitions, metadata, documentation system, iterators, command line tools, etc.</p>
<p>UR can handle multiple column primary and foreign keys, SQL joins involving class inheritance and relationships, and does its best to avoid querying the database unless the requested data has not been loaded before. It has support for SQLite, Oracle, Mysql and Postgres databases, and the ability to use a text file as a table.</p>
<p>UR uses the same syntax to define non-persistent objects, and supports in-memory transactions for both.</p> <h2>DOCUMENTATION</h2> <h3>Manuals</h3>
<p>ur - command line interface</p>
<p>UR::Manual::Overview - UR from Ten Thousand Feet</p>
<p>UR::Manual::Tutorial - Getting started with UR</p>
<p>UR::Manual::Presentation - Slides for a presentation on UR</p>
<p>UR::Manual::Cookbook - Recepies for getting stuff working</p>
<p>UR::Manual::Metadata - UR's metadata system</p>
<p>UR::Object::Type::Initializer - Defining classes</p> <h3>Basic Entities</h3>
<p>UR::Object - Pretty much everything is-a UR::Object</p>
<p>UR::Object::Type - Metadata class for Classes</p>
<p>UR::Object::Property - Metadata class for Properties</p>
<p>UR::Namespace - Manage packages and classes</p>
<p>UR::Context - Software transactions and More!</p>
<p>UR::DataSource - How and where to get data</p> <h2>QUICK TUTORIAL</h2>
<p>First create a Namespace class for your application, Music.pm:</p>

<pre>    package Music;
    use UR;
    class Music {
        is =&gt; 'UR::Namespace'
    };
    1;
</pre>
<p>Next, define a data source representing your database, Music/DataSource/DB1.pm</p>

<pre>    package Music::DataSource::DB1;
    use Music;
    class Music::DataSource::DB1 {
        is =&gt; ['UR::DataSource::MySQL', 'UR::Singleton'],
        has_constant =&gt; [
            server  =&gt; { value =&gt; 'database=music' },
            owner   =&gt; { value =&gt; 'music' },
            login   =&gt; { value =&gt; 'mysqluser' },
            auth    =&gt; { value =&gt; 'mysqlpasswd' },
        ]
    };
    or to get something going quickly, SQLite has smart defaults...
    class Music::DataSource::DB1 {
        is =&gt; ['UR::DataSource::SQLite', 'UR::Singleton'],
    };
</pre>
<p>Create a class to represent artists, who have many CDs, in Music/Artist.pm</p>

<pre>    package Music::Artist;
    use Music;
    class Music::Artist {
        id_by =&gt; 'artist_id',
        has =&gt; [
            name =&gt; { is =&gt; 'Text' },
            cds  =&gt; { is =&gt; 'Music::Cd', is_many =&gt; 1, reverse_as =&gt; 'artist' }
        ],
        data_source =&gt; 'Music::DataSource::DB1',
        table_name =&gt; 'ARTIST',
    };
</pre>
<p>Create a class to represent CDs, in Music/Cd.pm</p>

<pre>    package Music::Cd;
    use Music;
    class Music::Cd {
        id_by =&gt; 'cd_id',
        has =&gt; [
            artist =&gt; { is =&gt; 'Music::Artist', id_by =&gt; 'artist_id' },
            title  =&gt; { is =&gt; 'Text' },
            year   =&gt; { is =&gt; 'Integer' },
            artist_name =&gt; { via =&gt; 'artist', to =&gt; 'name' },
        ],
        data_source =&gt; 'Music::DataSource::DB1',
        table_name =&gt; 'CD',
    };
</pre>
<p>If the database does not exist, you can run this to generate the tables and columns from the classes you've written (very experimental):</p>

<pre>  $ cd Music
  $ ur update schema
</pre>
<p>If the database existed already, you could have done this to get it to write the last 2 classes for you:</p>

<pre>  $ cd Music;
  $ ur update classes
</pre>
<p>Regardless, if the classes and database tables are present, you can then use these classes in your application code:</p>

<pre>    # Using the namespace enables auto-loading of modules upon first attempt to call a method
    use Music;
    # This would get back all Artist objects:
    my @all_artists = Music::Artist-&gt;get();
    # After the above, further requests would be cached
    # if that set were large though, you might want to iterate gradually:
    my $artist_iter = Music::Artist-&gt;create_iterator();
    # Get the first object off of the iterator
    my $first_artist = $artist_iter-&gt;next();
    # Get all the CDs published in 2007 for the first artist
    my @cds_2007 = Music::Cd-&gt;get(year =&gt; 2007, artist =&gt; $first_artist);
    # Use non-equality operators:
    my @some_cds = Music::Cd-&gt;get(
        'year between' =&gt; ['2004','2009']
    );
    # This will use a JOIN with the ARTISTS table internally to filter
    # the data in the database.  @some_cds will contain Music::Cd objects.
    # As a side effect, related Artist objects will be loaded into the cache
    @some_cds = Music::Cd-&gt;get(
        year =&gt; '2007',
        'artist_name like' =&gt; 'Bob%'
    );
    # These values would be cached...
    my @artists_for_some_cds = map { $_-&gt;artist } @some_cds;
    # This will use a join to prefetch Artist objects related to the
    # objects that match the filter
    my @other_cds = Music::Cd-&gt;get(
        'title like' =&gt; '%White%',
        -hints =&gt; ['artist']
    );
    my $other_artist_0 = $other_cds[0]-&gt;artist;  # already loaded so no query
    # create() instantiates a new object in the current &quot;context&quot;, but does not save
    # it in the database.  It will autogenerate its own cd_id:
    my $new_cd = Music::Cd-&gt;create(
        title =&gt; 'Cool Album',
        year  =&gt; 2009
    );
    # Assign it to an artist; fills in the artist_id field of $new_cd
    $first_artist-&gt;add_cd($new_cd);
    # Save all changes in the current transaction back to the database(s)
    # which are behind the changed objects.
    UR::Context-&gt;current-&gt;commit;
</pre> <h2>Environment Variables</h2>
<p>UR uses several environment variables to do things like run with database commits disabled, watching SQL queries run, examine query plans, and control cache size, etc.</p>
<p>These make development and debugging fast and easy.</p>
<p>See UR::Env for details.</p> <h2>DEPENDENCIES</h2>
<p>Class::Autouse Cwd Data::Dumper Date::Format DBI File::Basename FindBin FreezeThaw Path::Class Scalar::Util Sub::Installer Sub::Name Sys::Hostname Text::Diff Time::HiRes XML::Simple</p> <h2>AUTHORS</h2>
<p>UR was built by the software development team at the McDonnell Genome Institute at the Washington University School of Medicine (Richard K. Wilson, PI).</p>
<p>Incarnations of it run laboratory automation and analysis systems for high-throughput genomics.</p>

<pre> Anthony Brummett   brummett@cpan.org
 Nathan Nutter
 Josh McMichael
 Eric Clark
 Ben Oberkfell
 Eddie Belter
 Feiyu Du
 Adam Dukes
 Brian Derickson
 Craig Pohl
 Gabe Sanderson
 Todd Hepler
 Jason Walker
 James Weible
 Indraniel Das
 Shin Leong
 Ken Swanson
 Scott Abbott
 Alice Diec
 William Schroeder
 Shawn Leonard
 Lynn Carmichael
 Amy Hawkins
 Michael Kiwala
 Kevin Crouse
 Mark Johnson
 Kyung Kim
 Jon Schindler
 Justin Lolofie
 Jerome Peirick
 Ryan Richt
 John Osborne
 Chris Harris
 Philip Kimmey
 Robert Long
 Travis Abbott
 Matthew Callaway
 James Eldred
 Scott Smith        sakoht@cpan.org
 David Dooling
</pre> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (C) 2002-2016 Washington University in St. Louis, MO.</p>
<p>This software is licensed under the same terms as Perl itself. See the LICENSE file in this distribution.</p>
