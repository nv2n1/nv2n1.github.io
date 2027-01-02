---
title: "debaux-build(1)"
name: "debaux-build"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debaux-build/"
description: "debaux-build – Debian package building script"
---

<p>debaux-build – Debian package building script</p> <h2>SYNOPSIS</h2>
<p>debaux-build [OPTIONS] DEBDIR [BUILDDIR SOURCEDIR]</p><p>debaux-build --cpan Net::Google</p><h2>VERSION</h2>
<p>0.1.11</p> <h2>DESCRIPTION</h2>
<p>debaux-build is a helper script for building Debian packages. Besides options it takes up to three parameters: DEBDIR, BUILDDIR, SOURCEDIR. DEBDIR is a required parameter.</p>
<p>If DEBDIR doesn't exist, debaux-build tries to download the package with apt-get source.</p>
<p>debaux-build applies all patches found in the DEBDIR subdirectory patches.</p>
<p>If no source tarball exist and the DEBDIR subdirectory sources exist, all files in this directory get packed and used as source tarball.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;--apt&quot;</dt> 
<dd>Forces apt-get source mode.</dd> 
<dt>&quot;--archive&quot;</dt> 
<dd>Specifies file name of source archive.</dd> 
<dt>&quot;--build-options&quot;</dt> 
<dd>Options passed to &quot;dpkg-buildpackage&quot;.</dd> 
<dt>&quot;--chroot=DIRECTORY&quot;</dt> 
<dd>Build package in a chroot environment.</dd> 
<dt>&quot;--cpan&quot;</dt> 
<dd>Download Perl module from CPAN and create necessary Debian packaging files. You need to have the dh-make Debian package installed in order to utilize this option.</dd> 
<dt>&quot;--empty&quot;</dt> 
<dd>Empty package (no source code archive). Intended to use for task packages.</dd> 
<dt>&quot;--env=NAME=VALUE&quot;</dt> 
<dd>Sets environment variable(s) for builds in chroot environments. <p>Example for using gcc-snapshot in a chroot containing Debian unstable (sid):</p> <p>&quot;--env='PATH=/usr/lib/gcc-snapshot/bin:$PATH' --env='LD_LIBRARY_PATH=/usr/lib/gcc-snapshot/lib:$LD_LIBRARY_PATH'&quot;</p> </dd> 
<dt>&quot;--epoch&quot;</dt> 
<dd>Specifies epoch for CPAN builds.</dd> 
<dt>&quot;--extra-sources&quot;</dt> 
<dd>Specifies a directory below DEBDIR which is copied to the build directory.</dd> 
<dt>&quot;-i, --install, --install=PACKAGE&quot;</dt> 
<dd>Install build package.</dd> 
<dt>&quot;-l, --lintian&quot;</dt> 
<dd>Run lintian on the source file and the generated packages.</dd> 
<dt>&quot;--make-archive&quot;</dt> 
<dd>Intended to use for native Debian packages. Specify the commands to build the archive here.</dd> 
<dt>&quot;--release&quot;</dt> 
<dd>The generated packages are targeted for official Debian packages.</dd> 
<dt>&quot;--rpm, --alien&quot;</dt> 
<dd>Convert generated packages into RPM packages by using &quot;alien&quot;.</dd> 
<dt>&quot;-s, --sign&quot;</dt> 
<dd>Sign source package and changelog.</dd> 
<dt>&quot;--skip-patches&quot;</dt> 
<dd>Don't apply patches from the patches directory and sources.diff file.</dd> 
<dt>&quot;--source-tree&quot;</dt> 
<dd>Instructs &quot;debaux-build&quot; to use the specified directory instead of an archive file.</dd> 
<dt>&quot;--stop-before-build&quot;</dt> 
<dd>Stop script before calling &quot;dpkg-buildpackage&quot;.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>&quot;debaux-build&quot; looks for the configuration file &quot;.debauxrc&quot; in the home directory and in the current directory and recognizes the following directives:</p>
<dl> 
<dt>&quot;debauxdir&quot; PACKAGE</dt> 
<dd>Used as &quot;DEBDIR&quot; for package if it is an existing directory. Considered before the &lt;debiandir&gt; directive.</dd> 
<dt>&quot;debiandir&quot;</dt> 
<dd>If the directory &quot;DEBDIR&quot; on the commandline doesn't exist, &quot;debaux-build&quot; appends &quot;DEBDIR&quot; to the specified directory and tries again.</dd> 
<dt>&quot;sourcedir&quot;</dt> 
<dd>Directory with the source archives. Can be overridden by the commandline parameter &quot;SOURCEDIR&quot;.</dd> 
<dt>&quot;source-tree&quot; PACKAGE</dt> 
<dd>Directory with the source code for PACKAGE.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dpkg</b>(8), <b><a href="/docs/linux/man/1-dpkg-source/">dpkg-source</a></b>(1), <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Stefan Hornburg (Racke) &lt;racke@linuxia.de&gt;.</p> <h2>LICENSE</h2>
<p>debaux-build comes with ABSOLUTELY NO WARRANTY. This is free software, and you are welcome to redistribute and modify it under the terms of the GNU General Public License.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000,2001,2002,2003,2004,2005,2006,2007,2008,2010 Stefan Hornburg (Racke) &lt;racke@linuxia.de&gt;.</p>
