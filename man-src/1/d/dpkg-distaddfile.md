---

title: "dpkg-distaddfile(1)"
name: "dpkg-distaddfile"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-distaddfile/"
description: "dpkg-distaddfile – add entries to debian/files"
---

<p>dpkg-distaddfile – add entries to debian/files</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-distaddfile [option...] filename section priority</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-distaddfile</b> adds an entry for a named file to <b>debian/files</b>.</p>
<p>It takes three non-option arguments, the filename and the section and priority for the <b>.changes</b> file.</p>
<p>The filename should be specified relative to the directory where <b>dpkg-genchanges</b> will expect to find the files, usually <b>..</b>, rather than being a pathname relative to the current directory when <b>dpkg-distaddfile</b> is run.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i>files-list-file</i></dt> 
<dd>Read or write the list of files to be uploaded here, rather than using <b>debian/files</b>.</dd> 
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
</dl> <h2>FILES</h2>
<dl> 
<dt><b>debian/files</b></dt> 
<dd>The list of generated files which are part of the upload being prepared. <b>dpkg-distaddfile</b> can be used to add additional files.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb-src-files/">deb-src-files</a></b>(5).</p>
