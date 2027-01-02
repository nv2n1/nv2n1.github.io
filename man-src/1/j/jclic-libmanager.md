---
title: "jclic-libmanager(1)"
name: "jclic-libmanager"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jclic-libmanager/"
description: "jclic-libmanager – Utility to manage JClic libraries at system level"
---

<p>jclic-libmanager – Utility to manage JClic libraries at system level</p> <h2>SYNOPSIS</h2>
<pre><code>jclic-libmanager [OPTION] [NAME] [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes briefly the <b>jclic-library</b> command. This manual page was written for the Debian GNU/Linux distribution. It only contains the description of the basic options. For full manuals and documentation please visit: <br/> http://clic.xtec.cat and https://github.com/projectestac/jclic/wiki</p>
<p><b>JClic</b> is formed by a set of computer applications that are used for carrying out different types of educational <b>activities</b>: puzzles, associations, text exercises, crosswords... <br/> If you want to check about how JClic projects are, you should take a look at: <br/> http://clic.xtec.cat/db/listact_en.jsp</p>
<p>JClic activities are packed in <b>JClic projects</b>. Projects are sets of activities organized in one or more sequences, which indicate the order in which they have to be shown. <br/> Projects can be organized into <b>JClic Libraries</b>. Libraries are collections of <b>JClic projects</b>, often structured in folders and subfolders. When JClic starts, it can automatically show the main library. When more than one library is defined JClic shows a list, allowing users to select one. <br/> Each user can have its own JClic Library, usually placed in <b>~/JClic/projects</b>. JClic libraries are encapsulated into XML files. These files are named &quot;library.jclic&quot; by default. <br/> System-wide libraries can also be specified. These system-wide libraries are usually &quot;read-only&quot;, and shown to everyone without the need of per-user settings.</p>
<p><b>JClic Library Manager</b> is a tool intended to be used by admin users to list, add and remove references to JClic Libraries at system level. It should be called always as a superuser (e.g.: &quot;sudo jclic-libmanager -list&quot;)</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-list</b></dt> 
<dd>List the name and path of the current JClic libraries defined at system level.</dd> 
<dt><b>-add</b><i> name</i><b> path</b></dt> 
<dd>Adds the &quot;library.jclic&quot; file pointed by &quot;path&quot; into the list of JClic system libraries. If &quot;name&quot; has blanks, please enclose it within double quotes.</dd> 
<dt><b>-remove</b><i> name</i></dt> 
<dd>Remove the specified library from the list of JClic libraries defined at system level. Please enter the exact name, as obtained by a call to &quot;sudo jclic-libmanager -list&quot;, and enclose it within double quotes in case it has blanks.</dd> 
<dt><b>-help</b></dt> 
<dd>Displays a short abstract of the options.</dd>
</dl> <h2>AUTHORS</h2>
<p>JClic was written by Francesc Busquets &lt;fbusquets@xtec.cat&gt; for the Department of Education of the Government of Catalonia.</p>
 <h2>SEE ALSO</h2>
<p><b>jclic</b>(1), <b>jclicauthor</b>(1), <b>jclicreports</b>(1)</p>
