---
title: "r.profile(1)"
name: "r-profile"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-profile/"
description: "r.profile – Outputs the raster map layer values lying on user-defined line(s)."
---

<p><i></i><b>r.profile</b> - Outputs the raster map layer values lying on user-defined line(s).</p> <h2>KEYWORDS</h2>
<p>raster, profile, transect</p> <h2>SYNOPSIS</h2>
<p>r.profile r.profile --help r.profile [-gc] input=name [output=name] [coordinates=east,north[,east,north,...]] [file=name] [resolution=float] [null_value=string] [units=string] format=name [color_format=name] [separator=character] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-g</b></dt> 
<dd>Output easting and northing in first two columns of four column output</dd> 
<dt><b>-c</b></dt> 
<dd>Output color values for each profile point (format controlled by color_format option; default is ’triplet’ for plain output, ’hex’ for JSON)</dd> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name of file for output (use output=- for stdout) <br/> Default: <i>-</i></dd> 
<dt><b>coordinates</b>=<i>east,north[,</i><i>east,north</i>,...]</dt> 
<dd>Profile coordinate pairs</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Name of input file containing coordinate pairs <br/> Use instead of the ’coordinates’ option. &quot;-&quot; reads from stdin.</dd> 
<dt><b>resolution</b>=<i>float</i></dt> 
<dd>Resolution along profile (default = current region resolution)</dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>String representing NULL value <br/> Default: <i>*</i></dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Units <br/> If units are not specified, current project units are used. Meters are used by default in geographic (latlon) projects. <br/> Options: <i>meters, kilometers, feet, miles</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd> 
<dt><b>color_format</b>=<i>name</i></dt> 
<dd>Color format <br/> Color format for output values. <br/> Options: <i>rgb, hex, hsv, triplet</i> <br/> <b>rgb</b>: output color in RGB format <br/> <b>hex</b>: output color in HEX format <br/> <b>hsv</b>: output color in HSV format (experimental) <br/> <b>triplet</b>: output color in colon-separated RGB format</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>comma</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>This program outputs two or four column (with <b>-g</b>) data to stdout or an ASCII file. The default two column output consists of cumulative profile length and raster value. The optional four column output consists of easting, northing, cumulative profile length, and raster value. Profile end or &quot;turning&quot; points can be set manually with the <b>coordinates</b> argument. The profile resolution, or distance between profile points, is obtained from the current region resolution, or can be manually set with the <b>resolution</b> argument.</p>
<p>The <b>coordinates</b> parameter can be set to comma separated geographic coordinates for profile line endpoints. Alternatively the coordinate pairs can be piped from the text file specified by <b>file</b> option, or if set to &quot;-&quot;, from stdin. In these cases the coordinate pairs should be given one comma separated pair per line.</p>
<p>The <b>resolution</b> parameter sets the distance between each profile point (resolution). The resolution must be provided in GRASS database units (i.e. decimal degrees for Lat Long databases and meters for UTM). By default <i>r.profile</i> uses the resolution of the current GRASS region.</p>
<p>The <b>null</b> parameter can optionally be set to change the character string representing null values.</p> <h2>OUTPUT FORMAT</h2>
<p>The multi column output from <i>r.profile</i> is intended for easy use in other programs. The output can be piped (|) directly into other programs or saved to a file for later use. Output with geographic coordinates (<i>-g</i>) is compatible with <i>v.in.ascii</i> and can be piped directly into this program. <br/>
</p>
<pre>r.profile -g input=elevation coordinates=... | v.in.ascii output=elevation_profile separator=space
</pre>
<p>The 2 column output is compatible with most plotting programs.</p>
<p>The optional RGB output provides the associated GRASS colour value for each profile point.</p>
<p>Option <b>units</b> enables to set units of the profile length output. If the units are not specified, current coordinate reference system’s units will be used. In case of geographic CRS (latitude/longitude), meters are used as default unit. Finally, the output from <i>r.info</i> can be output in JSON by passing the <b>format=json</b> option.</p> <h2>NOTES</h2>
<p>The profile resolution is measured exactly from the supplied end or &quot;turning&quot; point along the profile. The end of a profile segment will be an exact multiple of the profile resolution and will therefore not always match the end point coordinates entered for the segmanet.</p>
<p>To extract the numbers in scripts, following parameters can be used: <br/>
</p>
<pre>r.profile input=dgm12.5 coordinates=3570631,5763556 2&gt;/dev/null
</pre><p>This filters out everything except the numbers.</p><h2>EXAMPLES</h2> <h3>Extraction of values along profile defined by coordinates (variant 1)</h3>
<p>Extract a profile with coordinates (waypoints) provided on the command line (North Carolina data set): <br/>
</p>
<pre>g.region raster=elevation -p
r.profile -g input=elevation output=profile_points.csv \
          coordinates=641712,226095,641546,224138,641546,222048,641049,221186
</pre>
<p>This will extract a profile along the track defined by the three coordinate pairs. The output file &quot;profile_points.csv&quot; contains east,north,distance,value (here: elevation).</p> <h3>Extraction of values along profile defined by coordinates (variant 2)</h3>
<p>Coordinate pairs can also be &quot;piped&quot; into <i>r.profile</i> (variant 2a): <br/>
</p>
<pre>r.profile elevation resolution=1000 file=- &lt;&lt; EOF
641712,226095
641546,224138
641546,222048
641049,221186
EOF
</pre>
<p>Coordinate pairs can also be &quot;piped&quot; into <i>r.profile</i> (variant 2b): <br/>
</p>
<pre>echo &quot;641712,226095
641546,224138
641546,222048
641049,221186&quot; &gt; coors.txt
cat coors.txt | r.profile elevation resolution=1000 file=-
</pre>
<p>The output is printed into the terminal (unless the <i>output</i> parameter is used) and looks as follows: <br/>
</p>
<pre>Using resolution: 1000 [meters]
Output columns:
Along track dist. [meters], Elevation
Approx. transect length: 1964.027749 [meters]
 0.000000 84.661507
 1000.000000 98.179062
Approx. transect length: 2090.000000 [meters]
 1964.027749 83.638138
 2964.027749 89.141029
 3964.027749 78.497757
Approx. transect length: 995.014070 [meters]
 4054.027749 73.988029
</pre> <h3>JSON Output</h3>
<pre>r.profile -g input=elevation coordinates=641712,226095,641546,224138,641546,222048,641049,221186 -c format=json resolution=1000
</pre>
<p>The output looks as follows: <br/>
</p>
<pre>[
    {
        &quot;easting&quot;: 641712,
        &quot;northing&quot;: 226095,
        &quot;distance&quot;: 0,
        &quot;elevation&quot;: 84.661506652832031,
        &quot;red&quot;: 113,
        &quot;green&quot;: 255,
        &quot;blue&quot;: 0
    },
    {
        &quot;easting&quot;: 641627.47980925441,
        &quot;northing&quot;: 225098.57823319823,
        &quot;distance&quot;: 1000.0000000000125,
        &quot;elevation&quot;: 98.179061889648438,
        &quot;red&quot;: 255,
        &quot;green&quot;: 241,
        &quot;blue&quot;: 0
    },
    {
        &quot;easting&quot;: 641546,
        &quot;northing&quot;: 224138,
        &quot;distance&quot;: 1964.0277492948007,
        &quot;elevation&quot;: 83.638137817382812,
        &quot;red&quot;: 100,
        &quot;green&quot;: 255,
        &quot;blue&quot;: 0
    },
    {
        &quot;easting&quot;: 641546,
        &quot;northing&quot;: 223138,
        &quot;distance&quot;: 2964.0277492948007,
        &quot;elevation&quot;: 89.141029357910156,
        &quot;red&quot;: 169,
        &quot;green&quot;: 255,
        &quot;blue&quot;: 0
    },
    {
        &quot;easting&quot;: 641546,
        &quot;northing&quot;: 222138,
        &quot;distance&quot;: 3964.0277492948007,
        &quot;elevation&quot;: 78.497756958007812,
        &quot;red&quot;: 35,
        &quot;green&quot;: 255,
        &quot;blue&quot;: 0
    },
    {
        &quot;easting&quot;: 641546,
        &quot;northing&quot;: 222048,
        &quot;distance&quot;: 4054.0277492948007,
        &quot;elevation&quot;: 73.988029479980469,
        &quot;red&quot;: 0,
        &quot;green&quot;: 249,
        &quot;blue&quot;: 17
    }
]
</pre> <h3>Using JSON output with Python for plotting data</h3>
<p>The JSON output makes for ease of integration with popular python data science libraries. For instance, here is an example of creating a scatterplot of distance vs elevation with color coding. <br/>
</p>
<pre>import grass.script as gs
import pandas as pd
import matplotlib.pyplot as plt
# Run r.profile command
elevation = gs.read_command(
    &quot;r.profile&quot;,
    input=&quot;elevation&quot;,
    coordinates=&quot;641712,226095,641546,224138,641546,222048,641049,221186&quot;,
    format=&quot;json&quot;,
    flags=&quot;gc&quot;
)
# Load the JSON data into a dataframe
df = pd.read_json(elevation)
# Convert the RGB color values to hex format for matplotlib
df[&quot;color&quot;] = df.apply(lambda x: &quot;#{:02x}{:02x}{:02x}&quot;.format(int(x[&quot;red&quot;]), int(x[&quot;green&quot;]), int(x[&quot;blue&quot;])), axis=1)
# Create the scatter plot
plt.figure(figsize=(10, 6))
plt.scatter(df[’distance’], df[’elevation’], c=df[’color’], marker=’o’)
plt.title(’Profile of Distance vs. Elevation with Color Coding’)
plt.xlabel(’Distance (meters)’)
plt.ylabel(’Elevation’)
plt.grid(True)
plt.show()
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.in.ascii,</i> <i>r.what,</i> <i>r.transect,</i> <i>wxGUI profile tool</i> <i></i></p> <h2>AUTHOR</h2>
<p>Bob Covill</p> <h2>SOURCE CODE</h2>
<p>Available at: r.profile source code (history)</p>
<p>Latest change: Thursday Oct 02 14:39:13 2025 in commit: 1850489bf42c72d8dcfe2e4db1738441b4a7dc43</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
