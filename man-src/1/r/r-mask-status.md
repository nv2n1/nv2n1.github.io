---
title: "r.mask.status(1)"
name: "r-mask-status"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-mask-status/"
description: "r.mask.status – Reports presence or absence of a raster mask Provides information about the presence of a 2D raster mask as text output or return code"
---

<p><i></i><b>r.mask.status</b> - Reports presence or absence of a raster mask <br/> Provides information about the presence of a 2D raster mask as text output or return code</p> <h2>KEYWORDS</h2>
<p>raster, mask, reclassification</p> <h2>SYNOPSIS</h2>
<p>r.mask.status r.mask.status --help r.mask.status [-t] [format=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Return code 0 when mask present, 1 otherwise <br/> Behave like the test utility, 0 for true, 1 for false, no output</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>format</b>=<i>string</i></dt> 
<dd>Format for reporting <br/> Options: <i>plain, json, shell, yaml</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation) <br/> <b>shell</b>: Shell script style output <br/> <b>yaml</b>: YAML (human-friendly data serialization language)</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>r.mask.status</i> reports information about the 2D raster mask and its status. The tool reports whether the mask is present or not. For both active and inactive mask, the tool reports a full name of the raster (name including the mapset) which represents or would represent the mask. It can also report full name of the underlying raster if the mask is reclassified from another raster. The tool can be used to check if the mask is currently set (present boolean in JSON), what is raster name used to represent the mask (name string in JSON), and whether the raster is reclassifed from another (is_reclass_of string or null in JSON). YAML and shell script style outputs are following the JSON output if possible. The plain text format outputs multi-line human-readable information in natural language.</p>
<p>With the <b>-t</b> flag, no output is printed, instead a return code is used to indicate presence or absence. The convention is the same same the POSIX <i>test</i> utility, so <i>r.mask.status</i> returns 0 when the mask is present and 1 otherwise.</p> <h2>EXAMPLES</h2> <h3>Generate JSON output</h3>
<p>To generate JSON output in Bash, use the <b>format</b> option: <br/>
</p>
<pre>r.mask.status format=json
</pre>
<p>In Python, use: <br/>
</p>
<pre>import grass.script as gs
gs.parse_command(&quot;r.mask.status&quot;, format=&quot;json&quot;)
</pre>
<p>This returns a dictionary with keys present, full_name, and is_reclass_of.</p> <h3>Use as the test utility</h3>
<p>The POSIX <i>test</i> utility uses return code 0 to indicate presence and 1 to indicate absence of a file, so testing existence of a file with test -f gives return code 0 when the file exists. <i>r.mask.status</i> can be used in the same with the <b>-t</b> flag: <br/>
</p>
<pre>r.mask.status -t
</pre>
<p>In a Bash script: <br/>
</p>
<pre># Bash
if r.mask.status -t; then
    echo &quot;Masking is active&quot;
else
    echo &quot;Masking is not active&quot;
fi
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.mask,</i> <i>g.region</i> <i></i></p> <h2>AUTHORS</h2>
<p>Vaclav Petras, NC State University, Center for Geospatial Analytics</p> <h2>SOURCE CODE</h2>
<p>Available at: r.mask.status source code (history)</p>
<p>Latest change: Thursday Oct 02 14:39:13 2025 in commit: 1850489bf42c72d8dcfe2e4db1738441b4a7dc43</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
