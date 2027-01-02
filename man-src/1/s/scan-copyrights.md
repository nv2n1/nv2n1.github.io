---
title: "scan-copyrights(1)"
name: "scan-copyrights"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scan-copyrights/"
description: "scan-copyrights – Scan source file and print lines for debian/copyright files"
---

<p>scan-copyrights – Scan source file and print lines for debian/copyright files</p> <h2>SYNOPSIS</h2>
<pre><code>  # in source package directory
  scan-copyrights &gt; debian/copyright.new
  meld debian/copyright{,.new}</code></pre><h2>DESCRIPTION</h2>
<p>This commands use &quot;licensecheck&quot; command to scan license and copyright information from source files. The output of licensecheck is parsed to generate the Files information of &quot;debian/copyright&quot; files according to Debian specifications &lt;https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/&gt;</p> <h2>Tweaking results</h2>
<p>Results can be tweaked either by:</p>
<ul> <li>Changing the list of files to scan or ignore. (By default, licensecheck will decide which file to scan or not.) See &quot;Selecting or ignoring files to scan&quot; in Dpkg::Copyright::Scanner</li> <li>Specifying information for individual files or directories, such as copyright values, or to skip this file. See &quot;Filling the blanks&quot; in Dpkg::Copyright::Scanner.</li> <li>Tweaking the copyright entries created by grouping and coaslescing information. See &quot;Tweak copyright entries&quot; in Dpkg::Copyright.</li>
</ul> <h2>BUGS</h2> <h3>Reliability</h3>
<p>Extracting license and copyright data from unstructured comments is not reliable. User must check manually the files when no copyright info is found or when the license is unknown.</p>
<p>The required changes can be stored in &quot;debian/fill.copyright.blanks.yml&quot; so that future runs of scan-copyrights will be more accurate. Please see &quot;Filling the blanks&quot; in Dpkg::Copyright::Scanner for instructions to write this file.</p> <h3>Extracting information from Cargo.toml</h3>
<p>Copyright and information is extracted from &quot;Cargo.toml&quot; files, but Cargo workspace information is ignored. The command &quot;cargo metadata&quot; cannot be used as it produces information for packages, whereas &quot;debian/copyright&quot; expects information for files.</p> <h3>Corrupted package.json or toml files</h3>
<p>Some packages contain test file with invalid &quot;package.json&quot; or &quot;Cargo.toml&quot; files. &quot;scan-copyright&quot; cannot deal with them and you must tell &quot;scan-copyright&quot; to skip these files. See &quot;Selecting or ignoring files to scan&quot; in Dpkg::Copyright::Scanner for details.</p> <h2>Examples</h2>
<p>In pan source directory:</p>

<pre> $ scan-copyright
 no info for ./uulib/fptools.h, check manually this file
 no info for ./uulib/fptools.c, check manually this file
 no info for ./uulib/uustring.h, check manually this file
 no info for ./uulib/crc32.h, check manually this file
 no info for ./pan/data/defgroup.h, check manually this file
 no info for ./pan/general/time-elapsed.h, check manually this file
 [ snip ]
 Files: *
 Copyright: 1994-2001, by Frank Pilhofer.
 License: GPL-2+
 Files: pan/*
 Copyright: 2002-2006, Charles Kerr &lt;charles@rebelbase.com&gt;
 License: GPL-2
 Files: pan/data/cert-store.cc
 Copyright: 2011, Heinrich Muller &lt;henmull@src.gnome.org&gt;
   2002-2006, Charles Kerr &lt;charles@rebelbase.com&gt;
 License: GPL-2
 Files: pan/data/cert-store.h
 Copyright: 2002-2006, Charles Kerr &lt;charles@rebelbase.com&gt;
   2011, Heinrich Muller &lt;henmull@src.gnome.org&gt;
 License: GPL-2
 [ snip ]
</pre> <h2>SUPPORT</h2>
<p>For support, please contact the author.</p> <h2>SEE ALSO</h2>
<p>licensecheck, &quot;licensecheck2dep5&quot; from &quot;cdbs&quot; package</p> <h2>AUTHOR</h2>
<p>Dominique Dumont &lt;dod@debian.org&gt;</p>
