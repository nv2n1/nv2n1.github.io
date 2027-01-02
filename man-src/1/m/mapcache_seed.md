---
title: "mapcache_seed(1)"
name: "mapcache_seed"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapcache_seed/"
description: "mapcache_seed – generate tiles to seed mapcache"
---

<p>mapcache_seed – generate tiles to seed mapcache</p> <h2>SYNOPSIS</h2>
<pre><code>mapcache_seed
-c /path/to/mapcache.xml [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mapcache_seed</b> is an advanced seeding tool for mapcache, whose main features are:</p>
<dl> 
<dt>•</dt> 
<dd>configurable number of seeding threads, to speed up the rendering</dd> 
<dt>•</dt> 
<dd>ability to reseed tiles older than a certain timestamp</dd> 
<dt>•</dt> 
<dd>ability to seed tiles given a shapefile/OGR datasource</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--config</b> <i>file</i></dt> 
<dd>Path to the mapcache.xml configuration file that contains the tilesets that need to be seeded.</dd> 
<dt><b>-C</b>, <b>--cache</b> <i>override</i></dt> 
<dd>Override cache used by selected tileset (useful for selectively seeding fallback/multitier caches).</dd> 
<dt><b>-t</b>, <b>--tileset</b> <i>name</i></dt> 
<dd>Name of the tileset that must be seeded.</dd> 
<dt><b>-g</b>, <b>--grid</b> <i>name</i></dt> 
<dd>Name of the grid that must be seeded (the selected tileset must reference the given grid).</dd> 
<dt><b>-z</b>, <b>--zoom</b> <i>minzoom,maxzoom</i></dt> 
<dd>(Optional) Start and end zoom levels that must be seeded, separated by a comma, e.g. 0,6.</dd> 
<dt><b>-M</b>, <b>--metasize</b> <i>width,height</i></dt> 
<dd>Override metatile size while seeding, e.g. 8,8.</dd> 
<dt><b>-e</b>, <b>--extent</b> <i>minx,miny,maxx,maxy</i></dt> 
<dd>(Optional) Bounding box of the area to seed.</dd> 
<dt><b>-o</b>, <b>--older</b> <i>timestamp|now</i></dt> 
<dd>(Optional) Only seed tiles that are older than the given value. The value can either be the string &quot;now&quot;, or a date formatted like year/month/day hour:minute, e.g.: &quot;2011/01/31 20:45&quot;. (Note that a full timestamp should be quoted).</dd> 
<dt><b>-n</b>, <b>--nthreads</b> <i>number</i></dt> 
<dd>Number of parallel threads that should be used to request tiles from the WMS source. The default is 1, but can be set higher if the WMS server can withstand parallel requests (as a rule of thumb, the value chosen here should never be much higher than the number of cpus on the WMS server). (Incompatible with <b>-p</b>/<b>--nprocesses</b>).</dd> 
<dt><b>-p</b>, <b>--nprocesses</b> <i>number</i></dt> 
<dd>Number of parallel processes that should be used to request tiles from the WMS source. (Incompatible with <b>-n</b>/<b>--nthreads</b>).</dd> 
<dt><b>-P</b>, <b>--precent</b> <i>number</i></dt> 
<dd>Percent of failed requests allowed from the last 1000 before we abort (default: 1%, set to 0 to abort on first error).</dd> 
<dt><b>-L</b>, <b>--log-failed</b> <i>file</i></dt> 
<dd>Log failed tiles to <i>file</i>.</dd> 
<dt><b>-R</b>, <b>--retry-failed</b> <i>file</i></dt> 
<dd>Rtry failed requests logged to <i>file</i> by <b>--log-failed</b>.</dd> 
<dt><b>-m</b>, <b>--mode</b> <i>seed|delete|transfer</i></dt> 
<dd>Mode the utility will be running in: either seed (default), delete or transfer.</dd> 
<dt><b>-x</b>, <b>--transfer</b> <i>tileset</i></dt> 
<dd>Name of tileset to transfer.</dd> 
<dt><b>-D</b>, <b>--dimension</b> <i>DIMENSION=VALUE</i></dt> 
<dd>Used to specify which dimension to use if the tileset supports dimensions. Can be used multiple times to set multiple dimensions, e.g. <b>-D</b> &quot;DIM1=VAL1&quot; <b>-D</b> &quot;DIM2=VAL2&quot;.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print progress messages to the standard output.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force tile recreation even if it already exists.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbose debugging info (if compiled in).</dd>
</dl>
<p><b>Optional Commandline options when using OGR/GEOS</b>.</p>
<p>At compile time, if OGR and GEOS where found on the system, the seeder tool supports additional options to seed only the tiles that cover an arbitrary geographical area.</p>
<p><i>Important:</i> Note that for the time being, the OGR datasource should be in the same projection as the grid you are seeding, as there is no automatic reprojection from the datasource projection to the grid projection.</p>
<dl> 
<dt><b>-d</b>, <b>--ogr-datasource</b> <i>datasource</i></dt> 
<dd>OGR connection to the spatial source. Consult the OGR documentation for all that is supported. In the simplest case (e.g. a Shapefile), this is just the full filename of the shapefile.</dd> 
<dt><b>-l</b>, <b>--ogr-layer</b> <i>layer</i></dt> 
<dd>(Optional) For datasources that contain multiple layers (e.g. postgis, with multiple tables), determines which layer will be used.</dd> 
<dt><b>-s</b>, <b>--ogr-sql</b> <i>SQL</i></dt> 
<dd>OGR sql expression that can be applied (see http://www.gdal.org/ogr/ogr_sql.html).</dd> 
<dt><b>-w</b>, <b>--ogr-where</b> <i>where</i></dt> 
<dd>SQL &quot;where&quot; expression to filter out returned values. This would typically be used to select only the geometry of a given country if the datasource contains all the world contours.</dd>
</dl> <h2>NOTES</h2>
<p>The seeding utility must be run under the same user account as the user running the webserver. This is required so the permissions on the tiles created by the seeder are accessible by the webserver, and conversely so the seeder has the rights to write files to directories created by the webserver.</p>
<p>A sample seeding session goes like this:</p>

<pre>        [user@host]$ sudo www-data
        [www-data@host]$ mapcache_seed -c /path/to/www/conf/mapcache.xml [options]
        [www-data@host]$ logout
        [user@host]$
      </pre> <h2>EXAMPLE</h2>
<p>Seed the &quot;osm&quot; tileset with the &quot;g&quot;(google/web-mercator) grid:</p>

<pre>        mapcache_seed -c mapcache.xml -t osm -g g
      </pre>
<p>Seed levels 0 through 12:</p>

<pre>        mapcache_seed -c mapcache.xml -t osm -g g -z 0,12
      </pre>
<p>Given a shapefile that contains the world country contours, seed only the areas that are covered by land (i.e. skip the oceans). Also use 4 request threads in parallel:</p>

<pre>        mapcache_seed -c mapcache.xml -t osm -g g -z 0,12 -n 4 -d /path/to/seed.shp
      </pre>
<p>Same as beforehand, but only seed the USA (notice the quote usage, required to create valid sql with a single-quoted 'US':</p>

<pre>        mapcache_seed -c mapcache.xml -t osm -g g -z 0,12 -n 4 -d /path/to/seed.shp -w &quot;FIPS_A2='US'&quot;
      </pre>
<p>Reseed levels 0 to 12 (this could also be done by deleting the cache for levels 0 to 12 and doing a classic seed, but doing so this way does not slow down the access from web clients):</p>

<pre>        mapcache_seed -c mapcache.xml -t osm -g g -z 0,12 -o now
      </pre>
