---
title: "render_expired(1)"
name: "render_expired"
section: "1"
letter: "r"
url: "/docs/linux/man/1-render_expired/"
description: "render_expired – expires a list of map tiles so that they get re-rendered."
---

<p>render_expired – expires a list of map tiles so that they get re-rendered.</p>
 <h2>SYNOPSIS</h2>
<pre><code>render_expired [options] &lt; expire.list</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>render_expired</b> command.</p>
<p><b>render_expired</b> is a helper utility that takes a list of map tiles from stdin and expires them such that they will get re-rendered. Render_expired has three potential strategies of how to expire map tiles: 1) Render tiles directly: Render_expired can connect to the renderd socket and submit rendering requests for expired tiles directly 2) Delete tiles: Render_expired can delete expired tiles from disk. The next time the tile then gets viewed it will get re-rendered, assuming a dynamic rendering setup like mod_tile is installed 3) Mark tiles as dirty: A dynamic tile rendering system like mod_tile decides if a tile needs re-rendering by comparing the timestamp of the tile with the time of the planet-import-complet timestamp. Render_expired can set the timestamp of a tile back many years, ensuring it is older than the db import time, thus causeing the tile to be considered dirty and in need for re-render.</p>
<p>These three strategies can be combined and applied at different zoom levels. E.g. Zoom level 17-18 get deleted, z11 - z16 get marked dirty and z6 - z10 get rendered directly.</p>
<p>Render_expired takes a list of tiles from stdin which should be expired. The format of the list is one tile per line specified as z/x/y.</p>
<p>1/0/1</p>
<p>1/1/1</p>
<p>1/0/0</p>
<p>1/1/0</p>
<p>render_expired will automatically expand the list to cover the effected tiles at other zoom levels.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-c</b>|--config=CONFIG</dt> 
<dd>Specify a `renderd.conf` file from which to load various option values rather than specifying via command line. <p>The following options will be set (if present); however, they can be overridden if also specified:</p> <p><b>-s</b>|--socket</p> <p><b>-n</b>|--num-threads</p> <p><b>-t</b>|--tile-dir</p> <p><b>-z</b>|--min-zoom</p> <p><b>-Z</b>|--max-zoom</p> </dd> 
<dt><b>-m</b>|--map=MAP</dt> 
<dd>Specify the style-sheet for which to expire tiles. The default is &quot;default&quot;.</dd> 
<dt><b>-s</b>|--socket=SOCKET|HOSTNAME:PORT</dt> 
<dd>Specify the location of the renderd socket or hostname and port to connect to.</dd> 
<dt><b>-n</b>|--num-threads=N</dt> 
<dd>Specify the number of parallel requests to renderd. Should renderd have less threads active, requests will be queued. The default is 1.</dd> 
<dt><b>-t</b>|--tile-dir=DIR</dt> 
<dd>Specify the base directory where the rendered tiles are. The default is '/var/cache/renderd/tiles'</dd> 
<dt><b>-z</b>|--min-zoom=ZOOM</dt> 
<dd>Filter input to only render tiles greater than or equal to this zoom level (default is '0').</dd> 
<dt><b>-Z</b>|--max-zoom=ZOOM</dt> 
<dd>Filter input to only render tiles less than or equal to this zoom level (default is '20').</dd> 
<dt><b>-d</b>|--delete-from=ZOOM</dt> 
<dd>When expiring tiles of ZOOM or higher, delete them instead of re-rendering (default is off)</dd> 
<dt><b>-T</b>|--touch-from=ZOOM</dt> 
<dd>When expiring tiles of ZOOM or higher, touch them instead of re-rendering (default is off)</dd> 
<dt><b>-N</b>|--no-progress</dt> 
<dd>Disable display of progress messages (default is off)</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>Print out a help text for render_expired</dd> 
<dt><b>-V</b>|--version</dt> 
<dd>Print out the version number for render_expired</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>renderd(1)</b></p>
 <h2>AUTHOR</h2>
<p>render_expire was written by OpenStreetMap project members.</p>
<p>This manual page was written by OpenStreetMap authors.</p>
