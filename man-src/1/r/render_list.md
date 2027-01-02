---
title: "render_list(1)"
name: "render_list"
section: "1"
letter: "r"
url: "/docs/linux/man/1-render_list/"
description: "render_list – renders a list of map tiles by sending requests to a rendering daemon."
---

<p>render_list – renders a list of map tiles by sending requests to a rendering daemon.</p>
 <h2>SYNOPSIS</h2>
<pre><code>render_list [options] &lt; render.list</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>render_list</b> command.</p>
<p><b>render_list</b> is a helper utility that takes a list of map tiles from stdin and sends the requests to a rendering daemon</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-a</b>|--all</dt> 
<dd>Render all tiles in given zoom level range instead of reading from STDIN.</dd> 
<dt><b>-c</b>|--config=CONFIG</dt> 
<dd>Specify a `renderd.conf` file from which to load various option values rather than specifying via command line. <p>The following options will be set (if present); however, they can be overridden if also specified:</p> <p><b>-s</b>|--socket</p> <p><b>-n</b>|--num-threads</p> <p><b>-t</b>|--tile-dir</p> <p><b>-z</b>|--min-zoom</p> <p><b>-Z</b>|--max-zoom</p> </dd> 
<dt><b>-f</b>|--force</dt> 
<dd>Render tiles even if they seem current.</dd> 
<dt><b>-m</b>|--map=MAP</dt> 
<dd>Render tiles in this map (default is 'default').</dd> 
<dt><b>-l</b>|--max-load=LOAD</dt> 
<dd>Sleep if load is this high (default is '16').</dd> 
<dt><b>-s</b>|--socket=SOCKET|HOSTNAME:PORT</dt> 
<dd>Unix domain socket name or hostname and port for contacting renderd (default is '/run/renderd/renderd.sock').</dd> 
<dt><b>-n</b>|--num-threads=N</dt> 
<dd>The number of parallel request threads (default is '1').</dd> 
<dt><b>-t</b>|--tile-dir=TILE_DIR</dt> 
<dd>Tile cache directory (default is '/var/cache/renderd/tiles').</dd> 
<dt><b>-z</b>|--min-zoom=ZOOM</dt> 
<dd>Filter input to only render tiles greater than or equal to this zoom level (default is '0').</dd> 
<dt><b>-Z</b>|--max-zoom=ZOOM</dt> 
<dd>Filter input to only render tiles less than or equal to this zoom level (default is '20').</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>Print out a help text for render_list</dd> 
<dt><b>-V</b>|--version</dt> 
<dd>Print out the version number for render_list</dd>
</dl>
<p>If you are using <b>-a</b>|--all, you can restrict the tile range by adding these options:</p>
<p>(please note that tile coordinates must be positive integers and are not latitude and longitude values)</p>
<p> <br/> <b>-g</b>|--min-lat=LATITUDE minimum latitude <br/> <b>-G</b>|--max-lat=LATITUDE maximum latitude <br/> <b>-w</b>|--min-lon=LONGITUDE minimum longitude <br/> <b>-W</b>|--max-lon=LONGITUDE maximum longitude <br/> <b>-x</b>|--min-x=X minimum X tile coordinate <br/> <b>-X</b>|--max-x=X maximum X tile coordinate <br/> <b>-y</b>|--min-y=Y minimum Y tile coordinate <br/> <b>-Y</b>|--max-y=Y maximum Y tile coordinate</p>
<p>Without <b>-a</b>|--all, send a list of tiles to be rendered from STDIN in the format: <br/> X Y Z e.g. <br/> 0 0 1 <br/> 0 1 1 <br/> 1 0 1 <br/> 1 1 1</p>
<p>The above would cause all 4 tiles at zoom 1 to be rendered</p> <h2>SEE ALSO</h2>
<p><b>renderd(1)</b></p>
 <h2>AUTHOR</h2>
<p>render_list was written by OpenStreetMap project members.</p>
<p>This manual page was written by OpenStreetMap authors.</p>
