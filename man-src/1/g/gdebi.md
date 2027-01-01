---

title: "gdebi(1)"
name: "gdebi"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdebi/"
description: "gdebi – Simple tool to install deb files"
---

<p>gdebi – Simple tool to install deb files</p> <h2>SYNOPSIS</h2>
<pre><code>gdebi [package.deb]...</code></pre><h2>DESCRIPTION</h2>
<p>gdebi lets you install local deb packages resolving and installing its dependencies. apt does the same, but only for remote (http, ftp) located packages. It can also resolve build-depends of debian/control files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>--n</b>, <b>--non-interactive</b></dt> 
<dd>Run non-interactive (dangerous!).</dd> 
<dt><b>--o</b> <i>APT_OPTS</i>, <b>--option=</b><i>APT_OPTS</i></dt> 
<dd>Set an APT configuration option.</dd> 
<dt><b>--q</b>, <b>--quiet</b></dt> 
<dd>Do not show progress information.</dd> 
<dt><b>--apt-line</b></dt> 
<dd>Simulate only and print a apt-get install compatible line to stderr.</dd> 
<dt><b>--root=</b><i>ROOTDIR</i></dt> 
<dd>Use alternative root dir.</dd>
</dl> <h2>EXAMPLES</h2> <pre>gdebi foo_1.0_all.deb
gdebi foo-1.0/debian/control</pre>  <h2>SEE ALSO</h2>
<p>Homepage: &lt;https://launchpad.net/gdebi/&gt;</p> <h2>AUTHOR</h2>
<p>This manual page was written by Gustavo Franco &lt;stratus@debian.org&gt; and Kartik Mistry &lt;kartik@debian.org&gt;, for the Debian project (but may be used by others).</p>
