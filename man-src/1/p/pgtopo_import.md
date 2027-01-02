---
title: "pgtopo_import(1)"
name: "pgtopo_import"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgtopo_import/"
description: "pgtopo_import – postgis topology importer"
---

<p>pgtopo_import – postgis topology importer</p>
 <h2>SYNTAX</h2>
<p>pgtopo_import [<i>options</i>] <i>topology</i></p>
 <h2>DESCRIPTION</h2>
<p>The pgtopo_import data loader reads an export file written by pgtopo_export and outputs an SQL script reconstructing the topology therein contained.</p>
 <h2>USAGE</h2>
<p>The &lt;topology&gt; is the name to give to the re-created topology, which can be different from the name of the topology the export was made from.</p>
<p>By default the SQL script is written on standard output.</p>
 <h2>OPTIONS</h2>
<p>These are the supported options</p>
<p>(Note that --skip-layers and --only-layers are mutually exclusive.)</p>
<dl> 
<dt><b>--skip-layers</b></dt> 
<dd>Do not include layers in the output SQL script. Just the topology schema.</dd> 
<dt><b>--only-layers</b></dt> 
<dd>Do not include the topology schema in the output SQL script. Just the layers.</dd> 
<dt><b>-f</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Read the export file from the specified filename, rather than from standard input. <b>-h</b> Display usage information.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>An example session using the loader to create an SQL file and uploading it might look like this:</p>
<p># <b>pgtopo_import city_data &lt; city_data.pgtopo_export | psql newdb</b></p>
 <h2>AUTHORS</h2>
<p>Originally written by Sandro Santilli &lt;strk@kbt.io&gt;.</p>
 <h2>SEE ALSO</h2>
<p>pgtopo_export(1)</p>
<p>More information is available at http://postgis.net</p>
