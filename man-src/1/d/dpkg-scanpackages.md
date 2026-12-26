---

title: "dpkg-scanpackages(1)"
name: "dpkg-scanpackages"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-scanpackages/"
description: "dpkg-scanpackages – create Packages index files"
---

<p>dpkg-scanpackages – create Packages index files</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-scanpackages [option...] binary-path [override-file [path-prefix]] &gt; Packages</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-scanpackages</b> sorts through a tree of Debian binary packages and creates a Packages file, used by <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8), <b><a href="/docs/linux/man/1-dselect/">dselect</a></b>(1), etc, to tell the user what packages are available for installation. These Packages files are the same as those found on Debian archive sites and media discs. You might use <b>dpkg-scanpackages</b> yourself if making a directory of local packages to install on a cluster of machines.</p>
<p><b>Note</b>: If you want to access the generated Packages file with <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) you will probably need to compress the file with <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1) (generating a Packages.xz file), <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1) (generating a Packages.bz2 file) or <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) (generating a Packages.gz file). <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) ignores uncompressed Packages files except on local access (i.e. <b>file://</b> sources).</p>
<p><i>binary-path</i> is the name of the tree of the binary packages to process (for example, <b>contrib/binary-i386</b>). It is best to make this relative to the root of the Debian archive, because every Filename field in the new Packages file will start with this string.</p>
<p><i>override-file</i> is the name of a file to read which contains information about how the package fits into the distribution (the file can be compressed since dpkg 1.15.5); see <b><a href="/docs/linux/man/5-deb-override/">deb-override</a></b>(5).</p>
<p><i>path-prefix</i> is an optional string to be prepended to the Filename fields.</p>
<p>If more than one version of a package is found only the newest one is included in the output. If they have the same version and only differ in architecture only the first one found is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--type</b> <i>type</i></dt> 
<dd>Scan for *.<i>type</i> packages, instead of *.deb.</dd> 
<dt><b>-e</b>, <b>--extra-override</b> <i>file</i></dt> 
<dd>Scan <i>file</i> to find supplementary overrides (the file can be compressed since dpkg 1.15.5). See <b><a href="/docs/linux/man/5-deb-extra-override/">deb-extra-override</a></b>(5) for more information on its format.</dd> 
<dt><b>-a</b>, <b>--arch</b> <i>arch</i></dt> 
<dd>Use a pattern consisting of <i>*_all.deb</i> and <i>*_arch.deb</i>, or <i>*_arch.deb</i> if <b>--no-implicit-arch</b> has been specified, instead of scanning for all debs.</dd> 
<dt><b>--no-implicit-arch</b></dt> 
<dd>Do not implicitly add architecture <b>all</b> binary packages when specifying <b>--arch</b>. <p>Supported since dpkg 1.23.6.</p> </dd> 
<dt><b>-h</b>, <b>--hash</b> <i>hash-list</i></dt> 
<dd>Only generate file hashes for the comma-specified list specified (since dpkg 1.17.14). The default is to generate all currently supported hashes. Supported values: <b>md5</b>, <b>sha1</b>, <b>sha256</b>.</dd> 
<dt><b>-m</b>, <b>--multiversion</b></dt> 
<dd>Include all found packages in the output.</dd> 
<dt><b>-M</b>, <b>--medium</b> <i>id-string</i></dt> 
<dd>Add an <b>X-Medium</b> field containing the value <i>id-string</i> (since dpkg 1.15.5). This field is required if you want to generate <b>Packages.cd</b> files for use by the <b>media</b> access method of <b>dselect</b>.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.19.0). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>dpkg-scanpackages</b> outputs the usual self-explanatory errors. It also warns about packages that are in the wrong subdirectory, are duplicated, have a Filename field in their control file, are missing from the override file, or have maintainer substitutions which do not take effect.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b><a href="/docs/linux/man/1-dselect/">dselect</a></b>(1), <b><a href="/docs/linux/man/5-deb-override/">deb-override</a></b>(5), <b><a href="/docs/linux/man/5-deb-extra-override/">deb-extra-override</a></b>(5), <b><a href="/docs/linux/man/1-dpkg-scansources/">dpkg-scansources</a></b>(1).</p>
