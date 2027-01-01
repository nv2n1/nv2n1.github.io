---
title: "WebService::MusicBrainz(3)"
name: "webservice-musicbrainz"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-musicbrainz/"
description: "WebService::MusicBrainz"
---

<p>WebService::MusicBrainz</p> <h2>SYNOPSIS</h2>
<pre><code>    use WebService::MusicBrainz;
    my $mb = WebService::MusicBrainz-&gt;new();
    my $result = $mb-&gt;search($resource =&gt; { $search_key =&gt; 'search value' });
    my $result = $mb-&gt;search($resource =&gt; { $search_key =&gt; 'search value', fmt =&gt; 'json' });  # fmt =&gt; 'json' is default
    my $result_dom = $mb-&gt;search($resource =&gt; { $search_key =&gt; 'search value', fmt =&gt; 'xml' });</code></pre><h2>DESCRIPTION</h2>
<p>API to search the musicbrainz.org database</p> <h2>VERSION</h2>
<p>Version 1.0 and future releases are not backward compatible with pre-1.0 releases. This is a complete re-write using version 2.0 of the MusicBrainz API and Mojolicious.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $mb = WebService::MusicBrainz-&gt;new();
</pre> <h3>search</h3>
<pre> my $result_list = $mb-&gt;search($resource =&gt; { param1 =&gt; 'value1' });
 my $result = $mb-&gt;search($resource =&gt; { mbid =&gt; 'mbid' });
 my $result_more = $mb-&gt;search($resource =&gt; { mbid =&gt; 'mbid', inc =&gt; 'extra stuff' });
 Valid values for $resource are:  area, artist, event, instrument, label, recording, release, release-group, series, work, url
The default is to return decoded JSON as a perl data structure.  Specify format =&gt; 'xml' to return the results as an instance of Mojo::DOM.
</pre>
<p><i>Search by MBID</i></p>

<pre>  my $result = $mb-&gt;search($resource =&gt; { mbid =&gt; 'xxxxxx' });
</pre>
<p>The &quot;inc&quot; search parameter is only allowed when searching for any particular &quot;mbid&quot;.</p>
<p><i>Search area</i></p>

<pre>  my $area_list_results = $mb_ws-&gt;search(area =&gt; { iso =&gt; 'US-OH' });
  my $area_list_results = $mb_ws-&gt;search(area =&gt; { area =&gt; 'cincinnati' });
  my $area_list_results = $mb_ws-&gt;search(area =&gt; { alias =&gt; 'new york' });
  my $area_list_results = $mb_ws-&gt;search(area =&gt; { sortname =&gt; 'new york' });
  my $area_list_results = $mb_ws-&gt;search(area =&gt; { area =&gt; 'new york', type =&gt; 'city' });
  my $area_result = $mb_ws-&gt;search(area =&gt; { mbid =&gt; '0573177b-9ff9-4643-80bc-ed2513419267' });
  my $area_result = $mb_ws-&gt;search(area =&gt; { mbid =&gt; '0573177b-9ff9-4643-80bc-ed2513419267', inc =&gt; 'area-rels' });
</pre>
<p><i>Search artist</i></p>

<pre> # JSON example
 my $artists = $mb-&gt;search(artist =&gt; { artist =&gt; 'Ryan Adams' });
 my $artists = $mb-&gt;search(artist =&gt; { artist =&gt; 'Ryan Adams', type =&gt; 'person' });
 my $artist_country = $artists-&gt;{artists}-&gt;[0]-&gt;{country};
 # XML example
 my $artists = $mb-&gt;search(artist =&gt; { artist =&gt; 'Ryan Adams', type =&gt; 'person', fmt =&gt; 'xml' });
 my $artist_country = $artists-&gt;at('country')-&gt;text;
 # find this particular artist
 my $artist = $mb-&gt;search(artist =&gt; { mbid =&gt; '5c2d2520-950b-4c78-84fc-78a9328172a3' });
 # find this particular artist and include release and artist relations (members of the band)
 my $artist = $mb-&gt;search(artist =&gt; { mbid =&gt; '5c2d2520-950b-4c78-84fc-78a9328172a3', inc =&gt; ['releases','artist-rels'] });
 # artists that started in Cincinnati
 my $artists = $mb-&gt;search(artist =&gt; { beginarea =&gt; 'Cincinnati' });
</pre>
<p><i>Search label</i></p>

<pre> my $labels = $mb-&gt;search(label =&gt; { label =&gt; 'Death' });
</pre>
<p><i>Search recording</i></p>

<pre> my $recordings = $mb-&gt;search(recording =&gt; { artist =&gt; 'Taylor Swift' });
</pre>
<p><i>Search release</i></p>

<pre> my $releases = $mb-&gt;search(release =&gt; { release =&gt; 'Love Is Hell', status =&gt; 'official' });
 print &quot;RELEASE COUNT: &quot;, $releases-&gt;{count}, &quot;\n&quot;;
</pre> <h2>DEBUG</h2>
<p>Set environment variable MUSICBRAINZ_DEBUG=1</p>
<ul> <li>The URL that is generated for the search will output to STDOUT.</li> <li>The formatted output (JSON or XML) will be output to STDOUT</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt>Bob Faist &lt;bob.faist@gmail.com&gt;</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2017 by Bob Faist</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>https://musicbrainz.org/doc/MusicBrainz_API</p>
