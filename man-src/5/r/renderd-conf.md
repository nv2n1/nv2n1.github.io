---
title: "renderd.conf(5)"
name: "renderd-conf"
section: "5"
letter: "r"
url: "/docs/linux/man/5-renderd-conf/"
description: "renderd.conf – Configuration file of rendering daemon for rendering OpenStreetMap tiles."
---

<p>renderd.conf – Configuration file of rendering daemon for rendering OpenStreetMap tiles.</p>
 <h2>SYNOPSIS</h2>
<pre><code>renderd.conf</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>renderd.conf</b> configuration file.</p>
<p><b>renderd.conf</b> is an INI configuration file for use with <b>renderd(1)</b>.</p>
<p>The default location is <b>'/etc/renderd.conf'</b> (macro definition <b>'RENDERD_CONFIG'</b>).</p>
<p>All option names are <b>case-insensitive</b>.</p>

 <h2>RENDERD</h2>
<p>Options belonging to a <b>[renderd]</b> section.</p>
<p>There must be at least one <b>[renderd]</b> section (e.g. <b>[renderd]</b> or <b>[renderd0]</b>).</p>
<p>By default, there can be up to <b>5</b> (macro definition <b>'MAX_SLAVES'</b>) <b>[renderd]</b> sections (e.g. <b>[renderd0]</b> - <b>[renderd4]</b>).</p>
<p><b>[renderd]</b> section names must begin with <b>[renderd]</b>.</p>

<dl> 
<dt><b>iphostname</b></dt> 
<dd>Specify the IP address/hostname to be used for communication with <b>renderd</b>. This must be specified in combination with <b>ipport</b>. This option and <b>socketname</b> are mutually exclusive.  </dd> 
<dt><b>ipport</b></dt> 
<dd>Specify the port number to be used for communication with <b>renderd</b>. This must be specified in combination with <b>iphostname</b>. This option and <b>socketname</b> are mutually exclusive.  </dd> 
<dt><b>num_threads</b></dt> 
<dd>Specify the number of threads to be used for <b>renderd</b>. A value of <b>'-1'</b> will configure <b>num_threads</b> to the number of cores on the system. The default value is <b>'4'</b> (macro definition <b>'NUM_THREADS'</b>).  </dd> 
<dt><b>pid_file</b></dt> 
<dd>Specify the file path into which the PID will be written by <b>renderd</b>. It is only written to when <b>renderd</b> is not running in <b>foreground</b> mode (e.g. without <b>'--foreground'</b> / <b>'-f')</b>. The default value is <b>'/run/renderd/renderd.pid'</b> (macro definition <b>'RENDERD_PIDFILE'</b>).  </dd> 
<dt><b>socketname</b></dt> 
<dd>Specify the file path to be used as a unix domain socket for communication with <b>renderd</b>. This option and <b>iphostname</b> / <b>ipport</b> are mutually exclusive. The default value is <b>'/run/renderd/renderd.sock'</b> (macro definition <b>'RENDERD_SOCKET'</b>).  </dd> 
<dt><b>stats_file</b></dt> 
<dd>Specify the file path into which statistics will be written by <b>renderd</b>. By default, a stats file will not be created.  </dd> 
<dt><b>tile_dir</b></dt> 
<dd>Specify the directory path into which tiles will be written by <b>renderd</b>. The default value is <b>'/var/cache/renderd/tiles'</b> (macro definition <b>'RENDERD_TILE_DIR'</b>).   </dd>
</dl> <h2>MAPNIK</h2>
<p>Options belonging to the <b>[mapnik]</b> section.</p>
<p>There can be only one <b>[mapnik]</b> section.</p>
<p><b>[mapnik]</b> section name must be equal to <b>[mapnik]</b>.</p>

<dl> 
<dt><b>font_dir</b></dt> 
<dd>Specify the directory path where fonts are searched for by <b>libmapnik</b>. The default value is the output of <b>'mapnik-config --fonts'</b> / <b>'pkgconf --variable=fonts_dir libmapnik'</b> (macro definition <b>'MAPNIK_FONTS_DIR'</b>).  </dd> 
<dt><b>font_dir_recurse</b></dt> 
<dd>Specify whether or not to recurse the <b>font_dir</b> when searching for fonts by <b>libmapnik</b>. The default value is <b>'false'</b> / <b>'0'</b> (macro definition <b>'MAPNIK_FONTS_DIR_RECURSE'</b>).  </dd> 
<dt><b>plugins_dir</b></dt> 
<dd>Specify the directory path where input plugins are searched for by <b>libmapnik</b>. The default value is the output of <b>'mapnik-config --input-plugins'</b> / <b>'pkgconf --variable=plugins_dir libmapnik'</b> (macro definition <b>'MAPNIK_PLUGINS_DIR'</b>).   </dd>
</dl> <h2>MAP SECTION</h2>
<p>Options belonging a <b>[map]</b> section.</p>
<p>There must be at least one <b>[map]</b> section.</p>
<p><b>[map]</b> section names can neither begin with <b>[renderd]</b> nor be equal to <b>[mapnik]</b>.</p>
<p><b>[map]</b> section names can be anything else, but they must all be unique.</p>

<dl> 
<dt><b>aspectx</b></dt> 
<dd>Specify the X aspect to be used by <b>mod_tile</b>. Only used by <b>mod_tile</b>. The default value is <b>'1'</b>.  </dd> 
<dt><b>aspecty</b></dt> 
<dd>Specify the Y aspect to be used by <b>mod_tile</b>. Only used by <b>mod_tile</b>. The default value is <b>'1'</b>.  </dd> 
<dt><b>attribution</b></dt> 
<dd>Specify the data attribution to be provided by <b>mod_tile</b> as <b>TileJSON</b> (via <b>{URI}/tile-layer.json</b>). Only used by <b>mod_tile</b>. The default value is <b>'&amp;copy;&lt;a href=\\\&quot;http://www.openstreetmap.org/\\\&quot;&gt;OpenStreetMap&lt;/a&gt; and &lt;a href=\\\&quot;http://wiki.openstreetmap.org/wiki/Contributors\\\&quot;&gt;contributors&lt;/a&gt;, &lt;a href=\\\&quot;http://opendatacommons.org/licenses/odbl/\\\&quot;&gt;(ODbL)&lt;/a&gt;'</b> (macro definition <b>'DEFAULT_ATTRIBUTION'</b>).  </dd> 
<dt><b>cors</b></dt> 
<dd>Specify the CORS configuration for <b>mod_tile</b>. Only used by <b>mod_tile</b>.  </dd> 
<dt><b>description</b></dt> 
<dd>Specify the description to be provided by <b>mod_tile</b> as <b>TileJSON</b> (via <b>{URI}/tile-layer.json</b>). Only used by <b>mod_tile</b>.  </dd> 
<dt><b>htcphost</b></dt> 
<dd>Specify the IP address/hostname of the HTCP Host to be used by <b>renderd</b> for HTCP cache expiry. Only used by <b>renderd</b>.  </dd> 
<dt><b>host</b></dt> 
<dd>Specify the IP address/hostname of the Host to be used by <b>renderd</b> for HTCP cache expiry. Only used by <b>renderd</b>.  </dd> 
<dt><b>maxzoom</b></dt> 
<dd>Specify the maximum zoom level for this section. The default value is <b>'20'</b> (macro definition <b>'MAX_ZOOM'</b>).  </dd> 
<dt><b>minzoom</b></dt> 
<dd>Specify the minimum zoom level for this section. The default value is <b>'0'</b>.  </dd> 
<dt><b>parameterize_style</b></dt> 
<dd>Specify the parameterization style/function to be used for this section. The value of <b>'language'</b> seems to be the only one supported.  </dd> 
<dt><b>server_alias</b></dt> 
<dd>Specify a URL alias of this server to be provided by <b>mod_tile</b> as <b>TileJSON</b> (via <b>{URI}/tile-layer.json</b>). Only used by <b>mod_tile</b>.  </dd> 
<dt><b>scale</b></dt> 
<dd>Specify the scale for this section. Only used by <b>renderd</b>. The default value is <b>'1.0'</b>.  </dd> 
<dt><b>tiledir</b></dt> 
<dd>Specify the directory path into which tiles will be written by <b>renderd</b>. The default value is <b>'/var/cache/renderd/tiles'</b> (macro definition <b>'RENDERD_TILE_DIR'</b>).  </dd> 
<dt><b>tilesize</b></dt> 
<dd>Specify the tile size for this section. Only used by <b>renderd</b>. The default value is <b>'256'</b>.  </dd> 
<dt><b>type</b></dt> 
<dd>Specify the tile configuration (in the format <b>'&lt;extension&gt; &lt;mime-type&gt; &lt;output-format&gt;'</b>) for this section (e.g. <b>'png image/png png256'</b>).  </dd> 
<dt><b>uri</b></dt> 
<dd>Specify the URI prefix with which tiles can be accessed for this section.  </dd> 
<dt><b>xml</b></dt> 
<dd>Specify the file path of the Mapnik configuration XML file for this section. Only used by <b>renderd</b>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>renderd(1)</b></p>
 <h2>AUTHOR</h2>
<p>renderd was written by Jon Burgess, and other OpenStreetMap project members.</p>
<p>This manual page was written by OpenStreetMap authors.</p>
