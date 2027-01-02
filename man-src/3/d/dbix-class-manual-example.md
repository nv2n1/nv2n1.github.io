---
title: "DBIx::Class::Manual::Example(3)"
name: "dbix-class-manual-example"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-manual-example/"
description: "DBIx::Class::Manual::Example – Simple CD database example"
---

<p>DBIx::Class::Manual::Example – Simple CD database example</p> <h2>DESCRIPTION</h2>
<p>This tutorial will guide you through the process of setting up and testing a very basic CD database using SQLite, with DBIx::Class::Schema as the database frontend.</p>
<p>The database structure is based on the following rules:</p>

<pre>  An artist can have many cds, and each cd belongs to just one artist.
  A cd can have many tracks, and each track belongs to just one cd.
</pre>
<p>The database is implemented with the following:</p>

<pre>  table 'artist' with columns:  artistid, name
  table 'cd'     with columns:  cdid, artistid, title, year
  table 'track'  with columns:  trackid, cdid, title
</pre>
<p>Each of the table's first columns is the primary key; any subsequent keys are foreign keys.</p> <h3>Installation</h3>
<p>You'll need to install DBIx::Class via CPAN, and you'll also need to install sqlite3 (not sqlite) if it's not already intalled.</p>
<p><i>The database/tables/data</i></p>
<p>Your distribution already comes with a pre-filled SQLite database <i>examples/Schema/db/example.db</i>. You can see it by e.g.</p>

<pre>  cpanm --look DBIx::Class
</pre>
<p>If for some reason the file is unreadable on your system, you can recreate it as follows:</p>

<pre>  cp -a &lt;unpacked-DBIC-tarball&gt;/examples/Schema dbicapp
  cd dbicapp
  rm db/example.db
  sqlite3 db/example.db &lt; db/example.sql
  perl insertdb.pl
</pre>
<p><i>Testing the database</i></p>
<p>Enter the example Schema directory</p>

<pre>  cd &lt;unpacked-DBIC-tarball&gt;/examples/Schema
</pre>
<p>Run the script testdb.pl, which will test that the database has successfully been filled.</p>
<p>When this script is run, it should output the following:</p>

<pre> get_tracks_by_cd(Bad):
 Leave Me Alone
 Smooth Criminal
 Dirty Diana
 get_tracks_by_artist(Michael Jackson):
 Billie Jean (from the CD 'Thriller')
 Beat It (from the CD 'Thriller')
 Leave Me Alone (from the CD 'Bad')
 Smooth Criminal (from the CD 'Bad')
 Dirty Diana (from the CD 'Bad')
 get_cd_by_track(Stan):
 The Marshall Mathers LP has the track 'Stan'.
 get_cds_by_artist(Michael Jackson):
 Thriller
 Bad
 get_artist_by_track(Dirty Diana):
 Michael Jackson recorded the track 'Dirty Diana'.
 get_artist_by_cd(The Marshall Mathers LP):
 Eminem recorded the CD 'The Marshall Mathers LP'.
</pre>
<p><i>Discussion about the results</i></p>
<p>The data model defined in this example has an artist with multiple CDs, and a CD with multiple tracks; thus, it's simple to traverse from a track back to a CD, and from there back to an artist. This is demonstrated in the get_tracks_by_artist routine, where we easily walk from the individual track back to the title of the CD that the track came from ($track-&gt;cd-&gt;title).</p>
<p>Note also that in the get_tracks_by_cd and get_tracks_by_artist routines, the result set is called multiple times with the 'next' iterator. In contrast, get_cd_by_track uses the 'first' result set method, since only one CD is expected to have a specific track.</p>
<p>This example uses &quot;load_namespaces&quot; in DBIx::Class::Schema to load in the appropriate Result classes from the &quot;MyApp::Schema::Result&quot; namespace, and any required ResultSet classes from the &quot;MyApp::Schema::ResultSet&quot; namespace (although we did not add, nor needed any such classes in this example).</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
