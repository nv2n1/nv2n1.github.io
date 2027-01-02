---
title: "hdp(1)"
name: "hdp"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdp/"
description: "hdp – display general information about the contents of an HDF file"
---

<p>hdp – display general information about the contents of an HDF file</p> <h2>SYNOPSIS</h2>
<pre><code>hdp [-H command] hdf-file</code></pre><h2>DESCRIPTION</h2>
<p><b>hdp</b> provides quick and general information about all objects in the specified HDF file. It can list the contents of HDF files at various levels with different details. It can also dump the data of one or more specific objects in the file.</p>
<p>Like <b>hdfed</b>, <b>hdp</b> provides a set of commands that allow the user to determine what kind of information is to be displayed. The commands are documented in <i>/usr/share/doc/libhdf4g/html-userguide/Utils14.html</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-H</b> [<i>command</i>]</dt> 
<dd>Display usage information about the specified command. If no command is listed, information about all commands is displayed.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>list</b></dt> 
<dd>Displays the contents of the HDF files in the specified format.</dd> 
<dt><b>dumpsds</b></dt> 
<dd>Displays the contents of the SDSs in the listed files.</dd> 
<dt><b>dumpvd</b></dt> 
<dd>Displays the contents of the vdata objects in the listed files.</dd> 
<dt><b>dumpvg</b></dt> 
<dd>Displays the contents of the vgroup objects in the listed files.</dd> 
<dt><b>dumprig</b></dt> 
<dd>Displays the contents of the RIGs in the listed files.</dd>
</dl> <h2>COMMAND DETAILS</h2>
<p><b>list</b> displays the contents of the HDF files in the specified format. As with the 'info' command, the listing for special elements will contain a special tag value (for DFTAG_VS it's 18347) and the text &quot;Unknown Tag&quot;. The <b>list</b> command has the following syntax:</p>
<p><b>list</b> [<b>-s</b>|<b>-l</b>|<b>-d</b>] [<b>-n</b>|<b>-c</b>|<b>-a</b>] [<b>-g</b>|<b>-t</b> <i>number-or-name</i>] [<b>-ot</b>|<b>-of</b>|<b>-og</b>|<b>-on</b>] message</p>
<p>The <b>list</b> command accepts these options:</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>Short format.</dd> 
<dt><b>-l</b></dt> 
<dd>Long format.</dd> 
<dt><b>-d</b></dt> 
<dd>Debug format.</dd> 
<dt><b>-n</b></dt> 
<dd>Display the object name.</dd> 
<dt><b>-c</b></dt> 
<dd>Display the object class.</dd> 
<dt><b>-a</b></dt> 
<dd>Display the object description.</dd> 
<dt><b>-g</b></dt> 
<dd>Display groups only.</dd> 
<dt><b>-t</b><i> number-or-name</i></dt> 
<dd>Display objects with the specified tag number or name.</dd> 
<dt><b>-ot</b></dt> 
<dd>Sort by tag.</dd> 
<dt><b>-of</b></dt> 
<dd>Sort by position in the data descriptor list.</dd> 
<dt><b>-og</b></dt> 
<dd>Sort by group.</dd> 
<dt><b>-on</b></dt> 
<dd>Sort by name.</dd>
</dl>
<p><b>dumpsds</b> displays SDS information in the specified format. The <b>dumpsds</b> command has the following syntax:</p>
<p><b>dumpsds</b> [<b>-i</b> <i>index</i> | <b>-r</b> <i>ref-list</i> | <b>-n</b> <i>name-list</i> | <b>-a</b>] [<b>-v</b>|<b>-h</b>|<b>-d</b>] [<b>-o</b> <i>filename</i> | <b>-b</b> | <b>-t</b>]</p>
<p><b>dumpsds</b> accepts these options:</p>
<dl> 
<dt><b>-i</b><i> index</i></dt> 
<dd>Dump SDSs with the specified index.</dd> 
<dt><b>-r</b><i> ref-list</i></dt> 
<dd>Dump SDSs with the specified reference numbers.</dd> 
<dt><b>-n</b><i> name-list</i></dt> 
<dd>Dump SDSs with the specified names.</dd> 
<dt><b>-a</b></dt> 
<dd>Dump all SDSs.</dd> 
<dt><b>-v</b></dt> 
<dd>Display all SDS contents including annotations.</dd> 
<dt><b>-h</b></dt> 
<dd>Display the SDS header only.</dd> 
<dt><b>-d</b></dt> 
<dd>Display the SDS data only.</dd> 
<dt><b>-o</b><i> outfile</i></dt> 
<dd>Print information to the specified file.</dd> 
<dt><b>-b</b></dt> 
<dd>Specify output file as binary.</dd> 
<dt><b>-t</b></dt> 
<dd>Specify output file as text.</dd>
</dl>
<p><b>dumpvd</b> displays vdata information in the specified format. The <b>dumpvd</b> command has this syntax:</p>
<p><b>dumpvd</b> [<b>-i</b> <i>index</i> | <b>-r</b> <i>ref-list</i> | <b>-n</b> <i>name-list</i> | <b>-c</b> <i>class</i> | [<b>-a</b>] [<b>-v</b>|<b>-h</b>|<b>-f</b>|<b>-d</b>] [<b>-o</b> <i>filename</i> | <b>-b</b> | <b>-t</b>]</p>
<p><b>dumpvd</b> accepts these options:</p>
<dl> 
<dt><b>-i</b><i> index</i></dt> 
<dd>Dump vdatas with the specified index.</dd> 
<dt><b>-r</b><i> ref-list</i></dt> 
<dd>Dump vdatas with the specified reference numbers.</dd> 
<dt><b>-c</b><i> class</i></dt> 
<dd>Dump vdatas with the specified class.</dd> 
<dt><b>-n</b><i> name-list</i></dt> 
<dd>Dump vdatas with the specified names.</dd> 
<dt><b>-a</b></dt> 
<dd>Dump all vdatas.</dd> 
<dt><b>-v</b></dt> 
<dd>Display all vdata contents including annotations.</dd> 
<dt><b>-h</b></dt> 
<dd>Display the vdata header only.</dd> 
<dt><b>-d</b></dt> 
<dd>Display the vdata data only.</dd> 
<dt><b>-f</b></dt> 
<dd>Display the vdata field data only.</dd> 
<dt><b>-o</b><i> outfile</i></dt> 
<dd>Print information to the specified file.</dd> 
<dt><b>-b</b></dt> 
<dd>Specify output file as binary.</dd> 
<dt><b>-t</b></dt> 
<dd>Specify output file as text.</dd>
</dl>
<p><b>dumpvg</b> displays vgroup information in the specified format. <b>dumpvg</b> command has this syntax:</p>
<p><b>dumpvg</b> [<b>-i</b> <i>index</i> | <b>-r</b> <i>ref-list</i> | <b>-n</b> <i>name-list</i> | <b>-c</b> <i>class</i> | [<b>-a</b>] [<b>-v</b>|<b>-h</b>|<b>-d</b>] [<b>-o</b> <i>filename</i> | <b>-b</b> | <b>-t</b>]</p>
<p><b>dumpvg</b> accepts these options:</p>
<dl> 
<dt><b>-i</b><i> index</i></dt> 
<dd>Dump vgroups with the specified index.</dd> 
<dt><b>-r</b><i> ref-list</i></dt> 
<dd>Dump vgroups with the specified reference numbers.</dd> 
<dt><b>-c</b><i> class</i></dt> 
<dd>Dump vgroups with the specified class.</dd> 
<dt><b>-n</b><i> name-list</i></dt> 
<dd>Dump vgroups with the specified names.</dd> 
<dt><b>-a</b></dt> 
<dd>Dump all vgroups.</dd> 
<dt><b>-v</b></dt> 
<dd>Display all vgroup contents including annotations.</dd> 
<dt><b>-h</b></dt> 
<dd>Display the vgroup header only.</dd> 
<dt><b>-d</b></dt> 
<dd>Display the vgroup data only.</dd> 
<dt><b>-o</b><i> outfile</i></dt> 
<dd>Print information to the specified file.</dd> 
<dt><b>-b</b></dt> 
<dd>Specify output file as binary.</dd> 
<dt><b>-t</b></dt> 
<dd>Specify output file as text.</dd>
</dl>
<p><b>dumprig</b> displays RIG information in the specified format. <b>dumprig</b> command has this syntax:</p>
<p><b>dumprig</b> [<b>-i</b> <i>index</i> | <b>-r</b> <i>ref-list</i> | <b>-m</b> &lt;8, 24&gt; | [<b>-a</b>] [<b>-v</b>|<b>-h</b>|<b>-d</b>] [<b>-o</b> <i>filename</i> | <b>-b</b> | <b>-t</b>]</p>
<p><b>dumprig</b> accepts these options:</p>
<dl> 
<dt><b>-i</b><i> index</i></dt> 
<dd>Dump RIGs with the specified index.</dd> 
<dt><b>-r</b><i> ref-list</i></dt> 
<dd>Dump RIGs with the specified reference numbers.</dd> 
<dt><b>-m</b><i> data-length</i></dt> 
<dd>Dump RIGs with the specified data length: 8- or 24-bit.</dd> 
<dt><b>-a</b></dt> 
<dd>Dump all RIGs.</dd> 
<dt><b>-v</b></dt> 
<dd>Display RIG contents including annotations.</dd> 
<dt><b>-h</b></dt> 
<dd>Display the RIG header only.</dd> 
<dt><b>-d</b></dt> 
<dd>Display the RIG data only.</dd> 
<dt><b>-o</b><i> outfile</i></dt> 
<dd>Print information to the specified file.</dd> 
<dt><b>-b</b></dt> 
<dd>Specify output file as binary.</dd> 
<dt><b>-t</b></dt> 
<dd>Specify output file as text.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hdfed</b>(1), <b>hdf</b>(5), <i>/usr/share/doc/libhdf4g/html-userguide/Utils14.html</i>.</p>
