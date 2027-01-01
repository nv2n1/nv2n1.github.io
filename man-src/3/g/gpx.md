---
title: "gpx(3)"
name: "gpx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gpx/"
description: "gpx – Extracts waypoints, tracks and routes from GPX files"
---

<p>gpx – Extracts waypoints, tracks and routes from GPX files</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require gpx ?1.1?</p><p>::gpx::Create gpxFilename ?rawXML?</p><p>::gpx::Cleanup token</p><p>::gpx::GetGPXMetadata token</p><p>::gpx::GetWaypointCount token</p><p>::gpx::GetAllWaypoints token</p><p>::gpx::GetTrackCount token</p><p>::gpx::GetTrackMetadata token whichTrack</p><p>::gpx::GetTrackPoints token whichTrack</p><p>::gpx::GetRouteCount token</p><p>::gpx::GetRouteMetadata token whichRoute</p><p>::gpx::GetRoutePoints token whichRoute</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This module parses and extracts waypoints, tracks, routes and metadata from a GPX (GPS eXchange) file. Both GPX version 1.0 and 1.1 are supported.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::gpx::Create</b> <i>gpxFilename</i> ?<i>rawXML</i>?</dt> 
<dd>The <b>::gpx::Create</b> is the first command called to process GPX data. It takes the GPX data from either the <i>rawXML</i> parameter if present or from the contents of <i>gpxFilename</i>, and parses it using <i>tdom</i>. It returns a token value that is used by all the other commands.</dd> 
<dt><b>::gpx::Cleanup</b> <i>token</i></dt> 
<dd>This procedure cleans up resources associated with <i>token</i>. It is <i>strongly</i> recommended that you call this function after you are done with a given GPX file. Not doing so will result in memory not being freed, and if your app calls <b>::gpx::Create</b> enough times, the memory leak could cause a performance hit...or worse.</dd> 
<dt><b>::gpx::GetGPXMetadata</b> <i>token</i></dt> 
<dd>This procedure returns a dictionary of the metadata associated with the GPX data identified by <i>token</i>. The format of the metadata dictionary is described below, but keys <i>version</i> and <i>creator</i> will always be present.</dd> 
<dt><b>::gpx::GetWaypointCount</b> <i>token</i></dt> 
<dd>This procedure returns the number of waypoints defined in the GPX data identified by <i>token</i>.</dd> 
<dt><b>::gpx::GetAllWaypoints</b> <i>token</i></dt> 
<dd>This procedure returns the a list of waypoints defined in the GPX data identified by <i>token</i>. The format of each waypoint item is described below.</dd> 
<dt><b>::gpx::GetTrackCount</b> <i>token</i></dt> 
<dd>This procedure returns the number of tracks defined in the GPX data identified by <i>token</i>.</dd> 
<dt><b>::gpx::GetTrackMetadata</b> <i>token</i> <i>whichTrack</i></dt> 
<dd>This procedure returns a dictionary of the metadata associated track number <i>whichTrack</i> (1 based) in the GPX data identified by <i>token</i>. The format of the metadata dictionary is described below.</dd> 
<dt><b>::gpx::GetTrackPoints</b> <i>token</i> <i>whichTrack</i></dt> 
<dd>The procedure returns a list of track points comprising track number <i>whichTrack</i> (1 based) in the GPX data identified by <i>token</i>. The format of the metadata dictionary is described below.</dd> 
<dt><b>::gpx::GetRouteCount</b> <i>token</i></dt> 
<dd>This procedure returns the number of routes defined in the GPX data identified by <i>token</i>.</dd> 
<dt><b>::gpx::GetRouteMetadata</b> <i>token</i> <i>whichRoute</i></dt> 
<dd>This procedure returns a dictionary of the metadata associated route number <i>whichRoute</i> (1 based) in the GPX data identified by <i>token</i>. The format of the metadata dictionary is described below.</dd> 
<dt><b>::gpx::GetRoutePoints</b> <i>token</i> <i>whichRoute</i></dt> 
<dd>The procedure returns a list of route points comprising route number <i>whichRoute</i> (1 based) in the GPX data identified by <i>token</i>. The format of the metadata dictionary is described below.</dd>
</dl> <h2>DATA STRUCTURES</h2>
<dl> 
<dt>metadata dictionary</dt> 
<dd>The metadata associated with either the GPX document, a track, a route, a waypoint, a track point or route point is returned in a dictionary. The keys of that dictionary will be whatever optional GPX elements are present. The value for each key depends on the GPX schema for that element. For example, the value for a version key will be a string, while for a link key will be a sub-dictionary with keys <i>href</i> and optionally <i>text</i> and <i>type</i>.</dd> 
<dt>point item</dt> 
<dd>Each item in a track or route list of points consists of a list of three elements: <i>latitude</i>, <i>longitude</i> and <i>metadata dictionary</i>. <i>Latitude</i> and <i>longitude</i> are decimal numbers. The <i>metadata dictionary</i> format is described above. For points in a track, typically there will always be ele (elevation) and time metadata keys.</dd>
</dl> <h2>EXAMPLE</h2> <pre>% set token [::gpx::Create myGpxFile.gpx]
% set version [dict get [::gpx::GetGPXMetadata $token] version]
% set trackCnt [::gpx::GetTrackCount $token]
% set firstPoint [lindex [::gpx::GetTrackPoints $token 1] 0]
% lassign $firstPoint lat lon ptMetadata
% puts &quot;first point in the first track is at $lat, $lon&quot;
% if {[dict exists $ptMetadata ele]} {
     puts &quot;at elevation [dict get $ptMetadata ele] meters&quot;
  }
% ::gpx::Cleanup $token
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd>GPX: the GPS Exchange Format (<i>http://www.topografix.com/gpx.asp</i>)</dd> 
<dt>[2]</dt> 
<dd>GPX 1.1 Schema Documentation (<i>http://www.topografix.com/GPX/1/1/</i>)</dd> 
<dt>[3]</dt> 
<dd>GPX 1.0 Developer's Manual (<i>http://www.topografix.com/gpx_manual.asp</i>)</dd>
</dl> <h2>AUTHOR</h2>
<p>Keith Vetter</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>gpx</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>gps, gpx</p> <h2>CATEGORY</h2>
<p>File formats</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2010, Keith Vetter &lt;kvetter@gmail.com&gt;
</pre>
