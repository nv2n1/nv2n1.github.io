---
title: "pkgkde-gensymbols(1)"
name: "pkgkde-gensymbols"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgkde-gensymbols/"
description: "pkgkde-gensymbols – a helper tool for Debian pkg-kde symbols files."
---

<p><b>pkgkde-gensymbols</b> - a helper tool for Debian pkg-kde symbols files.</p> <h2>SYNOPSIS</h2>
<pre><code>pkgkde-gensymbols [</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgkde-gensymbols</b> is a wrapper around dpkg-gensymbols that provides additional support for tracking C++ symbols such as template instantiated symbols. See <b><a href="/docs/linux/man/1-dpkg-gensymbols/">dpkg-gensymbols</a></b>(1) for more information about maintaining symbols files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-P</b><i>package-build-dir</i></dt> 
<dd>Scan <i>package-build-dir</i> instead of debian/tmp.</dd> 
<dt><b>-p</b><i>package</i></dt> 
<dd>Define the package name. Required if more than one binary package is listed in debian/control (or if there's no debian/control file).</dd> 
<dt><b>-v</b><i>version</i></dt> 
<dd>Define the package version. Defaults to the version extracted from debian/changelog. Required if called outside of a source package tree.</dd> 
<dt><b>-e</b><i>library-file</i></dt> 
<dd>Only analyze libraries explicitly listed instead of finding all public libraries. You can use shell patterns used for pathname expansions (see the <b>File::Glob</b>(3perl) manual page for details) in <i>library-file</i> to match multiple libraries with a single argument (otherwise you need multiple <b>-e</b>).</dd> 
<dt><b>-I</b><i>filename</i></dt> 
<dd>Use <i>filename</i> as reference file to generate the symbols file that is integrated in the package itself.</dd> 
<dt><b>-O</b>[<i>filename</i>]</dt> 
<dd>Print the generated symbols file to standard output or to <i>filename</i> if specified, rather than to <b>debian/tmp/DEBIAN/symbols</b> (or <i>package-build-dir</i><b>/DEBIAN/symbols</b> if <b>-P</b> was used). If <i>filename</i> is pre-existing, its contents are used as basis for the generated symbols file. You can use this feature to update a symbols file so that it matches a newer upstream version of your library.</dd> 
<dt><b>-t</b></dt> 
<dd>Write the symbol file in template mode rather than the format compatible with <b><a href="/docs/linux/man/5-deb-symbols/">deb-symbols</a></b>(5). The main difference is that in the template mode symbol names and tags are written in their original form contrary to the post-processed symbol names with tags stripped in the compatibility mode. Moreover, some symbols might be omitted when writing a standard <b><a href="/docs/linux/man/5-deb-symbols/">deb-symbols</a></b>(5) file (according to the tag processing rules) while all symbols are always written to the symbol file template.</dd> 
<dt><b>-c</b><i>[0-4]</i></dt> 
<dd>Define the checks to do when comparing the generated symbols file with the template file used as starting point. By default the level is 1. Increasing levels do more checks and include all checks of lower levels. Level 0 never fails. Level 1 fails if some symbols have disappeared. Level 2 fails if some new symbols have been introduced. Level 3 fails if some libraries have disappeared. Level 4 fails if some libraries have been introduced. <p>This value can be overridden by the environment variable <b>DPKG_GENSYMBOLS_CHECK_LEVEL</b>.</p> </dd> 
<dt><b>-q</b></dt> 
<dd>Keep quiet and never generate a diff between generated symbols file and the template file used as starting point or show any warnings about new/lost libraries or new/lost symbols. This option only disables informational output but not the checks themselves (see <b>-c</b> option).</dd> 
<dt><b>-a</b><i>arch</i></dt> 
<dd>Assume <i>arch</i> as host architecture when processing symbol files. Use this option to generate a symbol file or diff for any architecture provided its binaries are already available.</dd> 
<dt><b>-d</b></dt> 
<dd>Enable debug mode. Numerous messages are displayed to explain what <b>dpkg-gensymbols</b> does.</dd> 
<dt><b>-V</b></dt> 
<dd>Enable verbose mode. The generated symbols file contains deprecated symbols as comments. Furthermore in template mode, pattern symbols are followed by comments listing real symbols that have matched the pattern.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>NOTES</h2>
<p>This man page was based on the pkg-kde symbols file help page and the <b><a href="/docs/linux/man/1-dpkg-gensymbols/">dpkg-gensymbols</a></b>(1) man page.</p> <h2>SEE ALSO</h2>
<p><b>https://qt-kde-team.pages.debian.net/symbolfiles.html</b> <br/> <b>https://people.redhat.com/drepper/symbol-versioning</b> <br/> <b>https://people.redhat.com/drepper/goodpractice.pdf</b> <br/> <b>https://people.redhat.com/drepper/dsohowto.pdf</b> <br/> <b><a href="/docs/linux/man/1-dpkg-gensymbols/">dpkg-gensymbols</a></b>(1), <b><a href="/docs/linux/man/5-deb-symbols/">deb-symbols</a></b>(5), <b><a href="/docs/linux/man/1-dpkg-shlibdeps/">dpkg-shlibdeps</a></b>(1).</p>
