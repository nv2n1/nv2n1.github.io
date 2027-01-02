---
title: "Geo::Postcode::Location(3)"
name: "geo-postcode-location"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-postcode-location/"
description: "Geo::Postcode::Location – helper class for Geo::Postcode that handles grid reference lookups"
---

<p>Geo::Postcode::Location – helper class for Geo::Postcode that handles grid reference lookups</p> <h2>SYNOPSIS</h2>
<pre><code>  $Geo::Postcode::Location::datafile = '/usr/local/lib/postcodes.db';
  my ($x, $y) = Geo::Postcode-&gt;coordinates('EC1R 8BB');</code></pre><h2>DESCRIPTION</h2>
<p>Geo::Postcode::Location holds the gridref-lookup functions of Geo::Postcode. It is separated here to minimise the footprint of the main module and to facilitate subclassing.</p>
<p>It doesn't really have a useful direct interface, since it requires an object of Geo::Postcode (or a subclass) and is most easily reached through that object, but it does have a couple of configuration variables and there is method documentation here for anyone interested in subclassing it or changing the data source.</p> <h2>GRIDREF DATA</h2>
<p>There are at least three ways to supply your own gridref data.</p>
<ul> <li>replace the data file <p>If you can get your data into a SQLite file, all you have to do is set the either &quot;Geo::Postcode::Location::datafile&quot; or $ENV{POSTCODE_DATA} to the full path to your data file:</p>  <pre>  $Geo::Postcode::Location::datafile = '/home/site/data/postcodes.db';
  # or
  PerlSetEnv POSTCODE_DATA /home/site/data/postcodes.db
    </pre> <p>I've included (in ./useful) an idiot script that I use to turn .csv data into a SQLite file suitable for use with this module.</p> </li> <li>replace the database handle <p>The query that we use to retrieve location information is very simple, and should work with any DBI database handle. If your application already makes available a suitable database handle, or you would like to create one externally and make sure it is reused, it should just work:</p>  <pre>  $Geo::Postcode::Location::dbh = $my_dbh;
  $Geo::Postcode::Location::tablename = 'postcodedata';
  my ($x, $y) = Geo::Postcode-&gt;coordinates('EC1Y 8PQ');
    </pre> <p>If running under mod_perl, you probably don't want to share the handle like that. You can achieve the same thing with instance methods and avoid side-effects, but you have to make the calls at the right time:</p>  <pre>  my $postcode = Geo::Postcode-&gt;new('EC1Y 8PQ');
  $postcode-&gt;location-&gt;dbh( $my_dbh );
  $postcode-&gt;location-&gt;tablename( 'postcodedata' );
  my ($x, $y) = $postcode-&gt;coordinates;
    </pre> </li> <li>override the lookup mechanism in subclass <p>The data-retrieval process is divided up to make this as simple as possible: see the method descriptions below for details. You should be able to replace the data source by overriding &quot;dbh&quot; or redo the whole lookup by replacing &quot;retrieve&quot;.</p>  <pre>  $Geo::Postcode-&gt;location_class('My::Location');
  package My::Location;
  use base qw(Geo::Postcode::Location);
  sub dbh { ... }
    </pre> </li>
</ul> <h2>METHODS</h2> <h3>new ()</h3>
<p>Constructs and returns a location object. Must be supplied with a postcode object of the class dictated by &quot;postcode_class&quot;.</p> <h3>postcode_class ()</h3>
<p>Returns the full name of the postcode class we should be expecting.</p> <h3>postcode ()</h3>
<p>Returns the postcode object used to construct this object.</p> <h3>retrieve ()</h3>
<p>Retrieves location information for this postcode. This method is called during construction, retrieves all the necessary information in one go, so all the rest have to do is look up internal values.</p> <h3>disconnect_after_use ()</h3>
<p>If this returns a true value, then dbh-&gt;disconnect will be called after location information is retrieved.</p> <h3>dbh ()</h3>
<p>Accepts, returns - and creates, if necessary - the DBI handle that will be used to retrieve location information.</p>
<p>This is only separate to make it easy to override.</p> <h3>datafile ( path_to_file )</h3>
<p>Accepts and returns the location of the SQLite file we expect to provide location data.</p>
<p>If no file path is supplied, or found by checking $Geo::Postcode::Location::datafile and $ENV{POSTCODE_DATA}, then we will scan the path to locate the default data file that is installed with this module.</p> <h3>tablename ()</h3>
<p>Sets and gets the name of the database table that should be expected to hold postcode data.</p> <h3>cols ()</h3>
<p>Returns a list of the columns we should pull from the database row into the location object's internal hash (and also provide as instance methods). This isn't used in the SQL query (which just SELECTs *), so we don't mind if columns are missing.</p> <h3>AUTOLOAD ()</h3>
<p>Turns the columns defined by &quot;cols&quot; into lookup methods. You can't set values this way: the whole module is strictly read-only.</p> <h3>gridref ()</h3>
<p>Returns a proper concatenated grid reference for this postcode, in classic Ordnance Survey AA123456 form rather than the all-digits version we use internally.</p>
<p>See http://www.ordnancesurvey.co.uk/oswebsite/freefun/nationalgrid/nghelp2.html or the more sober http://vancouver-webpages.com/peter/osgbfaq.txt</p>
<p>for more about grid references.</p>
<p>Unlike other grid methods here, this one will also strip redundant trailing zeros from the eastings and northings for the sake of readability.</p> <h3>distance_from ()</h3>
<p>We prefer to use grid references to calculate distances, since they're laid out nicely on a flat plane and don't require us to remember our A-levels. This method just returns a single distance value.</p>
<p>You can specify the units of distance by setting $Geo::Postcode::Location::units or passing in a second parameter. Either way it must be one of 'miles', 'km' or 'm'. The default is 'km'.</p> <h3>bearing_to ()</h3>
<p>Returns the angle from grid north, in degrees clockwise, of the line from this postcode to the postcode object supplied.</p> <h3>friendly_bearing_to ()</h3>
<p>Returns a readable approximation of the bearing from here to there, in a form like 'NW' or 'SSE'.</p> <h2>AUTHOR</h2>
<p>William Ross, wross@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004 William Ross, spanner ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
