---
title: "projsync(1)"
name: "projsync"
section: "1"
letter: "p"
url: "/docs/linux/man/1-projsync/"
description: "projsync – Downloading tool of resource files"
---

<p>projsync – Downloading tool of resource files</p> <h2>SYNOPSIS</h2>
<pre><code>projsync
[--endpoint URL]
[--local-geojson-file FILENAME]
([--user-writable-directory] | [--system-directory] | [--target-dir DIRNAME])
[--bbox west_long,south_lat,east_long,north_lat]
[--spatial-test contains|intersects]
[--source-id ID] [--area-of-use NAME]
[--file NAME]
[--all] [--exclude-world-coverage]
[--quiet | --verbose] [--dry-run] [--list-files]
[--no-version-filtering]</code></pre><h2>DESCRIPTION</h2>
<p>projsync is a program that downloads remote resource files into a local directory. This is an alternative to downloading a proj-data-X.Y.Z archive file, or using the on-demand networking capabilities of PROJ.</p>
<p>The following control parameters can appear in any order:</p> <dl> 
<dt><b>--endpoint URL</b></dt> 
<dd>Defines the URL where to download the master <b>files.geojson</b> file and then the resource files. Defaults to the value set in proj.ini</dd>
</dl><dl> 
<dt><b>--local-geojson-file FILENAME</b></dt> 
<dd>Defines the filename for the master GeoJSON files that references resources. Defaults to <b>${endpoint}/files.geojson</b></dd>
</dl><dl> 
<dt><b>--user-writable-directory</b></dt> 
<dd>Specifies that resource files must be downloaded in the user writable directory. This is the default.</dd>
</dl><dl> 
<dt><b>--system-directory</b></dt> 
<dd>Specifies that resource files must be downloaded in the ${installation_prefix}/share/proj directory. The user launching projsync should make sure it has writing rights in that directory.</dd>
</dl><dl> 
<dt><b>--target-dir DIRNAME</b></dt> 
<dd>Directory into which resource files must be downloaded.</dd>
</dl><dl> 
<dt><b>--bbox west_long,south_lat,east_long,north_lat</b></dt> 
<dd>Specify an area of interest to restrict the resources to download. The area of interest is specified as a bounding box with geographic coordinates, expressed in degrees in a unspecified geographic CRS. <i>west_long</i> and <i>east_long</i> should be in the [-180,180] range, and <i>south_lat</i> and <i>north_lat</i> in the [-90,90]. <i>west_long</i> is generally lower than <i>east_long</i>, except in the case where the area of interest crosses the antimeridian.</dd>
</dl><dl> 
<dt><b>--spatial-test contains|intersects</b></dt> 
<dd>Specify how the extent of the resource files are compared to the area of use specified explicitly with <b>--bbox</b>. By default, any resource files whose extent intersects the value specified by <b>--bbox</b> will be selected. If using the <b>contains</b> strategy, only resource files whose extent is contained in the value specified by <b>--bbox</b> will be selected.</dd>
</dl><dl> 
<dt><b>--source-id ID</b></dt> 
<dd>Restrict resource files to be downloaded to those whose source_id property contains the ID value. Specifying <b>?</b> as ID will list all possible values.</dd>
</dl><dl> 
<dt><b>--area-of-use NAME</b></dt> 
<dd>Restrict resource files to be downloaded to those whose area_of_use property contains the NAME value. Specifying <b>?</b> as NAME will list all possible values.</dd>
</dl><dl> 
<dt><b>--file NAME</b></dt> 
<dd>Restrict resource files to be downloaded to those whose name property contains the NAME value. Specifying <b>?</b> as NAME will list all possible values.</dd>
</dl><dl> 
<dt><b>--all</b></dt> 
<dd>Ask to download all files.</dd>
</dl><dl> 
<dt><b>--exclude-world-coverage</b></dt> 
<dd>Exclude files which have world coverage.</dd>
</dl><dl> 
<dt><b>-q / --quiet</b></dt> 
<dd>Quiet mode</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Added in version 8.1.  <p>Verbose mode (more than default)</p> </dd>
</dl><dl> 
<dt><b>--dry-run</b></dt> 
<dd>Simulate the behavior of the tool without downloading resource files.</dd>
</dl><dl> 
<dt><b>--list-files</b></dt> 
<dd>List file names, with the source_id and area_of_use properties.</dd>
</dl><dl> 
<dt><b>--no-version-filtering</b></dt> 
<dd>Added in version 8.1.  <p>By default, projsync only downloads files that are compatible of the PROJ_DATA.VERSION metadata of <b>proj.db</b>, taking into account the <b>version_added</b> and <b>version_removed</b> properties of entries in <b>files.geojson</b>. When specifying this switch, all files referenced in <b>files.geojson</b> will be candidate (combined with other filters).</p> </dd>
</dl><p>At least one of <b>--list-files</b>, <b>--file</b>, <b>--source-id</b>, <b>--area-of-use</b>, <b>--bbox</b> or <b>--all</b> must be specified.</p>
<p>Options <b>--file</b>, <b>--source-id</b>, <b>--area-of-use</b> and <b>--bbox</b> are combined with a AND logic.</p> <h2>EXAMPLES</h2> <dl> 
<dt>1.</dt> 
<dd>Download all resource files</dd>
</dl>
<pre>projsync --all
</pre>
<dl> 
<dt>2.</dt> 
<dd>Download resource files covering specified point and attributed to an agency</dd>
</dl>
<pre>projsync --source-id fr_ign --bbox 2,49,2,49
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cs2cs/">cs2cs</a>(1)</b>, <b>cct(1)</b>, <b><a href="/docs/linux/man/1-geod/">geod</a>(1)</b>, <b>gie(1)</b>, <b><a href="/docs/linux/man/1-proj/">proj</a>(1)</b>, <b>projinfo(1)</b></p> <h2>BUGS</h2>
<p>A list of known bugs can be found at &lt;https://github.com/OSGeo/PROJ/issues&gt; where new bug reports can be submitted to. Bugs specific to resource files should be submitted to &lt;https://github.com/OSGeo/PROJ-data/issues&gt;</p> <h2>HOME PAGE</h2>
<p>&lt;https://proj.org/&gt;</p> <h2>Author</h2>
<p>Even Rouault</p> <h2>Copyright</h2>
<p>1983-2026, PROJ contributors</p>
