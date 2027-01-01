---
title: "rpm-manifest(5)"
name: "rpm-manifest"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rpm-manifest/"
description: "rpm-manifest – rpm package manifest file format"
---

<p><b>rpm-manifest</b> - rpm package manifest file format</p> <h2>SYNOPSIS</h2>
<p>GLOB ...</p><p># COMMENT</p><h2>DESCRIPTION</h2>
<p>RPM package manifest files are plaintext files containing one or more <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) entries that are expected to match either RPM package files or other package manifests.</p>
<p>Package manifests can be used as a way to document installation of large package sets in an RPM-native way, without having to set up repositories and configure external dependency resolver programs to use them. For end-user purposes manifests are clumsy, but for example to quickly install a base image from a pre-determined set of package versions from local directory, a manifest may well be easier and faster than using a depsolver for the task. A manifest can be also used to work around command line length limitations.</p>
<p>Relative globs are interpreted relative to the user's current directory. Multiple globs per line are permitted, but for readability it's recommended to use one per line instead.</p>
<p>Lines beginning with <b>#</b> are considered comments. Empty lines and lines consisting of only whitespace are ignored.</p> <h2>EXAMPLES</h2> <h3>Example 1. Manifest of all myproj-1.0 releases and their dependencies</h3> <pre>/mnt/myproj/rpm/myproj-1.0-*.x86_64.rpm
/mnt/deplib/rpm/mylib-2.1-*.x86_64.rpm</pre> <h3>Example 2. Manifest of all noarch packages in the default <a href="/docs/linux/man/1-rpmbuild/">rpmbuild</a>(1) location</h3> <pre>~/rpmbuild/RPMS/noarch/*.rpm</pre> <h3>Example 3. Manifest as a simple base image</h3>
<p>Create a manifest called <b>mymanifest.mft</b> of currently installed packages, assuming a base path of <b>/mnt/Packages</b> for the RPM package files, and install it to an alternative system root at <b>/srv/test</b>:</p>
 <pre>rpm -qa --qf '/mnt/Packages/%{nevra}.rpm\n' &gt; mymanifest.mft
rpm -Uv --root /srv/test mymanifest.mft</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) <b>rpm-common</b>(8)</p>
