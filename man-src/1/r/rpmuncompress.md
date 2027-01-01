---
title: "rpmuncompress(1)"
name: "rpmuncompress"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpmuncompress/"
description: "rpmuncompress – RPM utility for compressed files and archives"
---

<p><b>rpmuncompress</b> - RPM utility for compressed files and archives</p> <h2>SYNOPSIS</h2>
<p>rpmuncompress [options] FILE</p><p>rpmuncompress [options] [extract-options] {-x|--extract} ARCHIVE</p><h2>DESCRIPTION</h2>
<p><b>rpmuncompress</b> is a utility for transparently outputting compressed and uncompressed files, and extracting archives.</p>
<p>It's normally invoked internally by <b>rpmbuild</b>(1) to handle <b>%setup</b> and <b>%patch</b> related tasks in spec files, but can be useful manually invoked as well.</p> <h2>ARGUMENTS</h2>
<p><i>FILE</i></p>
<p>A regular file, optionally compressed.</p>
<p><i>ARCHIVE</i></p>
<p>A <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), <b><a href="/docs/linux/man/1-zip/">zip</a></b>(1), CAR or Ruby GEM file. <b>tar</b> archives may be compressed.</p> <h2>OPERATIONS</h2>
<p>By default, <b>rpmuncompress</b> outputs <i>FILE</i> to standard output similar to <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1), but transparently decompressing many popular compression formats, similar to <b><a href="/docs/linux/man/1-zcat/">zcat</a></b>(1).</p>
<p><b>-x</b>, <b>--extract</b></p>
<p>Extract the <i>ARCHIVE</i> passed as argument into the current directory, transparently uncompressing <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) archives if needed.</p> <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--dry-run</b></p>
<p>Output the shell command that would be executed without this option.</p>
<p>See <b>rpm-common</b>(8) for options common to all rpm executables.</p> <h2>EXTRACT OPTIONS</h2>
<p><b>-C</b> <i>PATH</i>, <b>--path</b>=<i>PATH</i></p>
<p>Extract into to <i>PATH</i> regardless of the archive's internal layout.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>rpmuncompress /tmp/3911.patch.gz | patch -p1</b></p>
<p>Uncompress and output <i>/tmp/3911.patch.gz</i>, similar to <b><a href="/docs/linux/man/1-zcat/">zcat</a></b>(1), and pipe to <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1).</p>
<p><b>rpmuncompress -x myproject.zip</b></p>
<p>Extract <i>myproject.zip</i> archive into the current directory.</p>
<p><b>rpmuncompress -x -C myproject myproject-1.0.7rc1.tar.gz</b></p>
<p>Uncompress and extract <i>myproject-1.0.7rc1.tar.gz</i> archive into <i>myproject</i> directory, regardless of it's internal structure.</p> <h2>SEE ALSO</h2>
<p><b>rpm-common</b>(8), <b>rpmbuild</b>(1), <b><a href="/docs/linux/man/3-popt/">popt</a></b>(3)</p>
<p><b>http://www.rpm.org/</b></p>
