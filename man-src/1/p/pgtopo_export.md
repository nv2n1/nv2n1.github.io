---
title: "pgtopo_export(1)"
name: "pgtopo_export"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgtopo_export/"
description: "pgtopo_export – postgis topology exporter"
---

<p>pgtopo_export – postgis topology exporter</p>
 <h2>SYNTAX</h2>
<p>pgtopo_export [<i>options</i>] <i>database</i> <i>topology</i></p>
 <h2>DESCRIPTION</h2>
<p>The pgtopo_export script connects to the named database and exports data of the named topology and associated layers to a file with a custom format.</p>
 <h2>USAGE</h2>
<p>The &lt;database&gt; is the name of the database to connect to.</p>
<p>The &lt;topology&gt; is the name of the topology to read data from.</p>
 <h2>OPTIONS</h2>
<p>The commandline options are:</p>
<dl> 
<dt><b>-f</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Write the output to a particular filename instead of stadard output.</dd> 
<dt><b>--skip-layers</b></dt> 
<dd>Do not export layers, just topology primitives. <b>-h</b> Display usage information.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>An example session using the exporter to create an export file of a topology &quot;city_data&quot; from a database might look like this:</p>
<p># <b>pgtopo_export -f city_data.pgtopo_export my_db city_data</b></p>
 <h2>AUTHORS</h2>
<p>Originally written by Sandro Santilli &lt;strk@kbt.io&gt;.</p>
 <h2>SEE ALSO</h2>
<p>pgtopo_import(1)</p>
<p>More information is available at http://postgis.net</p>
