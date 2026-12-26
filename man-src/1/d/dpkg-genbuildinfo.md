---

title: "dpkg-genbuildinfo(1)"
name: "dpkg-genbuildinfo"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-genbuildinfo/"
description: "dpkg-genbuildinfo – generate Debian .buildinfo files"
---

<p>dpkg-genbuildinfo – generate Debian .buildinfo files</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-genbuildinfo [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-genbuildinfo</b> reads information from an unpacked and built Debian source tree and from the files it has generated and generates a Debian control file describing the build environment and the build artifacts (<b>.buildinfo</b> file).</p>
<p>This program was introduced in dpkg 1.18.11.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--build=</b><i>type</i></dt> 
<dd>Specifies the build <i>type</i> from a comma-separated list of components. <p>The allowed values are:</p> </dd>
</dl> <dl> 
<dt><b>any</b></dt> 
<dd>Generate build information including unqualified build dependencies (<b>Build-Depends</b>) and architecture specific build dependencies (<b>Build-Depends-Arch</b>).</dd> 
<dt><b>all</b></dt> 
<dd>Generate build information including unqualified build dependencies (<b>Build-Depends</b>) and architecture independent build dependencies (<b>Build-Depends-Indep</b>).</dd> 
<dt><b>source</b></dt> 
<dd>Effectively ignored; generate build information with just the unqualified build dependencies (<b>Build-Depends</b>).</dd> 
<dt><b>binary</b></dt> 
<dd>Generate build information with all three types of build dependencies. This is an alias for <b>any,all</b>.</dd> 
<dt><b>full</b></dt> 
<dd>Generate build information with all three types of build dependencies. This is an alias for <b>any,all,source</b>, and the same as the default case when no build option is specified.</dd>
</dl> 
<dl> 
<dt><b>-c</b><i>controlfile</i></dt> 
<dd>Specifies the main source control file to read information from. The default is <b>debian/control</b>.</dd> 
<dt><b>-l</b><i>changelog-file</i></dt> 
<dd>Specifies the changelog file to read information from. The default is <b>debian/changelog</b>.</dd> 
<dt><b>-f</b><i>files-list-file</i></dt> 
<dd>Specifies where is the list of files that have been produced by the build, rather than using <b>debian/files</b>.</dd> 
<dt><b>-F</b><i>changelog-format</i></dt> 
<dd>Specifies the format of the changelog. See <b><a href="/docs/linux/man/1-dpkg-parsechangelog/">dpkg-parsechangelog</a></b>(1) for information about alternative formats.</dd> 
<dt><b>-O</b>[<i>filename</i>]</dt> 
<dd>Print the buildinfo file to standard output (or <i>filename</i> if specified) rather than to <i>dir</i><b>/</b><i>source-name</i><b>_</b><i>binary-version</i><b>_</b><i>arch</i><b>.buildinfo</b> (where <i>dir</i> is <b>..</b> by default or <i>upload-files-dir</i> if <b>-u</b> was used).</dd> 
<dt><b>-u</b><i>upload-files-dir</i></dt> 
<dd>Look for the files to be uploaded in <i>upload-files-dir</i> rather than <b>..</b> (<b>dpkg-genbuildinfo</b> needs to find these files so that it can include their sizes and checksums in the <b>.buildinfo</b> file).</dd> 
<dt><b>--always-include-kernel</b></dt> 
<dd>By default, the <b>Build-Kernel-Version</b> field will not be written out. <p>Specify this option (since dpkg 1.19.0) to always write a <b>Build-Kernel-Version</b> field when generating the <b>.buildinfo</b>.</p> </dd> 
<dt><b>--always-include-path</b></dt> 
<dd>By default, the <b>Build-Path</b> field will only be written if the current directory starts with an allowed pattern. <p>On Debian and derivatives the pattern matches on <b>/build/</b> at the start of the pathname.</p> <p>Specify this option to always write a <b>Build-Path</b> field when generating the <b>.buildinfo</b>.</p> </dd> 
<dt><b>--admindir=</b><i>dir</i></dt> 
<dd>Change the location of the <b>dpkg</b> database. The default location is <i>/var/lib/dpkg</i>.</dd> 
<dt><b>-q</b></dt> 
<dd><b>dpkg-genbuildinfo</b> might produce informative messages on standard error. <b>-q</b> suppresses these messages.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DEB_BUILD_OPTIONS</b></dt> 
<dd>This variable can be used to enable or disable various features that affect the information included in the .buildinfo file, via the <b>buildinfo</b> option (since dpkg 1.18.19). This option contains a comma-separated list of features, prefixed with the ‘<b>+</b>’ or ‘<b>-</b>’ modifiers, to denote whether to enable or disable them. The special feature “<b>all</b>” can be used to enable or disable all other features. The feature “<b>path</b>” controls whether to unconditionally include the <b>Build-Path</b> field.</dd> 
<dt><b>DEB_BUILD_PROFILES</b></dt> 
<dd>If set, it will be used as the active build profile(s) to use when generating the .buildinfo file. It is a space separated list of profile names.</dd> 
<dt><b>DEB_BUILD_ARCH</b></dt> 
<dd>Sets the build architecture. This affects the value for the <b>Build-Architecture</b> field, and the check for the cross-compilation mode.</dd> 
<dt><b>DEB_HOST_ARCH</b></dt> 
<dd>Sets the host architecture. This affects the filename used for the .buildinfo file, and the check for the cross-compilation mode.</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.19.0). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>debian/files</b></dt> 
<dd>The list of generated files. <b>dpkg-genbuildinfo</b> reads the data here when producing a <b>.buildinfo</b> file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb-buildinfo/">deb-buildinfo</a></b>(5).</p>
