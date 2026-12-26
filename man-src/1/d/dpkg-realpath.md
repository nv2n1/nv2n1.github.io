---

title: "dpkg-realpath(1)"
name: "dpkg-realpath"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-realpath/"
description: "dpkg-realpath – print the resolved pathname with DPKG_ROOT support"
---

<p>dpkg-realpath – print the resolved pathname with DPKG_ROOT support</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-realpath [option...] pathname</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-realpath</b> is a tool (since dpkg 1.20.1) to resolve a pathname, that takes the <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) root directory into account, either implicitly from the <b>DPKG_ROOT</b> environment variable or from the command-line <b>--root</b> or <b>--instdir</b> options, and returns an absolute <i>pathname</i> relative to the root directory. The root directory must not be prefixed to the <i>pathname</i> to be resolved.</p>
<p>This is intended to be used by other <b>dpkg</b> helpers, or by maintainer scripts instead of using <b><a href="/docs/linux/man/1-realpath/">realpath</a></b>(1) or <b><a href="/docs/linux/man/1-readlink/">readlink</a></b>(1) to canonicalize pathnames, as these latter commands do not support canonicalization relative to a different root than <i>/</i>.</p>
<p>This program was introduced in dpkg 1.20.1.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-z</b>, <b>--zero</b></dt> 
<dd>Use a NUL byte to end output lines instead of a new line character (since dpkg 1.20.6).</dd> 
<dt><b>--instdir</b> <i>directory</i></dt> 
 
<dt><b>--root</b> <i>directory</i></dt> 
<dd>Set the root directory to <i>directory</i>, which is the base directory that pathnames get canonicalized against. Defaults to «<b>/</b>» if <b>DPKG_ROOT</b> has not been set.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DPKG_ROOT</b></dt> 
<dd>If set and the <b>--instdir</b> or <b>--root</b> options have not been specified, it will be used as the filesystem root directory.</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode. The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.22.7). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-realpath/">realpath</a></b>(1), <b><a href="/docs/linux/man/1-readlink/">readlink</a></b>(1).</p>
