---
title: "update-manager(8)"
name: "update-manager"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-manager/"
description: "update-manager – graphical management of software packages updates"
---

<p>update-manager – graphical management of software packages updates</p> <h2>SYNOPSIS</h2>
<pre><code>update-manager [options]</code></pre><h2>DESCRIPTION</h2>
<p>Update-manager is a frontend for the apt package management system. It allows you to perform some actions of the command line tool apt-get in a graphical environment.</p>
<p>Update-manager is especially designed for upgrading your system, or migrating your system towards a more recent version.</p>
 <h2>OPTIONS</h2>
<p>For a daily use, you may launch update-manager with no options so that your system is just upgraded.</p>
<p>For migration purposes, update-manager accepts some options:</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a similar help message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version</dd> 
<dt><b>--data-dir=DATA_DIR</b></dt> 
<dd>Directory that contains the data files</dd> 
<dt><b>-c</b>, <b>--check-dist-upgrades</b></dt> 
<dd>Check if a new distribution release is available</dd> 
<dt><b>-d</b>, <b>--devel-release</b></dt> 
<dd>If using the latest supported release, upgrade to the development release</dd> 
<dt><b>-p</b>, <b>--proposed</b></dt> 
<dd>Upgrade using the latest proposed version of the release upgrader</dd> 
<dt><b>--no-focus-on-map</b></dt> 
<dd>Do not focus on map when starting  </dd>
</dl> <h2>ACTIONS PERFORMED DURING AN UPGRADE TO A NEW VERSION</h2>
<p>* eventually reinstall the package ubuntu-desktop</p>
<p>* switch to an updated sources.list entries</p>
<p>* adds the default user to new groups if needed</p>

 <h2>SEE ALSO</h2>
<p><b>Synaptic</b>, <b>sources.list</b>, <b>aptitude</b></p>
 <h2>AUTHORS</h2>
<p>update-manager was developed by Michael Vogt &lt;mvo@ubuntu.com&gt; with various contributors (see AUTHORS file)</p>
<p>This manual page was originally written by Bruno Mangin and Michael Vogt &lt;mvo@ubuntu.com&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2007 Canonical</p>
<p>There is NO warranty. You may redistribute this software under the terms of the GNU General Public License. For more information about these matters, see the files named COPYING.</p>
