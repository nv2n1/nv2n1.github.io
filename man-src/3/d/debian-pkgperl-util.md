---
title: "Debian::PkgPerl::Util(3)"
name: "debian-pkgperl-util"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-pkgperl-util/"
description: "Debian::PkgPerl::Util – utility functions for PkgPerl tools"
---

<p>Debian::PkgPerl::Util – utility functions for PkgPerl tools</p> <h2>SYNOPSIS</h2>
<pre><code> use Debian::PkgPerl::Util;
 ...
 $dep = "$dep &lt;!nocheck&gt;"
     unless Debian::PkgPerl::Util-&gt;probable_build_dependency($pkg);
 $cachefile = Debian::PkgPerl::Util-&gt;download_and_cache_file(
     "https://example.com/foo.txt",
     "bla.txt",
     86400
 );</code></pre><h2>DESCRIPTION</h2>
<p><b>Debian::PkgPerl::Util</b> contains some utility functions for PkgPerl tools.</p> <h2>METHODS</h2>
<dl> 
<dt><b>probable_build_dependency</b>(<i>package name</i>)</dt> 
<dd>Returns true if the package name is likely to be used for building, and not only at runtime or only for testing.</dd> 
<dt><b>download_and_cache_file</b>(<i>URL</i>, <i>local filename</i>, <i>expiration time in seconds</i>)</dt> 
<dd>Helper function to download a file from <i>URL</i> and save it in <i>$ENV</i><i>{XDG_CACHE_HOME}/pkg-perl-tools/</i> (or <i></i><i>$ENV</i><i>{HOME}/.cache/pkg-perl-tools/</i>) as <i>filename</i>, unless the file already exists and is younger than <i>expiration time</i> in seconds. <p>Returns the full filename as a string.</p> </dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>Copyright 2022-2023 gregor herrmann gregoa@debian.org</dt> 
 
<dt>Copyright 2022 Damyan Ivanov dmn@debian.org</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
