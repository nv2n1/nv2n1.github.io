---
title: "map_geocode_nominatim(3)"
name: "map_geocode_nominatim"
section: "3"
letter: "m"
url: "/docs/linux/man/3-map_geocode_nominatim/"
description: "map::geocode::nominatim – Resolving geographical names with a Nominatim service"
---

<p>map::geocode::nominatim – Resolving geographical names with a Nominatim service</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require http</p><p>package require json</p><p>package require uri</p><p>package require snit</p><p>package require map::geocode::nominatim ?0.3?</p><p>::map::geocode::nominatim requestor ?-baseurl url? ?-callback callback? ?-error error callback?</p><p>$cmdprefix result</p><p>$cmdprefix errorstring</p><p>requestor search query</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class for accessing geocoding services which implement the <i>Nominatim</i> interface (see <b>References</b>)</p> <h2>API</h2>
<dl> 
<dt><b>::map::geocode::nominatim</b> <i>requestor</i> ?<b>-baseurl</b> <i>url</i>? ?<b>-callback</b> <i>callback</i>? ?<b>-error</b> <i>error callback</i>?</dt> 
<dd>Creates a geocoding request object <i>requestor</i>, which will send its requests to the <i>Nominatim</i> server. <p>The result of the command is <i>name</i>.</p> </dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt><b>-baseurl</b> <i>url</i></dt> 
<dd>The base URL of the <i>Nominatim</i> service. Default value is <i>OpenStreetMap's</i> service at <i>http://nominatim.openstreetmap.org/search</i> A possible free alternative is at <i>http://open.mapquestapi.com//nominatim/v1/search</i></dd> 
<dt><b>-callback</b> <i>cmdprefix</i></dt> 
<dd>A command prefix to be invoked when search result become available. The default setting, active when nothing was specified on object creation, is to print the <i>result</i> (see below) to <i>stdout</i>. The result of the command prefix is ignored. Errors thrown by the command prefix are caught and cause the invokation of the error callback (see option <b>-error</b> below), with the error message as argument. <p>The signature of the command prefix is:</p> </dd>
</dl> <dl> 
<dt><b>$cmdprefix</b> <i>result</i></dt> 
<dd>The <i>result</i> is a list of dictionaries, containing one item per hit. Each dictionary will have the following entries:</dd>
</dl> <dl> 
<dt>place_id</dt> 
<dd>The place ID (FIXME: what's this?)</dd> 
<dt>licence</dt> 
<dd>The data licence string</dd> 
<dt>osm_type</dt> 
<dd>The OSM type of the location</dd> 
<dt>osm_id</dt> 
<dd>FIXME</dd> 
<dt>boundingbox</dt> 
<dd>The coordinates of the bounding box (min and max latitude, min and max longitude)</dd> 
<dt>lat</dt> 
<dd>The location's latitude</dd> 
<dt>lon</dt> 
<dd>The location's longitude</dd> 
<dt>display_name</dt> 
<dd>the location's human readable name</dd> 
<dt>class</dt> 
<dd>FIXME</dd> 
<dt>type</dt> 
<dd>FIXME</dd> 
<dt>icon</dt> 
<dd>FIXME</dd>
</dl> <dl> 
<dt><b>-error</b> <i>cmdprefix</i></dt> 
<dd>A command prefix to be invoked when encountering errors. Typically these are HTTP errors. The default setting, active when nothing was specified on object creation, is to print the <i>errorstring</i> (see below) to <i>stderr</i>. The result of the command prefix is ignored. Errors thrown by the command prefix are passed to higher levels. <p>The signature of the command prefix is:</p> </dd>
</dl> <dl> 
<dt><b>$cmdprefix</b> <i>errorstring</i></dt> 

</dl> <h3>METHODS</h3>
<dl> 
<dt><i>requestor</i> <b>search</b> <i>query</i></dt> 
<dd>This method returns a list of dictionaries, one item per hit for the specified <i>query</i>.</dd>
</dl> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>http://wiki.openstreetmap.org/wiki/Nominatim</i></dd> 
<dt>[2]</dt> 
<dd><i>http://open.mapquestapi.com/nominatim/</i></dd>
</dl> <h2>KEYWORDS</h2>
<p>geocoding, http, location, map, nominatim, server, url</p>
