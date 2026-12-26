---

title: "dpkg-scansources(1)"
name: "dpkg-scansources"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-scansources/"
description: "dpkg-scansources – create Sources index files"
---

<p>dpkg-scansources – create Sources index files</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-scansources [option...] binary-dir [override-file [path-prefix]] &gt; Sources</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-scansources</b> scans the given <i>binary-dir</i> for <i>.dsc</i> files. These are used to create a Debian source index, which is output to stdout.</p>
<p>The <i>override-file</i>, if given, is used to set priorities in the resulting index stanzas and to override the maintainer field given in the <i>.dsc</i> files. The file can be compressed (since dpkg 1.15.5). See <b><a href="/docs/linux/man/5-deb-override/">deb-override</a></b>(5) for the format of this file.</p>
<p><b>Note</b>: Since the override file is indexed by binary, not source packages, there's a bit of a problem here. The current implementation uses the highest priority of all the binary packages produced by a <i>.dsc</i> file for the priority of the source package, and the override entry for the first binary package listed in the <i>.dsc</i> file to modify maintainer information. This might change.</p>
<p>The <i>path-prefix</i>, if given, is prepended to the directory field in the generated source index. You generally use this to make the directory fields contain the path from the top of the Debian archive hierarchy.</p>
<p><b>Note</b>: If you want to access the generated Sources file with <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) you will probably need to compress the file with <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) (generating a Sources.gz file). <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) ignores uncompressed Sources files except on local access (i.e. <b>file://</b> sources).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--no-sort</b></dt> 
<dd>Do not sort the index stanzas. Normally they are sorted by source package name.</dd> 
<dt><b>-e</b>, <b>--extra-override</b> <i>file</i></dt> 
<dd>Scan <i>file</i> to find supplementary overrides (since dpkg 1.15.4; the file can be compressed since dpkg 1.15.5). See <b><a href="/docs/linux/man/5-deb-extra-override/">deb-extra-override</a></b>(5) for more information on its format.</dd> 
<dt><b>-s</b>, <b>--source-override</b> <i>file</i></dt> 
<dd>Use <i>file</i> as the source override file (the file can be compressed since dpkg 1.15.5). The default is the name of the override file you specified with <i>.src</i> appended. <p>The source override file is in a different format from the binary override file. It contains only two whitespace separated fields, the first is the source package name and the second is the section. Blank lines and comment lines are ignored in the normal manner. If a package appears in both files the source override takes precedence for setting the section.</p> </dd> 
<dt><b>--debug</b></dt> 
<dd>Turn debugging on.</dd> 
<dt><b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.19.0). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb-override/">deb-override</a></b>(5), <b><a href="/docs/linux/man/5-deb-extra-override/">deb-extra-override</a></b>(5), <b><a href="/docs/linux/man/1-dpkg-scanpackages/">dpkg-scanpackages</a></b>(1).</p>
