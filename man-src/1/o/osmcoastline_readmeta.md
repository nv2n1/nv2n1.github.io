---
title: "osmcoastline_readmeta(1)"
name: "osmcoastline_readmeta"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmcoastline_readmeta/"
description: "osmcoastline_readmeta – display metadata from database created by osmcoastline"
---

<p>osmcoastline_readmeta – display metadata from database created by osmcoastline</p> <h2>SYNOPSIS</h2>
<pre><code>osmcoastline_readmeta [COASTLINE-DB]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Display usage information.</dd> 
<dt>-V, --version</dt> 
<dd>Display program version and license information.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This program displays various meta data from a database created by the <b>osmcoastline</b> program.</p>
<p>If no database name is specified on the command line “testdata.db” is used.</p>
<p>Displayed are the command line options used to create the database, some statistics about the coastline, the number of warnings and errors detected and more.</p>
<p>This will only work if the (default) “SQLite” output format has been used on the <b>osmcoastline</b> program.</p> <h2>SEE ALSO</h2>
<ul> <li><b>osmcoastline</b>(1)</li> <li><a href="https://osmcode.org/osmcoastline/">Project page</a></li> <li><a href="https://wiki.openstreetmap.org/wiki/OSMCoastline">OSMCoastline in OSM wiki</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012-2026 Jochen Topf &lt;jochen@topf.org&gt;. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
