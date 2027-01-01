---
title: "kcatalogprint(8)"
name: "kcatalogprint"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kcatalogprint/"
description: "kcatalogprint – Knot DNS catalog print utility"
---

<p>kcatalogprint – Knot DNS catalog print utility</p> <h2>SYNOPSIS</h2>
<pre><code>kcatalogprint [config_option] [options]</code></pre><h2>DESCRIPTION</h2>
<p>The program prints zone catalog stored in a catalog database.</p> <h3>Config options</h3> <dl> 
<dt><b>-c</b>, <b>--config</b> <i>file</i></dt> 
<dd>Use a textual configuration file (default is <b>/usr/local/etc/knot/knot.conf</b>).</dd> 
<dt><b>-C</b>, <b>--confdb</b> <i>directory</i></dt> 
<dd>Use a binary configuration database directory (default is <b>/usr/local/var/lib/knot/confdb</b>). The default configuration database, if exists, has a preference to the default configuration file.</dd> 
<dt><b>-D</b>, <b>--dir</b> <i>path</i></dt> 
<dd>Use specified catalog database path and default configuration.</dd>
</dl><h3>Options</h3> <dl> 
<dt><b>-a</b>, <b>--catalog</b></dt> 
<dd>Filter the output by catalog zone name.</dd> 
<dt><b>-m</b>, <b>--member</b></dt> 
<dd>Filter the output by member zone name.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the program help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version. The option <b>-VV</b> makes the program print the compile time configuration summary.</dd>
</dl><h2>EXIT VALUES</h2>
<p>Exit status of 0 means successful operation. Any other exit status indicates an error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-knotd/">knotd</a>(8)</b>, <b><a href="/docs/linux/man/5-knot-conf/">knot.conf</a>(5)</b>.</p> <h2>AUTHOR</h2>
<p>CZ.NIC, z.s.p.o. and contributors &lt;https://www.knot-dns.cz/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) CZ.NIC, z.s.p.o. and contributors</p>
