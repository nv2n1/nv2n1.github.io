---
title: "ubuntu-upload-permission(1)"
name: "ubuntu-upload-permission"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubuntu-upload-permission/"
description: "ubuntu-upload-permission – Query upload rights and (optionally) list the people and teams with upload rights for a package"
---

<p>ubuntu-upload-permission – Query upload rights and (optionally) list the people and teams with upload rights for a package</p>
 <h2>SYNOPSIS</h2>
<pre><code>ubuntu-upload-permission [options] package</code></pre><h2>DESCRIPTION</h2>
<p><b>ubuntu-upload-permission</b> checks if the user has upload permissions for <i>package</i>. If the <b>--list-uploaders</b> option is provided, all the people and teams that do have upload rights for <i>package</i> will be listed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b> <i>RELEASE</i>, <b>--release</b>=<i>RELEASE</i></dt> 
<dd>Query permissions in <i>RELEASE</i>. Default: current development release.</dd> 
<dt><b>-a</b>, <b>--list-uploaders</b></dt> 
<dd>List all the people and teams who have upload rights for <i>package</i>.</dd> 
<dt><b>-t</b>, <b>--list-team-members</b></dt> 
<dd>List all the members of every team with rights. (Implies <b>--list-uploaders</b>)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>You have the necessary upload rights.</dd> 
<dt><b>1</b></dt> 
<dd>You don't have the necessary upload rights.</dd> 
<dt><b>2</b></dt> 
<dd>There was an error.  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>ubuntu-upload-permission</b> and this manpage were written by Stefano Rivera &lt;stefanor@ubuntu.com&gt;.</p>
<p>Both are released under the terms of the ISC License.</p>
