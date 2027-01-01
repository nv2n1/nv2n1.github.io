---
title: "m.cogo(1)"
name: "m-cogo"
section: "1"
letter: "m"
url: "/docs/linux/man/1-m-cogo/"
description: "m.cogo – A simple utility for converting bearing and distance measurements to coordinates and vice versa. It assumes a cartesian coordinate system"
---

<p><i></i><b>m.cogo</b> - A simple utility for converting bearing and distance measurements to coordinates and vice versa. <br/> It assumes a cartesian coordinate system</p> <h2>KEYWORDS</h2>
<p>miscellaneous, distance, polar</p> <h2>SYNOPSIS</h2>
<p>m.cogo m.cogo --help m.cogo [-lrc] [input=name] [output=name] [coordinates=east,north] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-l</b></dt> 
<dd>Lines are labelled</dd> 
<dt><b>-r</b></dt> 
<dd>Convert from coordinates to bearing and distance</dd> 
<dt><b>-c</b></dt> 
<dd>Repeat the starting coordinate at the end to close a loop</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of input file <br/> Default: <i>-</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file <br/> Default: <i>-</i></dd> 
<dt><b>coordinates</b>=<i>east,north</i></dt> 
<dd>Starting coordinate pair <br/> Default: <i>0.0,0.0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>m.cogo</i> converts data points between bearing and distance and X,Y coordinates. Only simple bearing/distance or coordinate pairs are handled. It assumes a cartesian coordinate system.</p>
<p>Input can be entered via standard input (default) or from the file <b>input=</b><i>name</i>. Specifying the input as &quot;-&quot; also specifies standard input, and is useful for using the program in a pipeline. Output will be to standard output unless a file name other than &quot;-&quot; is specified. The input file must closely adhere to the following format, where up to a 10 character label is allowed but not required (see <b>-l</b> flag).</p>
<p><b>Example COGO input:</b> <br/>
</p>
<pre>   P23 N 23:14:12 W 340
   P24 S 04:18:56 E 230
   ...
</pre>
<p>The first column may contain a label and you must use the <b>-l</b> flag so the program knows. This is followed by a space, and then either the character ’N’ or ’S’ to indicate whether the bearing is relative to the north or south directions. After another space, the angle begins in degrees, minutes, and seconds in &quot;DDD:MM:SS.SSSS&quot; format. Generally, the angle can be of the form <i>digits + separator + digits + separator + digits [+ ’.’ + digits]</i>. A space follows the angle, and is then followed by either the ’E’ or ’W’ characters. A space separates the bearing from the distance (which should be in appropriate linear units).</p>
<p><b>Output of the above input:</b> <br/>
</p>
<pre>   -134.140211 312.420236 P23
   -116.832837 83.072345 P24
   ...
</pre>
<p>Unless specified with the <b>coord</b> option, calculations begin from (0,0).</p> <h2>NOTES</h2>
<p>For those unfamiliar with the notation for bearings: Picture yourself in the center of a circle. The first hemispere notation tell you whether you should face north or south. Then you read the angle and either turn that many degrees to the east or west, depending on the second hemisphere notation. Finally, you move &lt;distance&gt; units in that direction to get to the next station.</p>
<p><i>m.cogo</i> can be run either non-interactively or interactively. The program will be run non-interactively if the user specifies any parameter or flag. Use &quot;m.cogo -&quot;, to run the program in a pipeline. Without any flags or parameters, <i>m.cogo</i> will prompt for each value using the familiar GRASS parser interface.</p>
<p>This program is very simplistic, and will not handle deviations from the input format explained above. Currently, the program doesn’t do anything particularly useful with the output. However, it is envisioned that this program will be extended to provide the capability to generate vector and/or sites layers.</p>
<p>Lines may be closed by using the <b>-c</b> flag or snapped with <i>v.clean</i>, lines may be converted to boundaries with <i>v.type</i>, and closed boundaries may be converted to areas with <i>v.centroids</i>.</p> <h2>EXAMPLES</h2>
<pre>   m.cogo -l in=cogo.dat
</pre>
<p>Where the cogo.dat input file looks like: <br/>
</p>
<pre># Sample COGO input file -- This defines an area.
# &lt;label&gt; &lt;bearing&gt; &lt;distance&gt;
P001 S 88:44:56 W 6.7195
P002 N 33:34:15 W 2.25
P003 N 23:23:50 W 31.4024
P004 N 05:04:45 W 25.6981
P005 N 18:07:25 E 22.2439
P006 N 27:49:50 E 75.7317
P007 N 22:56:50 E 87.4482
P008 N 37:45:15 E 37.7835
P009 N 46:04:30 E 11.5854
P010 N 90:00:00 E 8.8201
P011 N 90:00:00 E 164.1128
P012 S 48:41:12 E 10.1311
P013 S 00:25:50 W 255.7652
P014 N 88:03:13 W 98.8567
P015 S 88:44:56 W 146.2713
P016 S 88:44:56 W 18.7164
</pre>
<p>Round trip: <br/>
</p>
<pre>   m.cogo -l input=cogo.dat | m.cogo -rl in=&quot;-&quot;
</pre>
<p>Import as a vector points map: <br/>
</p>
<pre>   m.cogo -l input=cogo.dat | v.in.ascii output=cogo_points x=1 y=2 separator=space
</pre>
<p>Shell script to import as a vector line map: <br/>
</p>
<pre>   m.cogo -l input=cogo.dat | tac | awk ’
       BEGIN { FS=&quot; &quot; ; R=0 }
       $1~/\d*\.\d*/ { printf(&quot; %.8f %.8f\n&quot;, $1, $2) ; ++R }
       END { printf(&quot;L %d\n&quot;, R) }’ | tac | \
       v.in.ascii -n format=standard out=cogo_line
</pre>
<p>Convert that lines map into an area: <br/>
</p>
<pre>   # Add the -c flag to the above example to close the loop:
   m.cogo -l -c input=cogo.dat | ...
       ...
   v.type input=cogo_line output=cogo_boundary from_type=line to_type=boundary
   v.centroids input=cogo_boundary output=cogo_area
</pre>
<p>If necessary, snap the boundary closed with the <i>v.clean</i> module. Use tool=snap and thresh=0.0001, or some small value.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.centroids,</i> <i>v.clean,</i> <i>wxGUI vector digitizer,</i> <i>v.in.ascii,</i> <i>v.type</i> <i></i></p> <h2>AUTHOR</h2>
<p>Eric G. Miller</p> <h2>SOURCE CODE</h2>
<p>Available at: m.cogo source code (history)</p>
<p>Latest change: Monday Feb 24 16:07:55 2025 in commit: 4ab71fd34113b347c3c86c736cd82ca0f6be1d4b</p>
<p>Main index | Miscellaneous index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
