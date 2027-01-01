---
title: "dget(1)"
name: "dget"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dget/"
description: "dget – Download Debian source and binary packages"
---

<p>dget – Download Debian source and binary packages</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>dget</b> [<i>options</i>] <i>URL</i> ...</dt> 
 
<dt><b>dget</b> [<i>options</i>] [<b>--all</b>] <i>package</i>[<b>=</b><i>version</i>] ...</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>dget</b> downloads Debian packages. In the first form, <b>dget</b> fetches the requested URLs. If this is a .dsc or .changes file, then <b>dget</b> acts as a source-package aware form of <b>wget</b>: it also fetches any files referenced in the .dsc/.changes file. The downloaded source is then checked with <b>dscverify</b> and, if successful, unpacked by <b>dpkg-source</b>.</p>
<p>In the second form, <b>dget</b> downloads a <i>binary</i> package (i.e., a <i>.deb</i> file) from the Debian mirror configured in /etc/apt/sources.list(.d). If a version number is specified, this version of the package is requested. With <b>--all</b>, the list of all binaries for the source package <i>package</i> is extracted from the output of &quot;apt-cache showsrc package&quot;.</p>
<p>In both cases dget is capable of getting several packages and/or URLs at once.</p>
<p>(Note that <i>.udeb</i> packages used by debian-installer are located in separate packages files from <i>.deb</i> packages. In order to use <i>.udebs</i> with <b>dget</b>, you will need to have configured <b>apt</b> to use a packages file for <i>component</i>/<i>debian-installer</i>).</p>
<p>Before downloading files listed in .dsc and .changes files, and before downloading binary packages, <b>dget</b> checks to see whether any of these files already exist. If they do, then their md5sums are compared to avoid downloading them again unnecessarily. <b>dget</b> also looks for matching files in <i>/var/cache/apt/archives</i> and directories given by the <b>--path</b> option or specified in the configuration files (see below). Finally, if downloading (.orig).tar.gz or .diff.gz files fails, dget consults <b>apt-get source --print-uris</b>. Download backends used are <b>curl</b> and <b>wget</b>, looked for in that order.</p>
<p><b>dget</b> <i>package</i> should be implemented in <b>apt-get install -d</b>.</p>
<p><b>dget</b> was written to make it easier to retrieve source packages from the web to sponsor uploads, and thus the primary use case is downloading binary and source packages from a URL. For fetching packages from apt repositories it is easier to simply run <b>apt-get download</b> <i>package</i> and <b>apt-get source</b> <i>package</i> with optional <b>--download-only</b> to not uncompress it with <b>dpkg-source</b> automatically, or <i>package</i>=1.22-1 to define an exact version instead of just the latest version.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Interpret <i>package</i> as a source package name, and download all binaries as found in the output of &quot;apt-cache showsrc <i>package</i>&quot;. If <i>package</i> is arch-qualified, then only binary packages which are &quot;Arch: all&quot;, &quot;Arch: any&quot;, or &quot;Arch: $arch&quot; will be downloaded.</dd> 
<dt><b>-b</b>, <b>--backup</b></dt> 
<dd>Move files that would be overwritten to <i>./backup</i>.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress <b>wget</b>/<b>curl</b> non-error output.</dd> 
<dt><b>-d</b>, <b>--download-only</b></dt> 
<dd>Do not run <b>dpkg-source -x</b> on the downloaded source package. This can only be used with the first method of calling <b>dget</b>.</dd> 
<dt><b>-x</b>, <b>--extract</b></dt> 
<dd>Run <b>dpkg-source -x</b> on the downloaded source package to unpack it. This option is the default and can only be used with the first method of calling <b>dget</b>.</dd> 
<dt><b>-u</b>, <b>--allow-unauthenticated</b></dt> 
<dd>Do not attempt to verify the integrity of downloaded source packages using <b>dscverify</b>.</dd> 
<dt><b>--build</b></dt> 
<dd>Run <b>dpkg-buildpackage -b -uc</b> on the downloaded source package.</dd> 
<dt><b>--path</b> <i>DIR</i>[<b>:</b><i>DIR</i> ...]</dt> 
<dd>In addition to <i>/var/cache/apt/archives</i>, <b>dget</b> uses the colon-separated list given as argument to <b>--path</b> to find files with a matching md5sum. For example: &quot;--path /srv/pbuilder/result:/home/cb/UploadQueue&quot;. If DIR is empty (i.e., &quot;--path ''&quot; is specified), then any previously listed directories or directories specified in the configuration files will be ignored. This option may be specified multiple times, and all of the directories listed will be searched; hence, the above example could have been written as: &quot;--path /srv/pbuilder/result --path /home/cb/UploadQueue&quot;.</dd> 
<dt><b>-k</b>, <b>--insecure</b></dt> 
<dd>Allow SSL connections to untrusted hosts.</dd> 
<dt><b>--no-cache</b></dt> 
<dd>Bypass server-side HTTP caches by sending a <b>Pragma: no-cache</b> header.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a help message.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<p>The two configuration files <i>/etc/devscripts.conf</i> and <i>~/.devscripts</i> are sourced by a shell in that order to set configuration variables. Command line options can be used to override configuration file settings. Environment variable settings are ignored for this purpose. The currently recognised variable is:</p>
<dl> 
<dt><b>DGET_PATH</b></dt> 
<dd>This can be set to a colon-separated list of directories in which to search for files in addition to the default <i>/var/cache/apt/archives</i>. It has the same effect as the <b>--path</b> command line option. It is not set by default.</dd> 
<dt><b>DGET_UNPACK</b></dt> 
<dd>Set to 'no' to disable extracting downloaded source packages. Default is 'yes'.</dd> 
<dt><b>DGET_VERIFY</b></dt> 
<dd>Set to 'no' to disable checking signatures of downloaded source packages. Default is 'yes'.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Download all binary <i>.deb</i> files for current and previous version of a package, and compare them byte-for-byte with <b>diffoscope</b>:</p>

<pre>  mkdir previous latest
  (cd latest &amp;&amp; dget --all mypackage=1.2-1)
  (cd previous &amp;&amp; dget --all mypackage) # download latest 1.2-2 in this example
  diffoscope --html=diffoscope.html previous/ latest/
</pre>
<p>Download the source package of the current version in apt repository and the to-be-reviewed new version at mentors.debian.net, and compare them with <b>debdiff</b>:</p>

<pre>  dget https://mentors.debian.net/debian/pool/main/m/mypackage/mypackage_1.2-3.dsc
  apt-get source mypackage=1.2-2
  debdiff --from mypackage_1.2-2.dsc --to mypackage_1.2-3.dsc
</pre> <h2>BUGS AND COMPATIBILITY</h2>
<p><b>dget --all</b> <i>srcpkg</i> should be implemented in <b>apt-get download</b> <i>srcpkg</i> so <b>apt-get</b> could download all binary packages based on source package name.</p>
<p>Before devscripts version 2.10.17, the default was not to extract the downloaded source. Set DGET_UNPACK=no to revert to the old behaviour.</p> <h2>AUTHOR</h2>
<p>This program is Copyright (C) 2005-2013 by Christoph Berg &lt;myon@debian.org&gt;. Modifications are Copyright (C) 2005-06 by Julian Gilbey &lt;jdg@debian.org&gt;.</p>
<p>This program is licensed under the terms of the GPL, either version 2 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b>apt-get</b>(1), <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1), <b>debcheckout</b>(1), <b>debdiff</b>(1), <b><a href="/docs/linux/man/1-dpkg-source/">dpkg-source</a></b>(1), <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1)</p>
