---
title: "check-symbols(1)"
name: "check-symbols"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check-symbols/"
description: "check-symbols – verify symbols exported by a new library version"
---

<p>check-symbols – verify symbols exported by a new library version</p>
 <h2>SYNOPSIS</h2>
<pre><code>check-symbols &lt;source-package&gt; [DEBDIR]</code></pre><h2>DESCRIPTION</h2>
<p>To verify the symbols exported by a new library version, run <b>check-symbols</b> with the name of the source package as argument. <b>check-symbols</b> will first determine the symbols exported by the existing and installed library version, then install the new library and compare the symbols exported by the new library version with the symbols exported by the old version. For each of the symbols found, <b>check-symbols</b> will list if the symbol is new, unchanged or has been removed in the new library version.</p>
<p>In case the source package contains multiple binary library packages, all library files in each of the binary packages will be verified.</p>
<p><b>check-symbols</b> uses <b>nm</b> -D to determine the exported symbols of the libraries.</p>
<p>If no value is given for DEBDIR, the script will assume the new library deb files are stored in /var/cache/pbuilder/result.</p>
 <h2>EXAMPLES</h2>
<p><b>check-symbols</b> telepathy-glib .</p>
<dl> 
<dt>This will:</dt> 

</dl> <dl> 
<dt>• Use <b>nm</b> -D to determine the exported symbols of the old,</dt> 
<dd>installed versions of the libraries provided by telepathy-glib.</dd> 
<dt>• Install the binary libraries provided by the new version of</dt> 
<dd>telepathy-glib.</dd> 
<dt>• Compare the output of <b>nm</b> -D of the new libraries with the</dt> 
<dd>output of the old version.</dd> 
<dt>• List the result in diff format.</dt> 

</dl>  <h2>BUGS</h2>
<pre>Please report bugs on:
https://bugs.launchpad.net/ubuntu/+source/ubuntu-dev-tools/</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nm/">nm</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p><b>check-symbols</b> was written by Daniel Holbach &lt;daniel.holbach@ubuntu.com&gt; and this manpage by Albert Damen &lt;albrt@gmx.net&gt;. Both are licensed under the GNU General Public License, version 2.</p>
