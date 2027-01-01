---
title: "kjournalprint(8)"
name: "kjournalprint"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kjournalprint/"
description: "kjournalprint – Knot DNS journal print utility"
---

<p>kjournalprint – Knot DNS journal print utility</p> <h2>SYNOPSIS</h2>
<p>kjournalprint [config_option] [options] zone_name</p><p>kjournalprint [config_option] -z</p><h2>DESCRIPTION</h2>
<p>The program prints zone history stored in a journal database. As default, changes are colored for terminal.</p> <h3>Parameters</h3> <dl> 
<dt><b><i>zone_name</i></b></dt> 
<dd>A name of the zone to print the history for.</dd>
</dl><h3>Config options</h3> <dl> 
<dt><b>-c</b>, <b>--config</b> <i>file</i></dt> 
<dd>Use a textual configuration file (default is <b>/usr/local/etc/knot/knot.conf</b>).</dd> 
<dt><b>-C</b>, <b>--confdb</b> <i>directory</i></dt> 
<dd>Use a binary configuration database directory (default is <b>/usr/local/var/lib/knot/confdb</b>). The default configuration database, if exists, has a preference to the default configuration file.</dd> 
<dt><b>-D</b>, <b>--dir</b> <i>path</i></dt> 
<dd>Use specified journal database path and default configuration.</dd>
</dl><h3>Options</h3> <dl> 
<dt><b>-z</b>, <b>--zone-list</b></dt> 
<dd>Instead of reading the journal, display the list of zones in the DB.</dd> 
<dt><b>-l</b>, <b>--limit</b> <i>limit</i></dt> 
<dd>Limits the number of displayed changes.</dd> 
<dt><b>-s</b>, <b>--serial</b> <i>soa</i></dt> 
<dd>Start at a specific SOA serial.</dd> 
<dt><b>-M</b>, <b>--merge</b></dt> 
<dd>Print the changesets merged into one changeset. If zone-in-journal is present, the stored contents with all the changesets applied will be printed.</dd> 
<dt><b>-H</b>, <b>--check</b></dt> 
<dd>Enable additional journal semantic checks during printing.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Debug mode brief output.</dd> 
<dt><b>-x</b>, <b>--mono</b></dt> 
<dd>Don't generate colorized output.</dd> 
<dt><b>-X</b>, <b>--color</b></dt> 
<dd>Force colorized output.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the program help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version. The option <b>-VV</b> makes the program print the compile time configuration summary.</dd>
</dl><h2>EXIT VALUES</h2>
<p>Exit status of 0 means successful operation. Any other exit status indicates an error.</p> <h2>EXAMPLES</h2>
<p>Last (most recent) 5 changes without colors:</p> 
<pre>$ kjournalprint -xl 5 /var/lib/knot/journal example.com.
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-knotd/">knotd</a>(8)</b>, <b><a href="/docs/linux/man/5-knot-conf/">knot.conf</a>(5)</b>.</p> <h2>AUTHOR</h2>
<p>CZ.NIC, z.s.p.o. and contributors &lt;https://www.knot-dns.cz/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) CZ.NIC, z.s.p.o. and contributors</p>
