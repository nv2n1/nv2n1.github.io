---
title: "osmium-output-headers(5)"
name: "osmium-output-headers"
section: "5"
letter: "o"
url: "/docs/linux/man/5-osmium-output-headers/"
description: "osmium-output-headers – Header options that can be set on output files"
---

<p>osmium-output-headers – Header options that can be set on output files</p> <h2>DESCRIPTION</h2>
<p>Most osmium commands that write OSM files can set values in the file header of the OSM file using the <b>--output-header</b> option.</p>
<p>The format generally is <b>--output-header=OPTION=VALUE</b>. For some commands you can use the special format <b>--output-header=OPTION!</b> (ie. an exclamation mark after the <i>OPTION</i> and no value set) to set the value to the same as in the input file. See the individual command man pages for where this is allowed.</p> <h2>HEADER OPTIONS</h2>
<dl> 
<dt>generator</dt> 
<dd>Set the “generator program” value. Default is “osmium/VERSION”. Can also be set using the <b>--generator</b> option. (XML and PBF files only.)</dd> 
<dt>xml_josm_upload</dt> 
<dd>Value of the upload attribute on the osm XML element (true or false) for use in JOSM. (XML files only.)</dd> 
<dt>osmosis_replication_timestamp</dt> 
<dd>Timestamp used in replication (PBF files only).</dd> 
<dt>osmosis_replication_sequence_number</dt> 
<dd>Sequence number used in replication (PBF files only).</dd> 
<dt>osmosis_replication_base_url</dt> 
<dd>Base URL for change files used in replication (PBF files only).</dd> 
<dt>sorting</dt> 
<dd>Set the <b>Sort.Type_then_ID</b> property in the PBF header if set to <b>Type_then_ID</b>. Other values are currently not supported. (PBF files only). Note that this only sets the header option, it does not actually sort the file! Use <b>osmium sort</b> for that.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Copy the file in.osm.pbf to out.osm.pbf setting the generator to <b>myscript</b>:</p>
<dl> 
 
<dd> <pre>osmium cat --output-header=generator=myscript -o out.osm.pbf in.osm.pbf
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li> <li><a href="https://wiki.openstreetmap.org/wiki/PBF_Format">Replication headers</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
