---
title: "sqlobject-admin(1)"
name: "sqlobject-admin"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqlobject-admin/"
description: "sqlobject-admin – manage your database as defined with SQLObject classes"
---

<p>sqlobject-admin – manage your database as defined with SQLObject classes</p> <h2>SYNOPSIS</h2>
<pre><code>sqlobject-admin [options] command</code></pre><h2>DESCRIPTION</h2>
<p>The sqlobject-admin tool included with SQLObject allows you to manage your database as defined with SQLObject classes.</p>
<p>Some of the features include creating tables, checking the status of the database, recording a version of a schema, and updating the database to match the version of the schema in your code.</p> <h2>COMMANDS</h2>
<p>The following commands are recognized:</p>
<p><b>help</b></p>
<p>Show the help text.</p>
<p><b>create</b></p>
<p>Find the tables and create them. Existing tables are simply skipped.</p>
<p><b>sql</b></p>
<p>Show the SQL to create all the tables.</p>
<p><b>drop</b></p>
<p>Drop tables. Missing tables are skipped.</p>
<p><b>execute</b></p>
<p>Execute an arbitrary SQL expression.</p>
<p><b>list</b></p>
<p>List out all the found classes.</p>
<p><b>status</b></p>
<p>Show if tables are present in the database.</p>
<p><b>record</b></p>
<p>Record historical information about the database status</p>
<p><b>upgrade</b></p>
<p>Update the database to a new version (as created by record)</p> <h2>OPTIONS</h2>
<p><b>-c</b> <i>CONNECTION</i><b>, --connection</b>=<i>CONNECTION</i></p>
<p>Connection string for the database .</p>
<p><b>-f</b> <i>FILENAME</i><b>, --config-file=</b><i>FILENAME</i></p>
<p>Configuration file from which to get the connection to the database.</p>
<p><b>-m</b> <i>MODULE</i><b>, --module=</b><i>MODULE</i></p>
<p>A module to look in for classes.</p>
<p><b>-p</b> <i>PACKAGE</i><b>, --package=</b><i>PACKAGE</i></p>
<p>A package to look in.</p>
<p><b>--class</b>=<i>CLASSMATCH</i></p>
<p>Restricting the found classes to the matching classes.</p>
<p><b>--egg</b>=<i>EGG_SPEC</i></p>
<p>Egg description that should be loaded.</p> <h2>AUTHORS</h2> <pre>This manual page was written by Carl Chenet &lt;chaica@ohmytux.com&gt;.</pre> <h2>LICENSE</h2> <pre>This package is licensed under the GNU Lesser General Public License version
2.1 (or later). You can find the full text of the LGPL in
/usr/share/common-licenses/LGPL in your Debian system.</pre>
