---
title: "dupdb-admin(1)"
name: "dupdb-admin"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dupdb-admin/"
description: "dupdb-admin – Manage the duplicate database for apport-retrace."
---

<p>dupdb-admin – Manage the duplicate database for apport-retrace.</p>
 <h2>SYNOPSIS</h2>
<p>dupdb-admin -f dbpath dump</p><p>dupdb-admin -f dbpath changeid oldid newid</p><p>dupdb-admin -f dbpath publish path</p><h2>DESCRIPTION</h2>
<p><b>apport-retrace</b>(1) has the capability of checking for duplicate bugs (amongst other things). It uses an SQLite database for keeping track of master bugs. <b>dupdb-admin</b> is a small tool to manage that database.</p>
<p>The central concept in that database is a &quot;crash signature&quot;, a string that uniquely identifies a particular crash. It is built from the executable path name, the signal number or exception name, and the topmost functions of the stack trace.</p>
<p>The database maps crash signatures to the 'master' crash id and thus can close duplicate crash reports with a reference to that master ID. It also tracks the status of crashes (open/fixed in a particular version) to be able to identify regressions.</p>
 <h2>MODES</h2>
<dl> 
<dt><b>dump</b></dt> 
<dd>Print a list of all database entries.  </dd> 
<dt><b>changeid</b></dt> 
<dd>Change the associated crash ID for a particular crash.  </dd> 
<dt><b>publish</b></dt> 
<dd>Export the duplicate database into a set of text files in the given directory which is suitable for WWW publishing. If the directory already exists, it will be updated. The new content is built in a new directory which is the given one with &quot;.new&quot; appended, then moved to the given name in an almost atomic way.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f <i>path</i>, <b>--database-file</b>=<i>path</i></b></dt> 
<dd>Path to the duplicate database SQLite file.  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>apport</b> and the accompanying tools are developed by Martin Pitt &lt;martin.pitt@ubuntu.com&gt;.</p>
