---
title: "IfcConvert(1)"
name: "ifcconvert"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ifcconvert/"
description: "IfcConvert – converts IFC files to various formats"
---

<p>IfcConvert – converts IFC files to various formats</p>
<p>IfcOpenShell IfcConvert 0.8.0 (OCC 7.8.1) Usage: IfcConvert [options] &lt;input.ifc&gt; [&lt;output&gt;]</p><p>Converts (the geometry in) an IFC file into one of the following formats:</p> <dl> 
<dt><b>.obj</b></dt> 
<dd>WaveFront OBJ (a .mtl file is also created)</dd> 
<dt><b>.stp</b></dt> 
<dd>STEP Standard for the Exchange of Product Data</dd> 
<dt><b>.igs</b></dt> 
<dd>IGES Initial Graphics Exchange Specification</dd> 
<dt><b>.xml</b></dt> 
<dd>XML Property definitions and decomposition tree</dd> 
<dt><b>.svg</b></dt> 
<dd>SVG Scalable Vector Graphics (2D floor plan)</dd> 
<dt><b>.cityjson</b></dt> 
<dd>City JSON format for geospatial data</dd> 
<dt><b>.ttl</b></dt> 
<dd>TTL/WKT RDF Turtle with Well-Known-Text geometry</dd> 
<dt><b>.ifc</b></dt> 
<dd>IFC-SPF Industry Foundation Classes</dd>
</dl> <p>If no output filename given, &lt;input&gt;.obj will be used as the output file.</p><p>Command line options:</p>
<dl> 
<dt><b><b>-h</b> [ <b>--help</b> ]</b></dt> 
<dd>display usage information</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>display version information</dd> 
<dt><b><b>-v</b> [ <b>--verbose</b> ]</b></dt> 
<dd>more verbose log messages. Use twice (<b>-vv</b>) for debugging level.</dd> 
<dt><b><b>-q</b> [ <b>--quiet</b> ]</b></dt> 
<dd>less status and progress output</dd> 
<dt><b><b>--stderr-progress</b></b></dt> 
<dd>output progress to stderr stream</dd> 
<dt><b><b>-y</b> [ <b>--yes</b> ]</b></dt> 
<dd>answer 'yes' automatically to possible confirmation queries (e.g. overwriting an existing output file)</dd> 
<dt><b><b>--no-progress</b></b></dt> 
<dd>suppress possible progress bar type of prints that use carriage return</dd> 
<dt><b><b>--log-format</b> arg</b></dt> 
<dd>log format: plain or json</dd> 
<dt><b><b>--log-file</b> arg</b></dt> 
<dd>redirect log output to file</dd>
</dl> <p>Geometry options:</p> <dl> 
<dt><b><b>--kernel</b> arg (=opencascade)</b></dt> 
<dd>Geometry kernel to use (opencascade, cgal, cgal-simple).</dd> 
<dt><b><b>-j</b> [ <b>--threads</b> ] arg (=1)</b></dt> 
<dd>Number of parallel processing threads for geometry interpretation.</dd> 
<dt><b><b>--center-model</b></b></dt> 
<dd>Centers the elements by applying the center point of all placements as an offset.Can take several minutes on large models.</dd> 
<dt><b><b>--center-model-geometry</b></b></dt> 
<dd>Centers the elements by applying the center point of all mesh vertices as an offset.</dd> 
<dt><b><b>--model-offset</b> arg</b></dt> 
<dd>Applies an arbitrary offset of form ’x;y;z' to all placements.</dd> 
<dt><b><b>--model-rotation</b> arg</b></dt> 
<dd>Applies an arbitrary quaternion rotation of form 'x;y;z;w' to all placements.</dd> 
<dt><b><b>--include</b> arg</b></dt> 
<dd>Specifies that the instances that match a specific filtering criteria are to be included in the geometrical output:</dd>
</dl> <dl> 
<dt>1)</dt> 
<dd>’entities': the following list of types should be included. SVG output defaults to IfcSpace to be included. The entity names are handled case-insensitively.</dd> 
<dt>2)</dt> 
<dd>’layers': the instances that are assigned to presentation layers of which names match the given values should be included.</dd> 
<dt>3)</dt> 
<dd>’attribute &lt;AttributeName&gt;': products whose value for &lt;AttributeName&gt; should be included . Currently supported arguments are GlobalId, Name, Description, and Tag.</dd>
</dl>
<p>The values for 'layers' and 'arg' are handled case-sensitively (wildcards supported).<b>--include</b> and <b>--exclude</b> cannot be placed right before input file argument and only single of each argument supported for now. See also <b>--exclude</b>.</p> <dl> 
<dt><b><b>--include</b>+ arg</b></dt> 
<dd>Same as <b>--include</b> but applies filtering also to the decomposition and/or containment (IsDecomposedBy, HasOpenings, FillsVoid, ContainedInStructure) of the filtered entity, e.g. <b>--include</b>+=arg Name &quot;Level 1&quot; includes entity with name &quot;Level 1&quot; and all of its children. See <b>--include</b> for more information.</dd> 
<dt><b><b>--exclude</b> arg</b></dt> 
<dd>Specifies that the entities that match a specific filtering criteria are to be excluded in the geometrical output.See <b>--include</b> for syntax and more details. The default value is ’<b>--exclude</b>=entities IfcOpeningElement IfcSpace'.</dd> 
<dt><b><b>--exclude</b>+ arg</b></dt> 
<dd>Same as <b>--exclude</b> but applies filtering also to the decomposition and/or containment of the filtered entity. See <b>--include</b>+ for more details.</dd> 
<dt><b><b>--filter-file</b> arg</b></dt> 
<dd>Specifies a filter file that describes the used filtering criteria. Supported formats are '<b>--include</b>=arg GlobalId Spaces and tabs can be used as delimiters.Multiple filters of same type with different values can be inserted on their own lines. See <b>--include</b>, <b>--include</b>+, <b>--exclude</b>, and <b>--exclude</b>+ for more details.</dd> 
<dt><b><b>--default-material-file</b> arg</b></dt> 
<dd>Specifies a material file that describes the material object types will haveif an object does not have any specified material in the IFC file.</dd>
</dl>
