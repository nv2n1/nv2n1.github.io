---
title: "OpenGuides::Search(3)"
name: "openguides-search"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openguides-search/"
description: "OpenGuides::Search – Search form generation and processing for OpenGuides."
---

<p>OpenGuides::Search – Search form generation and processing for OpenGuides.</p> <h2>DESCRIPTION</h2>
<p>Does search stuff for OpenGuides. Distributed and installed as part of the OpenGuides project, not intended for independent installation. This documentation is probably only useful to OpenGuides developers.</p> <h2>SYNOPSIS</h2>
<pre><code>  use CGI;
  use OpenGuides::Config;
  use OpenGuides::Search;
  my $config = OpenGuides::Config-&gt;new( file =&gt; "wiki.conf" );
  my $search = OpenGuides::Search-&gt;new( config =&gt; $config );
  my %vars = CGI::Vars();
  $search-&gt;run( vars =&gt; \%vars );</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  my $config = OpenGuides::Config-&gt;new( file =&gt; &quot;wiki.conf&quot; );
  my $search = OpenGuides::Search-&gt;new( config =&gt; $config );
    </pre> </dd> 
<dt><b>wiki</b></dt> 
<dd> <pre>  my $wiki = $search-&gt;wiki;
    </pre> <p>An accessor; returns the underlying Wiki::Toolkit object.</p> </dd> 
<dt><b>config</b></dt> 
<dd> <pre>  my $config = $search-&gt;config;
    </pre> <p>An accessor; returns the underlying OpenGuides::Config object.</p> </dd> 
<dt><b>run</b></dt> 
<dd> <pre>  my %vars = CGI::Vars();
  $search-&gt;run(
                vars           =&gt; \%vars,
                return_output  =&gt; 1,   # defaults to 0
                return_tt_vars =&gt; 1,  # defaults to 0
              );
    </pre> <p>The &quot;return_output&quot; parameter is optional. If supplied and true, the stuff that would normally be printed to STDOUT will be returned as a string instead.</p> <p>The &quot;return_tt_vars&quot; parameter is also optional. If supplied and true, the template is not processed and the variables that would have been passed to it are returned as a hash. This parameter takes precedence over &quot;return_output&quot;.</p> <p>These two parameters exist to make testing easier; you probably don't want to use them in production.</p> <p>You can also request just the raw search results:</p>  <pre>  my %results = $search-&gt;run(
                              os_x    =&gt; 528864,
                              os_y    =&gt; 180797,
                              os_dist =&gt; 750,
                              format  =&gt; &quot;raw&quot;,
                            );
    </pre> <p>Results are returned as a hash, keyed on the page name. All results are returned, not just the first &quot;page&quot;. The values in the hash are hashes themselves, with the following key/value pairs:</p> </dd>
</dl> <ul> <li>name</li> <li>wgs84_lat - WGS-84 latitude</li> <li>wgs84_long - WGS-84 longitude</li> <li>summary</li> <li>distance - distance (in metres) from origin, if origin exists</li> <li>score - relevance to search string, if search string exists; higher score means more relevance</li>
</ul> <p>In case you're struggling to follow the code, it does the following: 1) Processes the parameters, and bails out if it hit a problem with them 2) If a search string was given, do a text search 3) If distance search paramaters were given, do a distance search 4) If no search has occured, print out the search form 5) If an error occured, bail out 6) If we got a single hit on a string search, redirect to it 7) If no results were found, give an empty search results page 8) Sort the results by either score or distance 9) Decide which results to show, based on paging 10) Display the appropriate page of the results</p> <h2>INPUT</h2>
<dl> 
<dt><b>word</b></dt> 
<dd>a single word will be matched as-is. For example, a search on  <pre>  escalator
    </pre> <p>will return all pages containing the word &quot;escalator&quot;.</p> </dd> 
<dt><b>AND searches</b></dt> 
<dd>A list of words with no punctuation will be ANDed, for example:  <pre>  restaurant vegetarian
    </pre> <p>will return all pages containing both the word &quot;restaurant&quot; and the word &quot;vegetarian&quot;.</p> </dd> 
<dt><b>OR searches</b></dt> 
<dd>A list of words separated by commas (and optional spaces) will be ORed, for example:  <pre>  restaurant, cafe
    </pre> <p>will return all pages containing either the word &quot;restaurant&quot; or the word &quot;cafe&quot;.</p> </dd> 
<dt><b>phrase searches</b></dt> 
<dd>Enclose phrases in double quotes, for example:  <pre>  &quot;meat pie&quot;
    </pre> <p>will return all pages that contain the exact phrase &quot;meat pie&quot; - not pages that only contain, for example, &quot;apple pie and meat sausage&quot;.</p> </dd>
</dl> <h2>SEARCHING BY DISTANCE</h2>
<p>To perform a distance search, you need to supply one of the following sets of criteria to specify the distance to search within, and the origin (centre) of the search:</p>
<dl> 
<dt><b>os_dist, os_x, and os_y</b></dt> 
<dd>Only works if you chose to use British National Grid in wiki.conf</dd> 
<dt><b>osie_dist, osie_x, and osie_y</b></dt> 
<dd>Only works if you chose to use Irish National Grid in wiki.conf</dd> 
<dt><b>latlong_dist, latitude, and longitude</b></dt> 
<dd>Should always work, but has a habit of &quot;finding&quot; things a couple of metres away from themselves.</dd>
</dl>
<p>You can perform both pure distance searches and distance searches in combination with text searches.</p> <h2>OUTPUT</h2>
<p>Results will be put into some form of relevance ordering. These are the rules we have tests for so far (and hence the only rules that can be relied on):</p>
<ul> <li>A match on page title will score higher than a match on page category or locale.</li> <li>A match on page category or locale will score higher than a match on page content.</li> <li>Two matches in the title beats one match in the title and one in the content.</li>
</ul> <h2>AUTHOR</h2>
<p>The OpenGuides Project (openguides-dev@lists.openguides.org)</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2003-2013 The OpenGuides Project.  All Rights Reserved.
</pre>
<p>The OpenGuides distribution is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>OpenGuides</p>
