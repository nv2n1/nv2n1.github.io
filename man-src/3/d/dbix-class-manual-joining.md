---
title: "DBIx::Class::Manual::Joining(3)"
name: "dbix-class-manual-joining"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-manual-joining/"
description: "DBIx::Class::Manual::Joining – Manual on joining tables with DBIx::Class"
---

<p>DBIx::Class::Manual::Joining – Manual on joining tables with DBIx::Class</p> <h2>DESCRIPTION</h2>
<p>This document should help you to use DBIx::Class if you are trying to convert your normal SQL queries into DBIx::Class based queries, if you use joins extensively (and also probably if you don't).</p> <h2>WHAT ARE JOINS</h2>
<p>If you ended up here and you don't actually know what joins are yet, then you should likely try the DBIx::Class::Manual::Intro instead. Skip this part if you know what joins are..</p>
<p>But I'll explain anyway. Assuming you have created your database in a more or less sensible way, you will end up with several tables that contain &quot;related&quot; information. For example, you may have a table containing information about &quot;CD&quot;s, containing the CD title and its year of publication, and another table containing all the &quot;Track&quot;s for the CDs, one track per row.</p>
<p>When you wish to extract information about a particular CD and all its tracks, You can either fetch the CD row, then make another query to fetch the tracks, or you can use a join. Compare:</p>

<pre>  SELECT ID, Title, Year FROM CD WHERE Title = 'Funky CD';
  # .. Extract the ID, which is 10
  SELECT Name, Artist FROM Tracks WHERE CDID = 10;
  SELECT cd.ID, cd.Title, cd.Year, tracks.Name, tracks.Artist FROM CD JOIN Tracks ON CD.ID = tracks.CDID WHERE cd.Title = 'Funky CD';
</pre>
<p>So, joins are a way of extending simple select statements to include fields from other, related, tables. There are various types of joins, depending on which combination of the data you wish to retrieve, see MySQL's doc on JOINs: &lt;http://dev.mysql.com/doc/refman/5.0/en/join.html&gt;.</p> <h2>DEFINING JOINS AND RELATIONSHIPS</h2>
<p>In DBIx::Class each relationship between two tables needs to first be defined in the ResultSource for the table. If the relationship needs to be accessed in both directions (i.e. Fetch all tracks of a CD, and fetch the CD data for a Track), then it needs to be defined for both tables.</p>
<p>For the CDs/Tracks example, that means writing, in &quot;MySchema::CD&quot;:</p>

<pre>  MySchema::CD-&gt;has_many('tracks', 'MySchema::Tracks');
</pre>
<p>And in &quot;MySchema::Tracks&quot;:</p>

<pre>  MySchema::Tracks-&gt;belongs_to('cd', 'MySchema::CD', 'CDID');
</pre>
<p>There are several other types of relationships, they are more comprehensively described in DBIx::Class::Relationship.</p> <h2>USING JOINS</h2>
<p>Once you have defined all your relationships, using them in actual joins is fairly simple. The type of relationship that you chose e.g. &quot;has_many&quot;, already indicates what sort of join will be performed. &quot;has_many&quot; produces a &quot;LEFT JOIN&quot; for example, which will fetch all the rows on the left side, whether there are matching rows on the right (table being joined to), or not. You can force other types of joins in your relationship, see the DBIx::Class::Relationship docs.</p>
<p>When performing either a search or a find operation, you can specify which &quot;relations&quot; to also refine your results based on, using the join attribute, like this:</p>

<pre>  $schema-&gt;resultset('CD')-&gt;search(
    { 'Title' =&gt; 'Funky CD',
      'tracks.Name' =&gt; { like =&gt; 'T%' }
    },
    { join      =&gt; 'tracks',
      order_by  =&gt; ['tracks.id'],
    }
  );
</pre>
<p>If you don't recognise most of this syntax, you should probably go read &quot;search&quot; in DBIx::Class::ResultSet and &quot;ATTRIBUTES&quot; in DBIx::Class::ResultSet, but here's a quick break down:</p>
<p>The first argument to search is a hashref of the WHERE attributes, in this case a restriction on the Title column in the CD table, and a restriction on the name of the track in the Tracks table, but ONLY for tracks actually related to the chosen CD(s). The second argument is a hashref of attributes to the search, the results will be returned sorted by the &quot;id&quot; of the related tracks.</p>
<p>The special 'join' attribute specifies which &quot;relationships&quot; to include in the query. The distinction between &quot;relationships&quot; and &quot;tables&quot; is important here, only the &quot;relationship&quot; names are valid.</p>
<p>This slightly nonsense example will produce SQL similar to:</p>

<pre>  SELECT cd.ID, cd.Title, cd.Year FROM CD cd JOIN Tracks tracks ON cd.ID = tracks.CDID WHERE cd.Title = 'Funky CD' AND tracks.Name LIKE 'T%' ORDER BY 'tracks.id';
</pre> <h2>FETCHING RELATED DATA</h2>
<p>Another common use for joining to related tables, is to fetch the data from both tables in one query, preventing extra round-trips to the database. See the example above in &quot;WHAT ARE JOINS&quot;.</p>
<p>Three techniques are described here. Of the three, only the &quot;prefetch&quot; technique will deal sanely with fetching related objects over a &quot;has_many&quot; relation. The others work fine for 1 to 1 type relationships.</p> <h3>Whole related objects</h3>
<p>To fetch entire related objects, e.g. CDs and all Track data, use the 'prefetch' attribute:</p>

<pre>  $schema-&gt;resultset('CD')-&gt;search(
    { 'Title' =&gt; 'Funky CD',
    },
    { prefetch      =&gt; 'tracks',
      order_by  =&gt; ['tracks.id'],
    }
  );
</pre>
<p>This will produce SQL similar to the following:</p>

<pre>  SELECT cd.ID, cd.Title, cd.Year, tracks.id, tracks.Name, tracks.Artist FROM CD JOIN Tracks ON CD.ID = tracks.CDID WHERE cd.Title = 'Funky CD' ORDER BY 'tracks.id';
</pre>
<p>The syntax of 'prefetch' is the same as 'join' and implies the joining, so there is no need to use both together.</p> <h3>Subset of related fields</h3>
<p>To fetch a subset or the related fields, the '+select' and '+as' attributes can be used. For example, if the CD data is required and just the track name from the Tracks table:</p>

<pre>  $schema-&gt;resultset('CD')-&gt;search(
    { 'Title' =&gt; 'Funky CD',
    },
    { join      =&gt; 'tracks',
      '+select' =&gt; ['tracks.Name'],
      '+as'     =&gt; ['track_name'],
      order_by  =&gt; ['tracks.id'],
    }
  );
</pre>
<p>Which will produce the query:</p>

<pre>  SELECT cd.ID, cd.Title, cd.Year, tracks.Name FROM CD JOIN Tracks ON CD.ID = tracks.CDID WHERE cd.Title = 'Funky CD' ORDER BY 'tracks.id';
</pre>
<p>Note that the '+as' does not produce an SQL 'AS' keyword in the output, see the DBIx::Class::Manual::FAQ for an explanation.</p>
<p>This type of column restriction has a downside, the returned $result object will have no 'track_name' accessor:</p>

<pre>  while(my $result = $search_rs-&gt;next) {
     print $result-&gt;track_name; ## ERROR
  }
</pre>
<p>Instead &quot;get_column&quot; must be used:</p>

<pre>  while(my $result = $search_rs-&gt;next) {
     print $result-&gt;get_column('track_name'); ## WORKS
  }
</pre> <h3>Incomplete related objects</h3>
<p>In rare circumstances, you may also wish to fetch related data as incomplete objects. The usual reason to do is when the related table has a very large field you don't need for the current data output. This is better solved by storing that field in a separate table which you only join to when needed.</p>
<p>To fetch an incomplete related object, supply the dotted notation to the '+as' attribute:</p>

<pre>  $schema-&gt;resultset('CD')-&gt;search(
    { 'Title' =&gt; 'Funky CD',
    },
    { join      =&gt; 'tracks',
      '+select' =&gt; ['tracks.Name'],
      '+as'     =&gt; ['tracks.Name'],
      order_by  =&gt; ['tracks.id'],
    }
  );
</pre>
<p>Which will produce same query as above;</p>

<pre>  SELECT cd.ID, cd.Title, cd.Year, tracks.Name FROM CD JOIN Tracks ON CD.ID = tracks.CDID WHERE cd.Title = 'Funky CD' ORDER BY 'tracks.id';
</pre>
<p>Now you can access the result using the relationship accessor:</p>

<pre>  while(my $result = $search_rs-&gt;next) {
     print $result-&gt;tracks-&gt;name; ## WORKS
  }
</pre>
<p>However, this will produce broken objects. If the tracks id column is not fetched, the object will not be usable for any operation other than reading its data. Use the &quot;Whole related objects&quot; method as much as possible to avoid confusion in your code later.</p>
<p>Broken means: Update will not work. Fetching other related objects will not work. Deleting the object will not work.</p> <h2>COMPLEX JOINS AND STUFF</h2> <h3>Across multiple relations</h3>
<p>For simplicity in the example above, the &quot;Artist&quot; was shown as a simple text field in the &quot;Tracks&quot; table, in reality, you'll want to have the artists in their own table as well, thus to fetch the complete set of data we'll need to join to the Artist table too.</p>
<p>In &quot;MySchema::Tracks&quot;:</p>

<pre>  MySchema::Tracks-&gt;belongs_to('artist', 'MySchema::Artist', 'ArtistID');
</pre>
<p>The search:</p>

<pre>  $schema-&gt;resultset('CD')-&gt;search(
    { 'Title' =&gt; 'Funky CD' },
    { join      =&gt; { 'tracks' =&gt; 'artist' },
    }
  );
</pre>
<p>Which is:</p>

<pre>  SELECT me.ID, me.Title, me.Year FROM CD me JOIN Tracks tracks ON CD.ID = tracks.CDID JOIN Artists artist ON tracks.ArtistID = artist.ID WHERE me.Title = 'Funky CD';
</pre>
<p>To perform joins using relations of the tables you are joining to, use a hashref to indicate the join depth. This can theoretically go as deep as you like (warning: contrived examples!):</p>

<pre>  join =&gt; { room =&gt; { table =&gt; 'leg' } }
</pre>
<p>To join two relations at the same level, use an arrayref instead:</p>

<pre>  join =&gt; { room =&gt; [ 'chair', 'table' ] }
</pre>
<p>Or combine the two:</p>

<pre>  join =&gt; { room =&gt; [ 'chair', { table =&gt; 'leg' } ] }
</pre> <h3>Table aliases</h3>
<p>As an aside to all the discussion on joins, note that DBIx::Class uses the &quot;relation names&quot; as table aliases. This is important when you need to add grouping or ordering to your queries:</p>

<pre>  $schema-&gt;resultset('CD')-&gt;search(
    { 'Title' =&gt; 'Funky CD' },
    { join      =&gt; { 'tracks' =&gt; 'artist' },
      order_by  =&gt; [ 'tracks.Name', 'artist.Artist' ],
    }
  );
  SELECT me.ID, me.Title, me.Year FROM CD me JOIN Tracks tracks ON CD.ID = tracks.CDID JOIN Artists artist ON tracks.ArtistID = artist.ID WHERE me.Title = 'Funky CD' ORDER BY tracks.Name, artist.Artist;
</pre>
<p>This is essential if any of your tables have columns with the same names.</p>
<p>Note that the table of the resultsource the search was performed on, is always aliased to &quot;me&quot;.</p> <h3>Joining to the same table twice</h3>
<p>There is no magic to this, just do it. The table aliases will automatically be numbered:</p>

<pre>  join =&gt; [ 'room', 'room' ]
</pre>
<p>The aliases are: &quot;room&quot; and &quot;room_2&quot;.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
