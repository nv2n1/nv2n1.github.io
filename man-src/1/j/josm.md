---

title: "josm(1)"
name: "josm"
section: "1"
letter: "j"
url: "/docs/linux/man/1-josm/"
description: "josm – Java OpenStreetMap Editor"
---

<p>josm – Java OpenStreetMap Editor</p> <h2>SYNOPSIS</h2>
<pre><code>josm</code></pre><h2>DESCRIPTION</h2>
<p><b>JOSM</b> is an editor for OpenStreetMap written in Java 8.</p>
<p><b>OpenStreetMap</b> is a project aimed squarely at creating and providing free geographic data such as street maps to anyone who wants them. It allows you to view, edit and use geographical data in a collaborative way from anywhere on earth. The project was started because most maps you think of as free actually have legal or technical restrictions on their use, holding back people from using them in creative, productive or unexpected ways.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, -?, --help</b></dt> 
<dd>Show help</dd> 
<dt><b>--geometry=&lt;width&gt;x&lt;height&gt;(+|-)x(+|-)y</b></dt> 
<dd>Standard X geometry argument</dd> 
<dt><b>[--download=]minlat,minlon,maxlat,maxlon</b></dt> 
<dd>Download the bounding box</dd> 
<dt><b>[--download=]&lt;url&gt;</b></dt> 
<dd>Download the location at the url (with lat=x&amp;lon=y&amp;zoom=z)</dd> 
<dt><b>[--download=]&lt;filename&gt;</b></dt> 
<dd>Open file (any file type that can be opened with File/Open)</dd> 
<dt><b>--downloadgps=minlat,minlon,maxlat,maxlon</b></dt> 
<dd>Download the bounding box as raw gps</dd> 
<dt><b>--selection=&lt;searchstring&gt;</b></dt> 
<dd>Select with the given search</dd> 
<dt><b>--[no-]maximize</b></dt> 
<dd>Do [not] launch in maximized mode</dd> 
<dt><b>--reset-preferences</b></dt> 
<dd>Reset the preferences to the default</dd> 
<dt><b>--load-preferences=&lt;url-to-xml&gt;</b></dt> 
<dd>Change preferences according to the XML file</dd> 
<dt><b>--set=&lt;key&gt;=&lt;value&gt;</b></dt> 
<dd>Set preference key to value</dd> 
<dt><b>--language=&lt;language&gt;</b></dt> 
<dd>Set the language</dd> 
<dt><b>--version</b></dt> 
<dd>Display the JOSM version</dd> 
<dt><b>--status-report</b></dt> 
<dd>Show status report with useful information that can be attached to bugs</dd> 
<dt><b>--debug</b></dt> 
<dd>Print debugging messages to console</dd> 
<dt><b>--offline=&lt;OSM_API|JOSM_WEBSITE|CACHE_UPDATES|CERTIFICATES|ALL&gt;</b></dt> 
<dd>Disable access to the given resource(s), separated by comma</dd>
</dl> <h2>FILES</h2>
<p>JOSM files are saved according to the XDG Base Directory Specification:</p>
<dl> 
<dt><b>$HOME/.config/JOSM</b></dt> 
<dd>Preferences</dd> 
<dt><b>$HOME/.local/share/JOSM</b></dt> 
<dd>User data</dd> 
<dt><b>$HOME/.cache/JOSM</b></dt> 
<dd>Cache</dd> 
<dt>If the directory $HOME/.josm exists, all files are stored there.</dt> 

</dl> <h2>JAVA PROPERTIES</h2>
<p>The following options can be set by using Java system properties (i.e. -Dkey=value passed to java, or specified inside JAVA_OPTS).</p>
<dl> 
<dt><b>josm.pref=&lt;path&gt;</b></dt> 
<dd>Set the JOSM preferences directory.</dd> 
<dt><b>josm.userdata=&lt;path&gt;</b></dt> 
<dd>Set the JOSM user data directory.</dd> 
<dt><b>josm.cache=&lt;path&gt;</b></dt> 
<dd>Set the JOSM cache directory.</dd> 
<dt><b>josm.home=&lt;homedir&gt;</b></dt> 
<dd>Relocate all 3 directories to homedir. Cache directory will be in &lt;homedir&gt;/cache.</dd> 
<dt><b>josm.dir.name=&lt;JOSM&gt;</b></dt> 
<dd>Change the JOSM directory name.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>JAVA_HOME</dt> 
<dd>Specify an alternate Java environment.</dd> 
<dt>JAVA_OPTS</dt> 
<dd>Specify Java options. For example, to use a HTTP proxy server with this program, set this environment variable to something like <i>JAVA_OPTS=&quot;-Dhttp.proxyHost=yourProxyURL&quot;</i> before starting josm.</dd>
</dl> <h2>AUTHOR</h2>
<p>JOSM was originally designed and coded by Immanuel Scholz, and is now maintained by the OpenStreetMap community.</p>
<p>The current JOSM maintainer is Dirk Stöcker. A lot of administration work is done by Paul Hartmann and Vincent Privat.</p>
<p>Major code contributions from (in alphabetical order):</p>
<p>Stefan Breunig David Earl Gabriel Ebner Dave Hansen Paul Hartmann Karl Guggisberg Matthias Julius Alexei Kasatkin Jiri Klement Ulf Lamping Simon Legner Raphael Mack Upliner Mikhalych Vincent Privat Frederik Ramm Dirk Stöcker</p>
<p>Many minor contributions and patches by others; see SVN history at https://josm.openstreetmap.de/svn/ for details. Use &quot;josm-dev AT openstreetmap.org&quot; to contact still active authors. The logo has been designed by Ilya Palikov.</p>
<p>This manual page was initially written by Andreas Putzo &lt;andreas@putzo.net&gt;, for the Debian project (but may be used by others).</p>
