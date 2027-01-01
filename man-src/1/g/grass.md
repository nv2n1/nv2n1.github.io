---
title: "grass(1)"
name: "grass"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grass/"
description: "grass [-h | -help | --help] [-v | --version] | [-c | -c geofile | -c EPSG:code[:datum_trans]] | -e | -f | [--text | --gtext | --gui] | --config | [--tmp-project | --tmp-mapset] [[[<GISDBASE>/]<PROJECT>/] <MAPSET>]..."
---

<p>grass [-h | -help | --help] [-v | --version] | [-c | -c geofile | -c EPSG:code[:datum_trans]] | -e | -f | [--text | --gtext | --gui] | --config | [--tmp-project | --tmp-mapset] [[[&lt;GISDBASE&gt;/]&lt;PROJECT&gt;/] &lt;MAPSET&gt;] [--exec EXECUTABLE]</p><h3>Flags:</h3><dl> 
<dt><b>-h</b> | <b>-help</b> | <b>--help</b> </dt> 
<dd>Prints a brief usage message and exits</dd> 
<dt><b>-v</b> | <b>--version</b> </dt> 
<dd>Prints the version of GRASS and exits</dd> 
<dt><b>-c XY</b> </dt> 
<dd>Creates new GRASS project (location) without coordinate reference system in specified GISDBASE</dd> 
<dt><b>-c geofile</b> </dt> 
<dd>Creates new GRASS project in specified GISDBASE with coordinate reference system based on georeferenced file</dd> 
<dt><b>-c EPSG:code</b> </dt> 
<dd>Creates new GRASS project in specified GISDBASE with coordinate reference system defined by EPSG code</dd> 
<dt><b>-c EPSG:code:datum_trans</b> </dt> 
<dd>Creates new GRASS project in specified GISDBASE with coordinate reference system defined by EPSG code and datum transform parameters</dd> 
<dt><b>-e</b> </dt> 
<dd>Exit after creation of project or mapset. Only with <b>-c</b> flag</dd> 
<dt><b>-f</b> </dt> 
<dd>Forces removal of .gislock if exists (use with care!). Only with --text flag</dd> 
<dt><b>--text</b> </dt> 
<dd>Indicates that Text-based User Interface should be used (skip welcome screen)</dd> 
<dt><b>--gtext</b> </dt> 
<dd>Indicates that Text-based User Interface should be used (show welcome screen)</dd> 
<dt><b>--gui</b> </dt> 
<dd>Indicates that Graphical User Interface (<i>wxGUI</i>) should be used</dd> 
<dt><b>--config</b> </dt> 
<dd>Prints GRASS configuration parameters (options: arch, build, compiler, date, path, python_path, revision, svn_revision, version)</dd> 
<dt><b>--exec EXECUTABLE</b> </dt> 
<dd>Execute GRASS module or script. The provided executable will be executed in a GRASS non-interactive session.</dd> 
<dt><b>--tmp-project</b> </dt> 
<dd>Run using a temporary project which is created based on the given coordinate reference system and deleted at the end of the execution (use with the --exec flag). The active mapset will be the PERMANENT mapset.</dd> 
<dt><b>--tmp-mapset</b> </dt> 
<dd>Run using a temporary mapset which is created in the specified project and deleted at the end of the execution (use with the --exec flag).</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>GISDBASE</b> </dt> 
<dd>Initial database directory which should be a fully qualified path (e.g., /usr/local/share/grassdata)</dd> 
<dt><b>PROJECT</b> </dt> 
<dd>Initial project directory which is a subdirectory of GISDBASE (project was previously called location)</dd> 
<dt><b>MAPSET</b> </dt> 
<dd>Initial mapset directory which is a subdirectory of PROJECT <i>Note</i>: These parameters must be specified in one of the following ways: <br/> <pre>    MAPSET
    PROJECT/MAPSET
    GISDBASE/PROJECT/MAPSET
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This command is used to launch GRASS. It will parse the command line arguments and then initialize GRASS for the user. Since GRASS modules require a specific environment, this program must be called before any other GRASS module can run. The command line arguments are optional and provide the user with a method to indicate the desired user interface, as well as the desired mapset to work on.</p>
<p>The startup program will remember both the desired user interface and mapset. Thus, the next time the user runs GRASS, typing <i>grass</i> (without any options) will start GRASS with the previous settings for the user interface and mapset selected.</p>
<p>If you specify a graphical user interface (<b>--gui</b>) the <i>grass</i> program will try to verify that the system you specified exists and that you can access it successfully. If any of these checks fail then <i>grass</i> will automatically switch back to the text user interface mode.</p> <h3>Running non-interactive jobs</h3>
<p>The <b>--exec</b> flag can run an executable on path, GRASS module, or a script. All are executed as a subprocess and any additional arguments are passed to it. A script needs to be specified by full or relative path and on unix-likes systems, the script file must have its executable bit set. Calling the interpreter (e.g., python) and providing the script as a parameter is possible, too. When it is finished GRASS will automatically exit using the return code given by the subprocess. Although the execution itself is non-interactive (no GUI or shell), the subprocess itself can be interactive if that is what the user requires.</p> <h3>Config flag</h3>
<p>The flag <b>--config option</b> prints GRASS configuration and version parameters, with the options:</p> <ul> <li><b>arch</b>: system architecture (e.g., x86_64-pc-linux-gnu)</li> <li><b>build</b>: (e.g., ./configure --with-cxx --enable-largefile --with-proj [...])</li> <li><b>compiler</b>: (e.g., gcc)</li> <li><b>date</b>: (e.g., 2024-04-10T11:44:54+00:00)</li> <li><b>path</b>: (e.g., /usr/lib64/grass)</li> <li><b>python_path</b>: (e.g., /usr/lib64/grass/etc/python)</li> <li><b>revision</b>: (e.g., 745ee7ec9)</li> <li><b>svn_revision</b>: (e.g., 062bffc8)</li> <li><b>version</b>: (e.g., 8.4.0)</li>
</ul> <h2>SAMPLE DATA</h2>
<p>The GRASS project provides several free sample geospatial datasets as ready-to-use projects. They are available to download at https://grass.osgeo.org/download/sample-data/. The &quot;North Carolina data set&quot; is a modern package of geospatial data from North Carolina (USA), and it includes raster, vector, LiDAR and satellite data. This is the most extensively used data set in the documentation and the examples throughout the user manual pages are based upon it.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>A number of environment variables are available at GRASS startup to assist with automation and customization. Most users will not need to bother with these.</p>
<p>In addition to these shell environment variables GRASS maintains a number of GIS environment variables in the $HOME/.grass8/rc file. User changes to this file will be read during the next startup of GRASS. If this file becomes corrupted the user may edit it by hand or remove it to start afresh. See the list of <i>implemented GRASS variables</i> for more information. The rest of this help page will only consider shell environment variables.</p>
<p>Note that you will need to set these variables using the appropriate method required for the UNIX shell that you use (e.g. in a Bash shell you must export the variables for them to propagate).</p> <h3>User Interface Environment Variable</h3>
<p>The <i>grass</i> program will check for the existence of an environment variable called GRASS_GUI which indicates the type of user interface for GRASS to use. If this variable is not set when <i>grass</i> is run, then it will be created and then saved in the $HOME/.grass8/rc file for the next time GRASS is run. It can be set to text, gtext or gui.</p>
<p>There is an order of precedence in the way <i>grass</i> determines the user interface to use. The following is the hierarchy from highest precedence to lowest.</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Command line argument</dd> 
<dt><b>2</b></dt> 
<dd>Environment variable GRASS_GUI</dd> 
<dt><b>3</b></dt> 
<dd>Value set in $HOME/.grass8/rc (GUI)</dd> 
<dt><b>4</b></dt> 
<dd>Default value - gui</dd>
</dl> <h3>Python Environment Variables</h3>
<p>If you choose to use <i>wxGUI</i> interface, then the GRASS_PYTHON environment variable can be used to override your system default python command.</p>
<p>Suppose for example your system has Python 3.6 installed and you install a personal version of the Python 3.8 binaries under $HOME/bin. You can use the above variables to have GRASS use the Python 3.8 binaries instead. <br/>
</p>
<pre>   GRASS_PYTHON=python3.8
</pre> <h3>Addon Path to Extra User Scripts</h3>
<p>This environment variable allows the user to extend the GRASS program search paths to include locally developed/installed GRASS modules or user scripts. <br/>
</p>
<pre>   GRASS_ADDON_PATH=/usr/mytools
   GRASS_ADDON_PATH=/usr/mytools:/usr/local/othertools
</pre>
<p>In this example above path(s) would be added to the standard GRASS path environment.</p> <h3>Addon Base for Extra Local GRASS Addon Modules</h3>
<p>This environment variable allows the user to extend the GRASS program search paths to include locally installed (see <i>g.extension</i> for details) GRASS Addon modules which are not distributed with the standard GRASS release. <br/>
</p>
<pre>   GRASS_ADDON_BASE=/usr/grass-addons
</pre>
<p>In this example above path would be added to the standard GRASS path environment.</p>
<p>If not defined by user, this variable is set by GRASS startup program to $HOME/.grass8/addons on GNU/Linux and %APPDATA%\Roaming\GRASS8\addons on MS Windows.</p> <h3>HTML Browser Variable</h3>
<p>The GRASS_HTML_BROWSER environment variable allows the user to set the HTML web browser to use for displaying help pages.</p> <h2>EXAMPLES</h2>
<p>The following are some examples of how you could start GRASS</p>
<dl> 
<dt><b>grass</b> </dt> 
<dd>Start GRASS using the default user interface. The user will be prompted to choose the appropriate project and mapset.</dd> 
<dt><b>grass --gui</b> </dt> 
<dd>Start GRASS using the graphical user interface. The user will be prompted to choose the appropriate project and mapset.</dd> 
<dt><b>grass --text</b> </dt> 
<dd>Start GRASS using the text-based user interface. Appropriate project and mapset must be set by environmental variables (see examples below) otherwise taken from the last GRASS session.</dd> 
<dt><b>grass --gtext</b> </dt> 
<dd>Start GRASS using the text-based user interface. The user will be prompted to choose the appropriate project and mapset.</dd> 
<dt><b>grass $HOME/grassdata/spearfish70/user1</b> </dt> 
<dd>Start GRASS using the default user interface and automatically launch into the given mapset, bypassing the mapset selection menu.</dd> 
<dt><b>grass --gui -</b> </dt> 
<dd>Start GRASS using the graphical user interface and try to obtain the project and mapset from environment variables.</dd> 
<dt><b>grass -c EPSG:4326 $HOME/grassdata/myproject</b> </dt> 
<dd>Creates a new GRASS project with EPSG code 4326 (latitude-longitude, WGS84) in the specified GISDBASE</dd> 
<dt><b>grass -c EPSG:5514:3 $HOME/grassdata/myproject</b> </dt> 
<dd>Creates a new GRASS project with EPSG code 5514 (S-JTSK / Krovak East North - SJTSK) with datum transformation parameters used in Czech Republic in the specified GISDBASE</dd> 
<dt><b>grass -c XY $HOME/grassdata/gnomonic --exec g.proj -c proj4=’+proj=gnom +lat_0=90 +lon_0=-50’</b> </dt> 
<dd>Creates a new GRASS project from PROJ definition string (here: gnomonic) in the specified GISDBASE</dd> 
<dt><b>grass -c myvector.shp $HOME/grassdata/myproject</b> </dt> 
<dd>Creates a new GRASS project based on georeferenced Shapefile</dd> 
<dt><b>grass -c myraster.tif $HOME/grassdata/myproject</b> </dt> 
<dd>Creates a new GRASS project based on georeferenced GeoTIFF file</dd>
</dl> <h3>Batch jobs with the exec interface</h3>
<p>Creating a new project based on a geodata file’s projection (<b>-c</b>) and exit (<b>-e</b>) immediately: <br/>
</p>
<pre>grass -c elevation.tiff -e /path/to/grassdata/test1/
</pre>
<p>Linking external raster data to PERMANENT Mapset: <br/>
</p>
<pre>grass /path/to/grassdata/test1/PERMANENT/ --exec r.external input=basins.tiff output=basins
grass /path/to/grassdata/test1/PERMANENT/ --exec r.external input=elevation.tiff output=elevation
</pre>
<p>Get statistics for one raster map: <br/>
</p>
<pre>grass /path/to/grassdata/test1/PERMANENT/ --exec r.univar map=elevation
</pre>
<p>Compare the rasters visually: <br/>
</p>
<pre>grass /path/to/grassdata/test1/PERMANENT/ --exec g.gui.mapswipe first=elevation second=basins
</pre> <h3>Execution of shell and Python scripts instead of single commands</h3>
<p>A sequence of commands can be bundled in a script and executed using the exec interface.</p>
<p><b>Shell script example:</b> the command to execute a shell script might be: <br/>
</p>
<pre>grass /path/to/grassdata/test1/PERMANENT/ --exec sh test.sh
</pre><p>A very simple bash script (&quot;test.sh&quot;) may look like this:
</p><pre>#!/bin/bash
g.region -p
g.list type=raster
r.info elevation
</pre>
<p><b>Python script example:</b> the command to execute a Python script might be: <br/>
</p>
<pre>grass /path/to/grassdata/test1/PERMANENT/ --exec python test.py
</pre><p>A very simple Python script (&quot;test.py&quot;) may look like this:
</p><pre>#!/usr/bin/env python3
# import GRASS Python bindings (see also pygrass)
import grass.script as gs
gs.message(’Current GRASS environment:’)
print(gs.gisenv())
gs.message(’Available raster maps:’)
for raster in gs.list_strings(type=’raster’):
    print(raster)
gs.message(’Available vector maps:’)
for vector in gs.list_strings(type=’vector’):
    print(vector)
</pre> <h3>Using temporary project</h3>
<p>Creating a new temporary project based on a georeferenced file’s coordinate reference system (CRS) and simultaneously starting computation in a shell script: <br/>
</p>
<pre>grass --tmp-project elevation.tiff --exec test.sh
</pre>
<p>The same, but using an EPSG code and a Python script: <br/>
</p>
<pre>grass --tmp-project EPSG:3358 --exec test.py
</pre>
<p>Finally, for special cases, we can create an XY project without any CRS: <br/>
</p>
<pre>grass --tmp-project XY --exec test.py
</pre>
<p>Temporary project is automatically deleted after computation, so the script is expected to export, link or otherwise preserve the output data before ending.</p>
<p>A single command can be also executed, e.g. to examine properties of the temporary project: <br/>
</p>
<pre>grass --tmp-project EPSG:3358 --exec g.proj -p
</pre><p>A temporary XY project with single command is useful, e.g. to show help text of a module:
</p><pre>grass --tmp-project XY --exec r.neighbors --help
</pre> <h3>Using temporary mapset</h3>
<p>A single command can be executed, e.g., to examine properties of a project (here using the NC SPM sample dataset): <br/>
</p>
<pre>grass --tmp-mapset /path/to/grassdata/nc_spm_08/ --exec g.proj -p
</pre>
<p>Computation in a Python script can be executed in the same way: <br/>
</p>
<pre>grass --tmp-mapset /path/to/grassdata/nc_spm_08/ --exec processing.py
</pre>
<p>Additional parameters are just passed to the script, so we can run the script with different sets of parameters (here 5, 8 and 3, 9) in different temporary mapsets which is good for parallel processing. <br/>
</p>
<pre>grass --tmp-mapset /path/to/grassdata/nc_spm_08/ --exec processing.py 5 8
grass --tmp-mapset /path/to/grassdata/nc_spm_08/ --exec processing.py 3 9
</pre>
<p>The same applies to Bash scripts (and other scripts supported on you platform): <br/>
</p>
<pre>grass --tmp-mapset /path/to/grassdata/nc_spm_08/ --exec processing.sh 5 8
</pre>
<p>The temporary mapset is automatically deleted after computation, so the script is expected to export, link or otherwise preserve the output data before ending.</p> <h3>Troubleshooting</h3>
<p>Importantly, to avoid an &quot;[Errno 8] Exec format error&quot; there must be a shebang line at the top of the script (like #!/bin/sh, #!/bin/bash, or #!/usr/bin/env python3) indicating which interpreter to be used for the script. The script file must have its executable bit set.</p> <h2>CAVEAT</h2>
<p>If you start GRASS using the <i>wxGUI</i> interface you must have a python command in your $PATH variable. That is, the command must be named python and not something like python3.6. Rarely some Python installations do not create a python command. In these cases you can override python by GRASS_PYTHON environmental variable.</p>
<p>Furthermore, if you have more than one version of Python installed, make sure that the version you want to use with GRASS is set by GRASS_PYTHON environmental variable.</p> <h2>SEE ALSO</h2>
<p>List of GRASS environment variables</p>
<p>GRASS Web site <br/> GRASS User Wiki <br/> GRASS Bug Tracker <br/> GRASS 8 Programmer’s Manual</p> <h2>AUTHORS (of this page)</h2>
<p>Justin Hickey <br/> Markus Neteler <br/> Hamish Bowman <br/> Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: GRASS startup program source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:53:42 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
