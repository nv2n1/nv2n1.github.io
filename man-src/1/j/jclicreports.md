---
title: "jclicreports(1)"
name: "jclicreports"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jclicreports/"
description: "jclicreports – Management of a database to track students work and results on JClic activities."
---

<p>jclicreports – Management of a database to track students work and results on JClic activities.</p>
 <h2>SYNOPSIS</h2>
<pre><code>jclicreports [CONFFILE.properties]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes briefly the <b>jclicreports</b> command. This manual page was written for the Debian GNU/Linux distribution. It contains only the description of the basic options. <br/> For full manuals and documentation please visit: <br/> http://clic.xtec.cat and http://projectestac.github.io/jclic</p>
<p><b>JClic</b> is formed by a set of computer applications that are used for carrying out different types of educational activities: puzzles, associations, text exercises, crosswords... These activities are packed in projects. A project is formed by a set of activities and one or more sequences, which indicate the order in which they have to be shown. If you want to check about how JClic projects are, you should take a look at: <br/> http://clic.xtec.cat/db/listact_en.jsp</p>
<p><b>JClic Reports</b> allows the management of a database to track students work and results after playing JClic activities. It also acts as a server to allow accesing to the data using a web browser.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>configuration file</b></dt> 
<dd>The only parameter allowed by jclicreports is the absolute path to a configuration file written in Java &quot;.properties&quot; format, containing specific settings for the different parametres used by the application. Default values can be found in the <b>JClicReports.properties</b> file found on your <b>~/JClic</b> directory after running <b>jclicreports</b> for first time.  </dd>
</dl> <h3>Parameters used in JClicReports.properties</h3>
<p><b>Parameters related to the general behavior of JClic Reports</b></p>
<dl> 
<dt><b>verbose</b></dt> 
 
<dt><b>browser</b></dt> 
 
<dt><b>lookAndFeel</b></dt> 
 
<dt><b>language</b></dt> 
 
<dt><b>country</b></dt> 
 
<dt><b>variant</b></dt> 
 
<dt><b>trustClientDateTime</b></dt> 
 
<dt><b>autostart</b></dt> 
 
<dt><b>tooltips</b></dt> 
<dd> <p><b>Parameters related to the HTTP server</b></p> </dd> 
<dt><b>http_port</b></dt> 
 
<dt><b>session_lifetime</b></dt> 
 
<dt><b>http_timeout</b></dt> 
 
<dt><b>http_autostart</b></dt> 
<dd> <p><b>Parameters related to database connection</b></p> </dd> 
<dt><b>dbMaxConns</b></dt> 
 
<dt><b>createTables</b></dt> 
 
<dt><b>dbServer jdbcmysql//localhost/JClicReports</b></dt> 
 
<dt><b>dbDriver org.mariadb.jdbc.Driver</b></dt> 
 
<dt><b>dbLogin root</b></dt> 
 
<dt><b>dbMapStatements</b></dt> 
 
<dt><b>tablePrefix JCLIC_</b></dt> 
 
<dt><b>dbPassword</b></dt> 
 
<dt><b>dbMaxCheckoutSeconds</b></dt> 
 
<dt><b>timeout</b></dt> 
 
<dt><b>dbDebugLevel</b></dt> 
 
<dt><b>dbMinConns</b></dt> 
 
<dt><b>dbMaxConnDays</b></dt> 
<dd> <p><b>Parametres related to the drawing of graphics</b></p> </dd> 
<dt><b>graph_color_header_bg</b></dt> 
 
<dt><b>graph_width</b></dt> 
 
<dt><b>graph_color_dist</b></dt> 
 
<dt><b>graph_header_height</b></dt> 
 
<dt><b>graph_font_size</b></dt> 
 
<dt><b>graph_color_border</b></dt> 
 
<dt><b>graph_margin_dist_y</b></dt> 
 
<dt><b>graph_margin_dist_x</b></dt> 
 
<dt><b>graph_dist_width</b></dt> 
 
<dt><b>graph_max_cols</b></dt> 
 
<dt><b>graph_stroke_width</b></dt> 
 
<dt><b>graph_color_bg</b></dt> 
 
<dt><b>graph_color_v2</b></dt> 
 
<dt><b>graph_color_text</b></dt> 
 
<dt><b>graph_color_v1</b></dt> 
 
<dt><b>graph_height</b></dt> 
 
<dt><b>graph_margin</b></dt> 
 
<dt><b>graph_color_header_text</b></dt> 
 
<dt><b>graph_margin_y</b></dt> 
 
<dt><b>graph_font_family</b></dt> 
 
<dt><b>graph_margin_x</b></dt> 
 
<dt><b>graph_color_alert</b></dt> 
 
<dt><b>graph_div_y</b></dt> 
<dd> <p><b>Parameters related to the logging system</b></p> </dd> 
<dt><b>dbLogAppend</b></dt> 
 
<dt><b>http_logFile</b></dt> 
 
<dt><b>dbLogFile</b></dt> 

</dl> <h2>AUTHORS</h2>
<p>JClic was written by Francesc Busquets &lt;fbusquets@xtec.cat&gt; for the Department of Education of the Government of Catalonia.</p>
<p>This manual page was initially written by José L. Redrejo Rodríguez &lt;jredrejo@edu.juntaextremadura.net&gt;, for the Debian project, and continued by Francesc Busquets &lt;fbusquets@xtec.cat&gt; (but may be used by others).</p>
 <h2>SEE ALSO</h2>
<p><b>jclic</b>(1), <b>jclicauthor</b>(1)</p>
