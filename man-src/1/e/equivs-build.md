---
title: "equivs-build(1)"
name: "equivs-build"
section: "1"
letter: "e"
url: "/docs/linux/man/1-equivs-build/"
description: "equivs-build – make a Debian package to register local software"
---

<p>equivs-build – make a Debian package to register local software</p> <h2>SYNOPSIS</h2>
<pre><code>equivs-build [--full|-f] [--source|-s] [--arch=foo|-a=foo] [--templates=bar|-t=bar] controlfile</code></pre><h2>DESCRIPTION</h2>
<p><b>equivs-build</b> is a program that creates Debian packages which can be used to inform dpkg about locally installed packages and their dependencies. Also empty packages that just require other packages can be created with equivs. These can be used as &quot;profile&quot; packages which just mark other ones for installation.</p>
<p>Please note that this is a crude hack and if thoughtlessly used, it might possibly do damage to your packaging system. And please note as well that using it is not the recommended way of dealing with broken dependencies. Better file a bug report instead.</p>
<p>The control file has a structure like the control files in &quot;real&quot; Debian packages, but it doesn't have to define all keys, as default values will be used if you omit one.</p>
<p>There are several additional fields that can be used:</p>
<dl> 
<dt>Changelog:</dt> 
<dd>File to be used as the changelog</dd> 
<dt>Version:</dt> 
<dd>If you don't use a local changelog, equivs will create a dummy one. As the version of the package is defined in the changelog, equivs will assume the version 1.0. With this field, you can set an explicit version.</dd> 
<dt>Readme:</dt> 
<dd>A file to be used as the <i>README.Debian</i> file. You can use the strings <b>@packagename</b><b>@</b> and <b></b><b>@depends</b><b>@</b> to insert the package name and the dependency information used.</dd> 
<dt>Copyright:</dt> 
<dd>The copyright file to by used. If omitted, the GPL 2 will be used.</dd> 
<dt>Preinst: Postinst: Prerm: Postrm:</dt> 
<dd>Maintainerscripts executed before/after installation/removal of the package. See the Debian developers reference for a description (package developers-reference).</dd> 
<dt>Multi-Arch:</dt> 
<dd>Field specifying multiarch dependency status. Used exactly as in 'real' packages. Foreign: Satisfies dependencies for all architectures Same: Satisfies dependencies only for the same architecture Allowed: Can act as either Foreign or Same, as specified in the dependency</dd> 
<dt>Extra-Files:</dt> 
<dd>A comma-separated list of files to copy to the <i>/usr/share/doc/packagename</i> directory.</dd> 
<dt>Files:</dt> 
<dd>Files to be copied into some directory of the created package. Each line contains a source filename and a destination directory, space-separated. As with other multi-line headers, all lines but the first must be indented. Example:  <pre>  Files: foo-cron /etc/cron.d/
   foo-cron-helper /usr/local/bin/
    </pre> </dd> 
<dt>Links:</dt> 
<dd>Links to be created in some directory of the created package. Each line contains two paths. The first is the path that the generated symlink points at; the second is the name of the symlink file (The same order as 'ln -s'). As with other multi-line headers, all lines but the first must be indented. Example:  <pre>  Links: /usr/aarch64-linux-gnu/lib/libfoo.so /usr/lib/aarch64-linux-gnu/libfoo.so
   /file/to/symlink/to  /symlink/file/name
    </pre> </dd> 
<dt>File:</dt> 
<dd>Files to be copied into some directory of the created package, specified inline in the source control file. The field syntax is the name of the files to be created, followed by lines indented by 1 space denoting file content; leading space will be trimmed. An octal file mode may be specified after the filename; it defaults to 644, and will be normalised to 644 or 755. Example:  <pre>  File: /usr/local/bin/true 755
   #!/bin/sh
   exit 0
    </pre> </dd>
</dl>
<p>See <i>/usr/share/doc/equivs/README.Debian</i> for more information.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--full | -f</dt> 
<dd>Do a complete build. <b>debuild</b> will be called, that is, a full package will be built and signed, suitable for upload to the Debian servers. <p>The ID used to signed is taken from, in that order, the user from the last entry of a supplied changelog, the Maintainer: field in the equivs control file, or the local username.</p> </dd> 
<dt>--source | -s</dt> 
<dd>Do a source build. <b>debuild</b> will be called, that is, a source package will be built and signed, suitable for upload to the Ubuntu PPA servers. <p>The ID used to signed is taken from, in that order, the user from the last entry of a supplied changelog, the Maintainer: field in the equivs control file, or the local username.</p> </dd> 
<dt>--arch | -a</dt> 
<dd>Build package for the specified architecture. Used e.g. for building packages for hurd under linux. <b>equivs-build</b> uses <b>dpkg-architecture</b> to provide this facility.</dd> 
<dt>--templates | -t</dt> 
<dd>Build package using alternative templates in the given directory. By default <b>equivs-build</b> uses template files from <b>/usr/share/equivs/template</b>. <p>Use with caution, this can break <b>equivs-build</b>.</p> </dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Distribution is subject to the GNU public licence version 2.</p> <h2>AUTHOR</h2>
<p>Martin Bialasinski &lt;martinb@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>equivs-control</b>(1), /usr/share/doc/equivs/README.Debian</p>
