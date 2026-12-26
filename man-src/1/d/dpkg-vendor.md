---

title: "dpkg-vendor(1)"
name: "dpkg-vendor"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-vendor/"
description: "dpkg-vendor – queries information about distribution vendors"
---

<p>dpkg-vendor – queries information about distribution vendors</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-vendor [option...] command</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-vendor</b> is a tool to query information about vendors listed in <b>/etc/dpkg/origins</b>. <b>/etc/dpkg/origins/default</b> contains information about the current vendor.</p>
<p>The origin files provide metadata about specific vendors, such as their URL or where to file bug reports, and are usually used both to determine the behavior of tools and resulting contents during package builds targeting a specific vendor, and to describe the provenance of packages.</p>
<p>Packages can explicitly declare their vendor by including an <b>Origin</b> field, otherwise the vendor for a package without such field is assumed to be the one pointed to by the <i>default</i> origin symbolic link.</p>
<p>The <i>default</i> symbolic link is also used to denote the origin of the current installation managed by <b>dpkg</b>, be that a full distribution or an overlay on top of an existing base system that contains either no packaging system or a native one.</p>
<p>This program was introduced in dpkg 1.15.1.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>--is</b> <i>vendor</i></dt> 
<dd>Exits with <b>0</b> if the current vendor is <i>vendor</i>. Otherwise exits with <b>1</b>.</dd> 
<dt><b>--derives-from</b> <i>vendor</i></dt> 
<dd>Exits with <b>0</b> if the current vendor distribution is a derivative of <i>vendor</i>, otherwise exits with <b>1</b>. It uses the <b>Parent</b> field to browse all ancestors of the current vendor.</dd> 
<dt><b>--query</b> <i>field</i></dt> 
<dd>Print on standard output the value of the vendor-specific <i>field</i> for the current vendor.</dd> 
<dt><b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--vendor</b> <i>vendor</i></dt> 
<dd>Assumes the current vendor is <i>vendor</i> instead of discovering it with the <b>DEB_VENDOR</b> environment variable or <b>/etc/dpkg/origins/default</b>.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DEB_VENDOR</b></dt> 
<dd>This setting defines the current vendor. If not set, it will discover the current vendor by reading <b>/etc/dpkg/origins/default</b>.</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.19.0). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl> <h2>FILES</h2> <h3>Packaging support</h3>
<dl> 
<dt><b>/usr/share/dpkg/vendor.mk</b></dt> 
<dd>Makefile snippet that sets the current vendor and its parent into variables, and provides make macros to check for derivatives (since dpkg 1.16.1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb-origin/">deb-origin</a></b>(5).</p>
