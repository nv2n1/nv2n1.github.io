---
title: "update-boinc-applinks(1)"
name: "update-boinc-applinks"
section: "1"
letter: "u"
url: "/docs/linux/man/1-update-boinc-applinks/"
description: "update-boinc-applinks – create/remove symbolic links for anonymous BOINC applications"
---

<p>update-boinc-applinks – create/remove symbolic links for anonymous BOINC applications</p> <h2>SYNOPSIS</h2>
<pre><code>update-boinc-applinks
[options]</code></pre><h2>DESCRIPTION</h2>
<p>update-boinc-applinks creates (or removes) symbolic links for anonymous BOINC applications and their associated app_info.xml files in a given BOINC data directory.</p>
<p>Note: update-boinc-applinks is an extension for Debian users and is only available in Debian's boinc-client package.</p> <h2>OPTIONS</h2>
<p>For a full summary of options, run <b>update-boinc-applinks</b> <b></b><b>--help</b>.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help message and all options.</dd> 
<dt><b>--create</b></dt> 
<dd>Create symbolic links and project directories.</dd> 
<dt><b>--remove</b></dt> 
<dd>Remove symbolic links and empty project directories.</dd> 
<dt><b>--data-dir=</b><i>DIR</i></dt> 
<dd>Manage symbolic links in the given directory <i>DIR</i>. If this option is not present, <i>DIR</i> defaults to the current working directory.</dd> 
<dt><b>--project=</b><i>PROJECT</i></dt> 
<dd>Manage symbolic links only for the given project <i>PROJECT</i>. Run <b>update-boinc-applinks </b><b>--list-projects</b> to get a list of projects for which anonymous applications are available and therefore can be replaced with <i>PROJECT</i>. If this option is not present, update-boinc-applinks will manage symbolic links for all available projects.</dd> 
<dt><b>--list-projects</b></dt> 
<dd>Show a list of projects for which anonymous applications are available. Normally those applications are provided by packages called boinc-app-<i>PROJECT</i> (e.g. boinc-app-seti).</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Frank S. Thomas.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2013 Debian BOINC Maintainers.</p>
<p>This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
