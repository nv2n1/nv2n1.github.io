---

title: "dpkg-gencontrol(1)"
name: "dpkg-gencontrol"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-gencontrol/"
description: "dpkg-gencontrol – generate Debian control files"
---

<p>dpkg-gencontrol – generate Debian control files</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-gencontrol [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-gencontrol</b> reads information from an unpacked Debian source tree and generates a binary package control file (which defaults to debian/tmp/DEBIAN/control); during this process it will simplify the relation fields.</p>
<p>Thus <b>Pre-Depends</b>, <b>Depends</b>, <b>Recommends</b> and <b>Suggests</b> are simplified in this order by removing dependencies which are known to be true according to the stronger dependencies already parsed. It will also remove any self-dependency (in fact it will remove any dependency which evaluates to true given the current version of the package as installed). Logically it keeps the intersection of multiple dependencies on the same package. The order of dependencies is preserved as best as possible: if any dependency must be discarded due to another dependency appearing further in the field, the superseding dependency will take the place of the discarded one.</p>
<p>The other relation fields (<b>Enhances</b>, <b>Conflicts</b>, <b>Breaks</b>, <b>Replaces</b> and <b>Provides</b>) are also simplified individually by computing the union of the various dependencies when a package is listed multiple times in the field.</p>
<p><b>dpkg-gencontrol</b> also adds an entry for the binary package to <b>debian/files</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b><i>version</i></dt> 
<dd>Sets the version number of the binary package which will be generated.</dd> 
<dt><b>-V</b><i>name</i><b>=</b><i>value</i></dt> 
<dd>Set an output substitution variable. See <b><a href="/docs/linux/man/5-deb-substvars/">deb-substvars</a></b>(5) for discussion of output substitution.</dd> 
<dt><b>-T</b><i>substvars-file</i></dt> 
<dd>Read substitution variables in <i>substvars-file</i>; the default is <b>debian/substvars</b>. This option can be used multiple times to read substitution variables from multiple files (since dpkg 1.15.6).</dd> 
<dt><b>-D</b><i>field</i><b>=</b><i>value</i></dt> 
<dd>Override or add an output control file field.</dd> 
<dt><b>-U</b><i>field</i></dt> 
<dd>Remove an output control file field.</dd> 
<dt><b>-c</b><i>control-file</i></dt> 
<dd>Specifies the main source control file to read information from. The default is <b>debian/control</b>.</dd> 
<dt><b>-l</b><i>changelog-file</i></dt> 
<dd>Specifies the changelog file to read information from. The default is <b>debian/changelog</b>.</dd> 
<dt><b>-f</b><i>files-list-file</i></dt> 
<dd>Read or write the list of files to be uploaded here, rather than using <b>debian/files</b>.</dd> 
<dt><b>-F</b><i>changelog-format</i></dt> 
<dd>Specifies the format of the changelog. See <b><a href="/docs/linux/man/1-dpkg-parsechangelog/">dpkg-parsechangelog</a></b>(1) for information about alternative formats.</dd> 
<dt><b>-p</b><i>package</i></dt> 
<dd>Generate information for the binary package <i>package</i>. If the source control file lists only one binary package then this option may be omitted; otherwise it is essential to select which binary package's information to generate.</dd> 
<dt><b>-n</b><i>filename</i></dt> 
<dd>Assume the filename of the package will be <i>filename</i> instead of the normal package_version_arch.deb filename.</dd> 
<dt><b>-is</b>, <b>-ip</b>, <b>-isp</b></dt> 
<dd>These options are ignored for compatibility with older versions of the dpkg build scripts but are now deprecated. Previously they were used to tell <b>dpkg-gencontrol</b> to include the Section and Priority fields in the control file. This is now the default behavior. If you want to get the old behavior you can use the <b>-U</b> option to delete the fields from the control file.</dd> 
<dt><b>-P</b><i>package-build-dir</i></dt> 
<dd>Scan <i>package-build-dir</i> instead of <b>debian/tmp</b>. This value is used to find the default value of the <b>Installed-Size</b> substitution variable and control file field, and for the default location of the output file.</dd> 
<dt><b>-O</b>[<i>filename</i>]</dt> 
<dd>Print the control file to standard output (or <i>filename</i> if specified, since dpkg 1.17.2), rather than to <b>debian/tmp/DEBIAN/control</b> (or <i>package-build-dir</i><b>/DEBIAN/control</b> if <b>-P</b> was used).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DEB_HOST_ARCH</b></dt> 
<dd>Sets the host architecture.</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.19.0). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>debian/control</b></dt> 
<dd>The source package template control file, giving version-independent information about the source package and the binary packages it can produce.</dd> 
<dt><b>debian/files</b></dt> 
<dd>The list of generated files which are part of the upload being prepared. <b>dpkg-gencontrol</b> adds the presumed filenames of binary packages whose control files it generates here.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb-substvars/">deb-substvars</a></b>(5), <b><a href="/docs/linux/man/5-deb-src-control/">deb-src-control</a></b>(5), <b><a href="/docs/linux/man/5-deb-changelog/">deb-changelog</a></b>(5), <b><a href="/docs/linux/man/5-deb-control/">deb-control</a></b>(5).</p>
