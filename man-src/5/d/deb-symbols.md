---
title: "deb-symbols(5)"
name: "deb-symbols"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-symbols/"
description: "deb-symbols – Debian's extended shared library information file"
---

<p>deb-symbols – Debian's extended shared library information file</p> <h2>SYNOPSIS</h2>
<pre><code>DEBIAN/symbols</code></pre><h2>DESCRIPTION</h2>
<p>The symbol files are shipped in Debian binary packages, and its format is a subset of the template symbol files used by <b><a href="/docs/linux/man/1-dpkg-gensymbols/">dpkg-gensymbols</a></b>(1) in Debian source packages, see <b><a href="/docs/linux/man/5-deb-src-symbols/">deb-src-symbols</a></b>(5).</p>
<p>The format for an extended shared library dependency information entry in these files is:</p>
<p> <br/> <i>library-soname</i> <i>main-dependency-template</i> <br/> [| <i>alternative-dependency-template</i>] <br/> [...] <br/> [* <i>field-name</i>: <i>field-value</i>] <br/> [...] <br/> <i>symbol</i> <i>minimal-version</i> [<i>id-of-dependency-template</i>]</p>
<p>The <i>library-soname</i> is exactly the value of the SONAME field as exported by <b><a href="/docs/linux/man/1-objdump/">objdump</a></b>(1). A <i>dependency-template</i> is a dependency where <i>#MINVER#</i> is dynamically replaced either by a version check like “(&gt;= <i>minimal-version</i>)” or by nothing (if an unversioned dependency is deemed sufficient).</p>
<p>Each exported <i>symbol</i> (listed as <i>name</i>@<i>version</i>, with <i>version</i> being “Base” if the library is not versioned) is associated to a <i>minimal-version</i> of its dependency template (the main dependency template is always used and will end up being combined with the dependency template referenced by <i>id-of-dependency-template</i> if present). The first alternative dependency template is numbered 1, the second one 2, etc. Each column is separated by exactly a single whitespace.</p>
<p>Each entry for a library can also have some fields of meta-information. Those fields are stored on lines starting with an asterisk. Currently, the only valid fields are:</p>
<dl> 
<dt><b>Build-Depends-Package</b></dt> 
<dd>It indicates the name of the “-dev” package associated to the library and is used by <b>dpkg-shlibdeps</b> to make sure that the dependency generated is at least as strict as the corresponding build dependency (since dpkg 1.14.13).</dd> 
<dt><b>Build-Depends-Packages</b></dt> 
<dd>The same as <b>Build-Depends-Package</b> but accepts a comma-separated list of package names (since dpkg 1.20.0). This field will override any <b>Build-Depends-Package</b> field present, and is mostly useful with “-dev” packages and metapackages depending on these, say for a transition period.</dd> 
<dt><b>Allow-Internal-Symbol-Groups</b></dt> 
<dd>It indicates what internal symbol groups should be ignored, as a whitespace separated list, so that the symbols contained in those groups get included in the output file (since dpkg 1.20.1). This should only be necessary for toolchain packages providing those internal symbols. The available groups are system dependent, for ELF and GNU-based systems these are <b>aeabi</b> and <b>gomp</b>.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Simple symbols file</h3>
<pre> libftp.so.3 libftp3 #MINVER#
  DefaultNetbuf@Base 3.1-1-6
  FtpAccess@Base 3.1-1-6
  [...]
</pre> <h3>Advanced symbols file</h3>
<pre> libGL.so.1 libgl1
 | libgl1-mesa-glx #MINVER#
 * Build-Depends-Package: libgl1-mesa-dev
  publicGlSymbol@Base 6.3-1
  [...]
  implementationSpecificSymbol@Base 6.5.2-7 1
  [...]
</pre> <h2>SEE ALSO</h2>
<p>&lt;https://wiki.debian.org/Projects/ImprovedDpkgShlibdeps&gt;, <b><a href="/docs/linux/man/5-deb-src-symbols/">deb-src-symbols</a></b>(5), <b><a href="/docs/linux/man/1-dpkg-shlibdeps/">dpkg-shlibdeps</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-gensymbols/">dpkg-gensymbols</a></b>(1).</p>
