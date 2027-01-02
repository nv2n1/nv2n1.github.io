---
title: "jclic(1)"
name: "jclic"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jclic/"
description: "jclic – Standalone player of multimedia educational activities"
---

<p>jclic – Standalone player of multimedia educational activities</p> <h2>SYNOPSIS</h2>
<pre><code>jclic [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes briefly the <b>jclic</b> command. This manual page was written for the Debian GNU/Linux distribution. It only contains the description of the basic options. <br/> For full manuals and documentation please visit: <br/> http://clic.xtec.cat and http://projectestac.github.io/jclic</p>
<p><b>JClic</b> is formed by a set of computer applications that are used for carrying out different types of educational activities: puzzles, associations, text exercises, crosswords... These activities are packed in projects. A project is formed by a set of activities and one or more sequences, which indicate the order in which they have to be shown.</p>
<p><b>JClic</b> is able to play JClic projects, that should have extension <b>*.jclic.zip</b> or <b>*.jclic</b>. It can also run installer macros of JClic projects, with extension <b>*.jclic.inst</b> and import packages of activities made with the old &quot;Clic 3.0&quot; software, that have extension <b>*.pcc</b> and <b>*.pac</b>.</p>
<p>If you want to check about how JClic projects are, you should take a look at: <br/> http://clic.xtec.cat/db/listact_en.jsp</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-trace=true</b></dt> 
<dd>Show in a terminal some debug information for the application.</dd> 
<dt><b>-language=</b><i>code</i></dt> 
<dd>ISO 639 code of the language used by JClic in system messages and menus, e. g.: &quot;pt&quot; to indicate Portuguese.</dd> 
<dt><b>-country=</b><i>code</i></dt> 
<dd>Optional ISO 3166-1 code specifying a local variant of the language, e.g.: &quot;BR&quot; to indicate Brazilian Portuguese.</dd> 
<dt><b>-variant=</b><i>name</i></dt> 
<dd>An optional variable that can be used in conjunction with the preceding two, e.g.: &quot;-language=ca -country=ES -variant=valencia&quot; for the Valencian variant of Catalan.</dd> 
<dt><b>-skin=</b><i>name</i></dt> 
<dd>Type of visual interface used by JClic at start. The stock skins provided by JClic are: <i>@default.xml @blue.xml @orange.xml @green.xml @simple.xml @mini.xml.</i> Note that stock skin names are always preceeded by &quot;@&quot;. Otherwise, you must indicate a full or relative path to an XML file implementing the JClic Skin Schema. For more info see: <br/> https://github.com/projectestac/jclic/blob/master/xml/skin.xsd</dd> 
<dt><b>-systemSounds=</b><i>true|false</i></dt> 
<dd>This option indicates if JClic must play or not system sounds.</dd> 
<dt><b>-compressImages=</b><i>true|false</i></dt> 
<dd>This option decides if JClic will compress images in order to make it to fit into the cells. Default is <i>true</i>.</dd> 
<dt><b>-lookAndFeel=</b><i>value</i></dt> 
<dd>Java Look&amp;Feel to be used by JClic. Possible values are <i>default system metal motif</i> and <i>windows.</i> Default is &quot;system&quot;.</dd> 
<dt><b>-audioEnabled=</b><i>true|false</i></dt> 
<dd>This option allows to enable or disable the sounds in JClic.</dd> 
<dt><b>-mediaSystem=</b><i>JMF|QT</i></dt> 
<dd>Preferred multimedia system: &quot;JMF&quot; for Java Media Framework or &quot;QT&quot; for QuickTime.</dd> 
<dt><b>-reporter=class</b></dt> 
<dd>Name of the Java class used by the reports engine of JClic, e.g.: &quot;TCPReporter&quot;. Classes belonging to &quot;edu.xtec.jclic.report&quot; can safely ommit the package name.</dd> 
<dt><b>-reporterParams=</b><i>parameters</i></dt> 
<dd>Parameters passed to the reports engine. This option can have multiple key-value pairs inside, separated by semi-colons. E.g.: <br/> <b>jclic -reporter=TCPReporter -reporterParams=&quot;path=localhost:9000/reports;user=john&quot;</b> <br/> The main parameters used by the stock reporter classes are:</dd>
</dl> <h3>Main parameters used in the stock reporter classes</h3>
<dl> 
<dt><b>user</b></dt> 
<dd>User id in the reports system.</dd> 
<dt><b>key</b></dt> 
<dd>A special key that will be saved in the database. This kind of keys are used in the Moodle module of JClic to store session values.</dd> 
<dt><b>context</b></dt> 
<dd>Another special key that will be saved in the database. It can indicate, for example, the type of course where the activities are being done.</dd> 
<dt><b>path</b></dt> 
<dd>In TCPReporter only, complete path to the reports server, e.g.: &quot;localhost:9000/reports&quot;</dd> 
<dt><b>protocol</b></dt> 
<dd>In TCPReporter only, protocol to be used to communicate with the reports server. Possible values are &quot;http&quot; and &quot;https&quot; (since JClic 0.2.2.0)</dd> 
<dt><b>lap</b></dt> 
<dd>In TCPReporter, number of seconds between successive calls to the reports server. Default is 20 seconds.  </dd>
</dl> <h2>AUTHORS</h2>
<p>JClic was written by Francesc Busquets &lt;fbusquets@xtec.cat&gt; for the Department of Education of the Government of Catalonia.</p>
<p>This manual page was initially written by José L. Redrejo Rodríguez &lt;jredrejo@edu.juntaextremadura.net&gt;, for the Debian project, and continued by Francesc Busquets &lt;fbusquets@xtec.cat&gt; (but may be used by others).</p>
 <h2>SEE ALSO</h2>
<p><b>jclicauthor</b>(1), <b>jclicreports</b>(1), <b>jclic-libmanager</b>(1)</p>
