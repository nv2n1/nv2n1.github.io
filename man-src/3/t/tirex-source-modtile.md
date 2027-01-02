---
title: "Tirex::Source::ModTile(3)"
name: "tirex-source-modtile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-source-modtile/"
description: "Tirex::Source::ModTile – mod_tile a a source of job requests"
---

<p>Tirex::Source::ModTile -- mod_tile a a source of job requests</p> <h2>SYNOPSIS</h2>
<pre><code> my $source = &amp;Tirex::Source::ModTile-&gt;new();
 $source-&gt;notify();</code></pre><h2>DESCRIPTION</h2>
<p>Source using Tirex messages sent through mod_tile (Unix domain socket)</p> <h2>METHODS</h2> <h3>Tirex::Source::ModTile-&gt;<b>new()</b></h3>
<p>Create source object for Unix domain socket connection.</p> <h3>$source-&gt;readable($sock)</h3>
<p>Indicates to this source that the given socket is readable, and has data for this source.</p>
<p>The source will return STATUS_CONTINUE if it expects to continue reading, or STATUS_MESSAGE_COMPLETE if reading is complete. STATUS_SOCKET_CLOSED indicates that the peer has closed the connection.</p> <h3>$source-&gt;make_job($sock)</h3>
<p>Returns a new Tirex::Job object created from the data read by this source. Also decides whether or not this source would like to be notified of job completion, and if yes, flags the job accordingly.</p>
<p>These are the priority levels used in the Apache mod_tile and how they are translated in Tirex. (Note that in mod_tile the numbers do not imply higher or lower priority.)</p>
<p><i>cmdRender (1 in mod_tile, 2 in Tirex)</i></p>
<p>This priority is used by mod_tile if a &quot;very old&quot; tile is requested. The configuration option ModTileVeryOldThreshold controls what counts as &quot;very old&quot;. Unless the system load is higher than ModTileMaxLoadOld, a render request is triggered and mod_tile waits for up to ModTileRequestTimeout seconds. If a tile is not produced within that time, the old tile is returned.</p>
<p><i>cmdDirty (2 in mod_tile, 10 in Tirex)</i></p>
<p>This priority is used by mod_tile if</p>
<ul> <li>the /dirty URL is manually called for a tile</li> <li>an &quot;old&quot; or &quot;very old&quot; tile is requested but the load is too high to render it right away (the old tile will be delivered instead)</li> <li>a &quot;missing&quot; tile is requested but the load is too high to render it right away (a 404 error will be issued)</li>
</ul>
<p><i>cmdRenderPrio (5 in mod_tile, 1 in Tirex)</i></p>
<p>This priority is used by mod_tile if a &quot;missing&quot; tile is requested. Unless the system load is higher than ModTileMaxLoadMissing, a render request is triggered and mod_tile waits for up to ModTileMissingRequestTimeout seconds. If a tile is not produced within that time, a 404 error will be issued.</p>
<p><i>cmdRenderBulk (6 in mod_tile, 20 in Tirex)</i></p>
<p>Used for all &quot;missing tile&quot; render requests triggered by mod_tile if &quot;ModTileBulkMode On&quot; is set in the Apache configuration. In this mode, requests for old tiles are never issued. Never used if &quot;ModTileBulkMode Off&quot; (the default).</p>
<p><i>cmdRenderLow (7 in mod_tile, 25 in Tirex)</i></p>
<p>This priority is used by mod_tile if an &quot;old&quot; tile is requested. An &quot;old&quot; tile is one that is older than three days or, if a planet_import_complete file is present, older than this file. Unless the system load is higher than ModTileMaxLoadOld, a render request is triggered and mod_tile waits for up to ModTileRequestTimeout seconds. If a tile is not produced within that time, the old tile is returned.</p> <h3>$source-&gt;set_request_write_callback(\&amp;wcb}</h3>
<p>Specifies a function to be called if this source ever wants to receive writable events.</p> <h3>$source-&gt;notify($job)</h3>
<p>Prepares a notification message about successful tile rendering and informs the main select loop to give us a chance to write.</p> <h3>$source-&gt;writable($sock)</h3>
<p>Indicates to this source that the given socket is writable.</p>
<p>The source will attempt to send the prepared notification message, and return STATUS_MESSAGE_COMPLETE if the message has been fully sent. It will return STATUS_CONTINUE if sending needs to continue later. A return value of STATUS_SOCKET_CLOSED indicates that the peer has closed the connection.</p>
