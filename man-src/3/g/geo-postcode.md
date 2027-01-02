---
title: "Geo::Postcode(3)"
name: "geo-postcode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geo-postcode/"
description: "Geo::Postcode – UK Postcode validation and location"
---

<p>Geo::Postcode – UK Postcode validation and location</p> <h2>SYNOPSIS</h2>
<pre><code>  use Geo::Postcode;
  my $postcode = Geo::Postcode-&gt;new('SW1 1AA');
  return unless $postcode-&gt;valid;
  my ($n, $e) = ($postcode-&gt;gridn, $postcode-&gt;gride);
  # is the same as
  my ($n, $e) = $postcode-&gt;coordinates;
  # and alternative to
    
  my @location = ($postcode-&gt;lat, $postcode-&gt;long);
  
  # or the impatient can skip the construction step:
    
  my ($n, $e) = Geo::Postcode-&gt;coordinates('SW1 1AA');
   
  my $clean_postcode = Geo::Postcode-&gt;valid( $postcode );
  my ($unit, $sector, $district, $area) = Geo::Postcode-&gt;analyse('SW1 1AA');</code></pre><h2>DESCRIPTION</h2>
<p>Geo::Postcode will accept full or partial UK postcodes, validate them against the official spec, separate them into their significant parts, translate them into map references or co-ordinates and calculate distances between them.</p>
<p>It does not check whether the supplied postcode exists: only whether it is well-formed according to British Standard 7666, which you can find here:</p>

<pre>  http://www.govtalk.gov.uk/gdsc/html/frames/PostCode.htm
</pre>
<p>Geo::Postcode will also work with partial codes, ie areas, districts and sectors. They won't validate, but you can test them for legitimacy with a call to &quot;valid_fragment&quot;, and you can still turn them into grid references.</p>
<p>To work with US zipcodes, you need Geo::Postalcode instead.</p> <h2>GRID REFERENCES AND DATA FILES</h2>
<p>Any postcode, whether fully or partly specified, can be turned into a grid reference. The Post Office calls it a centroid, and it marks the approximate centre of the area covered by the code.</p>
<p>Unfortunately, and inexplicably, this information is not public domain: unless you're prepared to work at a very crude level, you have to buy location data either from the Post Office or a data shop.</p>
<p>This module does not come with any postcode data of its own, therefore, and so the coordinate and distance calculation facilities are unavailable unless you plug in your own database.</p>
<p>See the POD for Geo::Delivery::Location for how to override the standard data set something more comprehensive.</p> <h2>INTERFACE</h2>
<p>This is a mostly vanilla OOP module, but for quick and dirty work you can skip the object construction step and call a method directly with a postcode string. It will build the necessary object behind the scenes and return the result of the operation.</p>

<pre>  my @coordinates = Geo::Postcode-&gt;coordinates('LA23 3PA');
  my $postcode = Geo::Postcode-&gt;valid($input-&gt;param('postcode'));
</pre>
<p>The object will not be available for any more requests, of course.</p> <h2>INTERNALS</h2>
<p>The main Geo::Postcode object is very simple blessed hashref. The postcode information is stored as a four-element listref in $self-&gt;{postcode}. Location information is retrieved by the separate Geo::Postcode::Location, which by default uses SQLite but can easily be overridden to use the database or other source of your choice. The location machinery is not loaded until it's needed, so you can validate and parse postcodes very cheaply.</p> <h2>CONSTRUCTION</h2> <h3>new ( postcode_string, location_class )</h3>
<p>Constructs and returns the very simple postcode object. All other processing and loading is deferred.</p>
<p>You can also pass in a couple of parameters up front, as a hashref after the postcode:</p>

<pre>  my $postcode = Geo::Postcode-&gt;new('SW1 1AA', {
    location_class =&gt; 'My::Location::Data::Class',
    distance_units =&gt; 'miles',
  })
</pre>
<p>This list will probably grow.</p> <h3>postcode_string ( )</h3>
<p>Always returns the (uppercased) postcode string with which the object was constructed. Cannot be set after construction.</p> <h3>fragments ( )</h3>
<p>Breaks the postcode into its significant parts, eg:</p>

<pre>  EC1R 8DH --&gt; | EC | 1R | 8 | DH |
</pre>
<p>then stores the parts for later reference and returns them as a listref. Most other methods in this class call fragments() first to get their raw material.</p> <h2>LOCATION</h2>
<p>The first call to a location-related method of Geo::Postcode will cause the location class - normally Geo::Postcode::Location - to be loaded along with its data file, and a location object to be associated with this postcode object. We then pass all location-related queries on to the location object.</p>
<p>The accuracy of the information returned by location methods depends on the resolution of the location data file: see the POD for Geo::Postcode::Location for how to supply your own dataset instead of using the crude set that comes with this module.</p> <h3>location ()</h3>
<p>Returns - and if necessary, creates - the location object associated with this postcode object. This operation is avoided until explicitly requested, so that simple postcode-validation can be as economical as possible. The location object does all the work of looking up map reference data, calculating distances and translating into other forms.</p> <h3>location_class ()</h3>
<p>Sets and/or returns the full name of the class that should be called to get a location object. Calling &quot;location_class&quot; after a location object has been constructed will cause that object to be destroyed, so that the next call to a location-dependent method constructs a new object of the newly-specified class.</p> <h3>default_location_class ()</h3>
<p>Returns the name of the location class we'll use if no other is specified. The default default is Geo::Postcode::Location, but if you're subclassing you will probably want to replace that with one of your own.</p> <h3>gridn () gride ()</h3>
<p>Return the OS grid reference coordinates of the centre of this postcode.</p> <h3>gridref ()</h3>
<p>Return the proper OS grid reference for this postcode, in classic AA123456 style.</p> <h3>lat () long ()</h3>
<p>Return the latitude and longitude of the centre of this postcode.</p> <h3>placename () ward () nhsarea ()</h3>
<p>These return information from other fields that may or may not be present in your dataset. The default set supplied with this module doesn't have these extra fields but a set derived from the PAF normally will.</p> <h3>coordinates ()</h3>
<p>Return the grid reference x, y coordinates of this postcode as two separate values. The grid reference we use here are completely numerical: the usual OS prefix is omitted and an absolute coordinate value returned unless you get a stringy version from gridref().</p> <h3>distance_from ( postcode object or string, unit )</h3>
<p>Accepts a postcode object or string, and returns the distance from here to there.</p>
<p>As usual, you can call this method directly (ie without first constructing an object), or with any combination of postcode strings and objects:</p>

<pre>  my $distance = Geo::Postcode-&gt;distance_from('LA23 3PA', 'EC1Y 8PQ');
  my $distance = Geo::Postcode-&gt;distance_from($postcode, 'EC1Y 8PQ');
  my $distance = Geo::Postcode-&gt;distance_from('EC1Y 8PQ', $postcode);
</pre>
<p>Will do what you would expect, and the last two should be exactly the same. &quot;distance_between&quot; is provided as a synonym of &quot;distance_from&quot; to make that read more sensibly:</p>

<pre>  my $distance = Geo::Postcode-&gt;distance_between('LA23 3PA', 'EC1Y 8PQ');
</pre>
<p>In any of these cases you can supply an additional parameter dictating the units of distance: the options are currently 'miles', 'm' or 'km' (the default).</p>

<pre>  my $distance = Geo::Postcode-&gt;distance_between('LA23 3PA', 'EC1Y 8PQ', 'miles');
</pre>
<p>The same thing can be accomplished by supplying a 'distance_units' parameter at construction time or, if you don't mind acting global, by setting $Geo::Postcode::Location::units.</p> <h3>bearing_to ( postcode objects or strings)</h3>
<p>Accepts a list of postcode objects and/or strings, and returns a corresponding list of the bearings from here to there, as degrees clockwise from grid North.</p> <h3>friendly_bearing_to ( postcode objects or strings)</h3>
<p>Accepts a list of postcode objects and/or strings, and returns a corresponding list of rough directions from here to there. 'NW', 'ESE', that sort of thing.</p>

<pre>  print &quot;That's &quot; . $postcode1-&gt;distance_to($postcode2) . &quot; km &quot; . 
    $postcode1-&gt;friendly_bearing_to($postcode2) . &quot; of here.&quot;;
</pre> <h2>VALIDATION</h2>
<p>Postcodes are checked against BS7666, which specifies the various kinds of sequences allowed and the characters which may appear in each position.</p> <h3>valid ()</h3>
<p>If the postcode is well-formed and complete, this method returns true (in the useful form of the postcode itself, properly formatted). Otherwise, returns false.</p> <h3>valid_fragment ()</h3>
<p>A looser check that doesn't mind incomplete postcodes. It will test that area, district or sector codes follow the rules for valid characters in that part of the postcode, and return true unless it finds anything that's not allowed.</p> <h2>SEGMENTATION</h2>
<p>These methods provide the various sector, area and district codes that can be derived from a full postcode, each of which identifies a larger area that encloses the postcode area.</p> <h2>analyse ()</h2>
<p>Returns a list of all the codes present in this postcode, in descending order of specificity. So:</p>

<pre>  Geo::Postcode-&gt;analyse('EC1Y8PQ');
</pre>
<p>will return:</p>

<pre>  ('EC1Y 8PQ', 'EC1Y 8', 'EC1Y', 'EC')
</pre>
<p>which is useful mostly for dealing with situations where you don't know what resolution will be available and need to try alternatives. We do this when location-finding, so as to be able to work with data of unpredictable or variable specificity (ie we are cheap and only buy very rough data sets, but people enter exact postcodes).</p> <h2>area ()</h2>
<p>Returns the area code part of this postcode. This is the broadest area of all and is identified by the first one or two letters of the code: 'E' or 'EC' or 'LA' or whatever.</p> <h2>district ()</h2>
<p>Returns the district code part of this postcode. This is also called the 'outward' part, by the post office: it consists of the first two or three characters and identifies the delivery office for this address. It will look like 'LA23' or 'EC1Y'.</p> <h2>sector ()</h2>
<p>Returns the sector code part of this postcode. This is getting more local: it includes the first part of the code and the first digit of the second part, and is apparent used by the delivery office to sort the package. It will look something like 'EC1Y 8' or 'E1 7', and note that the space *is* meaningful. 'E1 7' and 'E17' are not the same thing.</p> <h2>unit ()</h2>
<p>Returns the whole postcode, properly formatted (ie in caps and with a space in the right place, regardless of how it came in).</p>
<p>This is similar to what you get just by stringifying the postcode object, with the important difference that <b>unit()</b> will only work for a well-formed postcode:</p>

<pre>    print Geo::Postcode-&gt;unit('LA233PA');   # prints LA23 3PA
    print Geo::Postcode-&gt;new('LA233PA');   # prints LA23 3PA
    print Geo::Postcode-&gt;unit('LA23333');   # prints nothing
    print Geo::Postcode-&gt;new('LA23333');   # prints LA23
</pre>
<p>Whereas normal stringification - which calls &quot;_as_string&quot; will print all the valid parts of a postcode.</p> <h2>special_cases ()</h2>
<p>Returns a list of known valid but non-conformist postcodes. The only official one is 'G1R 0AA', the old girobank address, but you can override this method to extend the list.</p> <h2>PLANS</h2>
<p>The next majorish version of this module will support (but not require) the interface offered by Geo::Postalcode, so that one can be dropped into the place of the other. Some methods will not be relevant, but I'll try and keep as close a match as I can.</p> <h2>AUTHOR</h2>
<p>William Ross, wross@cpan.org</p>
<p>Development of this library is kindly supported by Amnesty International UK, who are pleased to see it distributed for public use but should not be held responsible for any shortcomings (or inadvertent copyright violations :).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004 William Ross, spanner ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
