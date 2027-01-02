---
title: "pkgos.make(8)"
name: "pkgos-make"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pkgos-make/"
description: "pkgos.make – helper with useful functions for maintainers"
---

<p>pkgos.make – helper with useful functions for maintainers</p> <h2>SYNOPSIS</h2>
<pre><code>pkgos.make</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgos.make</b> uses exist .init.in file to generate appropriate init script, systemd unit if these files are absent. This make file also contains some common functions which can be useful for maintainers:</p>

<dl> 
<dt><b>-gen-init-configurations</b></dt> 
<dd>this function is responsible for generating init script and systemd unit.</dd> 
<dt><b>-gen-author-list</b></dt> 
<dd>generates list of authors taken from git log.</dd> 
<dt><b>-gen-upstream-changelog</b></dt> 
<dd>generate changelog file for debian distribution from git log.</dd> 
<dt><b>-get-orig-source</b></dt> 
<dd>downloads the new upstream tarball by using uscan.</dd> 
<dt><b>-fetch-upstream-remote</b></dt> 
<dd>downloads package from the upstream (https://github.com/openstack/&lt;package_name&gt;). The package_name is determined by the package of the current directory.</dd> 
<dt><b>-gen-orig-(xz|gz|bz2)</b></dt> 
<dd>creates original tarball by using (xz|gz|bz2) data compressor.</dd> 
<dt><b>-get-master-branch</b></dt> 
<dd>create master branch.</dd> 
<dt><b>-get-vcs-source</b></dt> 
<dd>is the pipeline of the functions fetch-upstream-remote, gen-orig-xz, get-master-branch.</dd> 
<dt><b>-versioninfo</b></dt> 
<dd>write package version to the versioninfo file.</dd> 
<dt><b>-display-po-stats</b></dt> 
<dd>displays number of translated messages for each .po file in debian/po.</dd> 
<dt><b>-call-for-po-trans</b></dt> 
<dd>this functions calls podebconf-report-po with specific parameters.</dd> 
<dt><b>-regen-manifest-patch</b></dt> 
<dd>generate list of all files of the package and write it to the MANIFEST.in.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>For calling functions above use next syntax:</b></dt> 
<dd>./debian/rules &lt;function_name&gt;</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pkgos-gen-systemd-unit</b>(<b>8</b>), <b>pkgos-gen-upstart-job</b>(<b>8</b>), <b>uscan</b>(<b>1</b>), <b>podebconf-report-po</b>(<b>1</b>), <b>quilt</b>(<b>1</b>).</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<dl> 
<dt>Script is written by Thomas Goirand &lt;zigo@debian.org&gt;</dt> 
 
<dt>Man page is written by Andrii Kroshchenko &lt;akroshchenko@mirantis.com&gt;</dt> 

</dl>
