---
title: "downloadosmtiles(1)"
name: "downloadosmtiles"
section: "1"
letter: "d"
url: "/docs/linux/man/1-downloadosmtiles/"
description: "downloadosmtiles – Download map tiles from OpenStreetMap"
---

<p>downloadosmtiles – Download map tiles from OpenStreetMap</p> <h2>SYNOPSIS</h2>
<pre><code>  downloadosmtiles --lat=49.5611:49.6282 --lon=10.951:11.0574 --zoom=13:14
  downloadosmtiles --link='http://www.openstreetmap.org/?lat=-23.5872&amp;lon=-46.6508&amp;zoom=12&amp;layers=B000FTF'
  downloadosmtiles --loadtilelist=filename</code></pre><h2>DESCRIPTION</h2>
<p>This script downloads all map tiles from an OpenStreetMap tile server for some geographic region in a range of zoom levels. The PNG images of the tiles are stored in a directory tree that mirrors the paths from the server.</p>
<p>A bounding box of geographic coordinates and a range of zoom levels must be selected by command line options.</p> <h2>COMMAND LINE OPTIONS</h2>
<p>Command line options may be abbreviated as long as they remain unambiguous.</p>
<p>At least either &quot;--latitude&quot;, &quot;--longitude&quot;, and &quot;--zoom&quot; or &quot;--link&quot; must be specified.</p> <h3>&quot;--latitude=latmin[:latmax]&quot;</h3>
<p>Selects the latitude of the bounding box of coordinates to download. May be one single real value or two real values separated by a colon in the range &quot;-85.0511..85.0511&quot;. If given only one value, just the tile (or row of tiles) at this latitude will be downloaded.</p>
<p>Default: none</p> <h3>&quot;--longitude=lonmin[:lonmax]&quot;</h3>
<p>Selects the longitude of the bounding box of coordinates to download. May be one single real value or two real values separated by a colon in the range &quot;-180.0..180.0&quot;. If given only one value, just the tile (or column of tiles) at this longitude will be downloaded.</p>
<p>Default: none</p> <h3>&quot;--zoom=zoommin[:zoommax]&quot;</h3>
<p>Selects the range of zoom levels to download the map tiles for. May be one single integer value or two integer values separated by a colon. OpenStreetMap supports zoom levels in the range 0..18. (This depends on the base URL and is not enforced by this script.)</p>
<p>Note that the number of tiles to download grows by a factor of up to four with each zoom level.</p>
<p>Default: none</p> <h3>&quot;--link=url&quot;</h3>
<p>An URL selecting &quot;--latitude&quot;, &quot;--longitude&quot;, and &quot;--zoom&quot; in one argument. The idea is to select the current view of OSM's slippy map by its permalink.</p>
<p>The argument to &quot;--link&quot; must be an URL containing the HTTP options &quot;?lat=s&amp;lon=s&amp;zoom=s&quot;. (Actually, the base URL will be ignored.) The script chooses a box around the latitude and longitude options. The size of the box depends on the zoom option.</p>
<p>If combined with &quot;--latitude&quot;, &quot;--longitude&quot;, or &quot;--zoom&quot;, these explicitly specified values override the implicitly specified values from &quot;--link&quot;.</p>
<p>Default: none</p> <h3>&quot;--baseurl=url&quot;</h3>
<p>The base URL of the server to download the tiles from.</p>
<p>Default: &lt;http://tile.openstreetmap.org&gt; (This is the base URL for the Mapnik tiles.)</p> <h3>&quot;--destdir=dir&quot;</h3>
<p>The directory where the tiles will be stored. The PNG files will be stored as &quot;dir/zoom/x/y.png&quot;.</p>
<p>Default: The current working directory.</p> <h3>&quot;--quiet&quot;</h3>
<p>Do not write any diagnostic messages. Only fatal errors will be reported.</p> <h3>&quot;--dumptilelist=filename&quot;</h3>
<p>Do not download any tiles at all, but write a list of tiles as selected by other command line options to the file named &quot;filename&quot;. See &quot;TILE LISTS&quot; below.</p> <h3>&quot;--loadtilelist=filename&quot;</h3>
<p>Read a list of tiles to download from the file &quot;filename&quot;. See &quot;TILE LISTS&quot; below.</p> <h2>EXAMPLE</h2>
<p>Select the region of interest in OSM's slippy map and follow the permalink in the lower left of the window. Lets assume this permalink to be &lt;http://www.openstreetmap.org/?lat=49.5782&amp;lon=11.0076&amp;zoom=12&amp;layers=B000FTF&gt;. Then</p>

<pre>  downloadosmtiles --link='http://www.openstreetmap.org/?lat=49.5782&amp;lon=11.0076&amp;zoom=12&amp;layers=B000FTF' --zoom=5:18
</pre>
<p>will download all tiles from zoom level 5 to 18 for this region.</p> <h2>TILE LISTS</h2>
<p>A list of tiles may be stored to and retrieved from external files using the &quot;--dumptilelist&quot; and &quot;--loadtilelist&quot; command line options. A set of tiles may be selected using the command line options &quot;--latitude&quot;, &quot;--longitude&quot;, &quot;--zoom&quot;, and &quot;--link&quot; and written to a file specified with &quot;--dumptilelist&quot;. This list may be read at a later date using the &quot;--loadtilelist&quot; option.</p>
<p>This may be useful to postpone the download of the tiles, to edit the list of tiles, or to use some external tool to generate this list.</p>
<p>The tile lists are read and written in YAML format. Please note that this is an experimental feature in the current version. The file format is not considered stable yet. There is no guarantee that a list of tiles generated by one version of this script may be read in by a future version.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>http_proxy</dt> 
 
<dt>ftp_proxy</dt> 
 
<dt>xxx_proxy</dt> 
 
<dt>no_proxy</dt> 
<dd>These environment variables can be set to enable communication through a proxy server. This is implemented by LWP::UserAgent.</dd>
</dl> <h2>BUGS</h2>
<ul> <li>Ranges in the command line options must always be increasing. While this is considered a feature for &quot;--latitude&quot; and &quot;--zoom&quot;, it means that it is impossible for a range in the &quot;--longitude&quot; argument to cross the 180 degree line. A command line option like &quot;--longitude=179.5:-179.5&quot; will not work as one should expect.</li> <li>The bounding box selected by the &quot;--link&quot; command line option does not always correspond to the current view in the slippy map. The problem is that the permalink from the slippy map only contains one position and not the bounds of the current view. The actual view of the slippy map depends on many factors, including the size of the browser window. Thus, there is not much that can be done about this issue.</li>
</ul> <h2>SEE ALSO</h2>
<p>&lt;http://wiki.openstreetmap.org/wiki/Slippy_Map&gt;</p> <h2>AUTHOR</h2>
<p>Rolf Krahl &lt;rotkraut@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2008-2010 by Rolf Krahl</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
