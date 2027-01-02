---
title: "jclicauthor(1)"
name: "jclicauthor"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jclicauthor/"
description: "jclicauthor – Editor of multimedia educational activities"
---

<p>jclicauthor – Editor of multimedia educational activities</p> <h2>SYNOPSIS</h2>
<pre><code>jclicauthor [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes briefly the <b>jclicauthor</b> command. This manual page was written for the Debian GNU/Linux distribution. It contains only the description of the basic options. <br/> For full manuals and documentation please visit: <br/> http://projectestac.github.io/jclic and http://clic.xtec.cat</p>
<p><b>JClic</b> is formed by a set of computer applications that are used for carrying out different types of educational activities: puzzles, associations, text exercises, crosswords... These activities are packed in projects. A project is formed by a set of activities and one or more sequences, which indicate the order in which they have to be shown. If you want to check about how JClic projects are, you should take a look at: <br/> http://clic.xtec.cat/db/listact_en.jsp</p>
<p><b>JClic Author</b> is an authoring tool used to create and edit JClic project files, that should have extension <b>*.jclic.zip</b>. It is used also to export JClic activities to HTML5, ready to be published on the Internet and used with any modern browser without the need of Java. JClic Author can also create JClic project installers (files with extension <b>*.jclic.inst</b>) and generate HTML pages containing JClic Java applets.</p>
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
<dt><b>-processZip <i>file</i> <i>outFolder</i></b></dt> 
<dd>Exports a single JClic project (<i>file</i> with extension &quot;.jclic.zip&quot;) into the specified output folder. Files on <i>outFolder</i> may be overwritten.</dd> 
<dt><b>-processZipFolder <i>inFolder</i> <i>outFolder</i></b></dt> 
<dd>Exports all JClic project files (files with extension &quot;.jclic.zip&quot;) located on <i>inFolder</i> (and its subdirectories) to <i>outFolder</i>. Files on outFolder may be overwritten.  </dd>
</dl> <h2>AUTHORS</h2>
<p>JClic was written by Francesc Busquets &lt;fbusquets@xtec.cat&gt; for the Department of Education of the Government of Catalonia.</p>
<p>This manual page was initially written by José L. Redrejo Rodríguez &lt;jredrejo@edu.juntaextremadura.net&gt;, for the Debian project, and continued by Francesc Busquets &lt;fbusquets@xtec.cat&gt; (but may be used by others).</p>
 <h2>SEE ALSO</h2>
<p><b>jclic</b>(1), <b>jclicreports</b>(1), <b>jclic-libmanager</b>(1)</p>
