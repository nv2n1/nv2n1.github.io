---
title: "debrebuild(1)"
name: "debrebuild"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debrebuild/"
description: "debrebuild – use a buildinfo file and snapshot.d.o to recreate binary packages"
---

<p>debrebuild – use a buildinfo file and snapshot.d.o to recreate binary packages</p> <h2>SYNOPSIS</h2>
<pre><code>debrebuild [options] &lt;buildinfo&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>debrebuild &lt;--help|-h&gt;</dd>
</dl>
<p>Given a buildinfo file, builds the referenced source package in an environment documented in the provided buildinfo file. The build can be performed by sbuild or other builders in a chroot environment created by debootsnap. The generated artifacts will be verified against the hashes from the buildinfo file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show this help and exit</dd> 
<dt><b>--[no-]respect-build-path</b></dt> 
<dd>Whether to setup the build to use the Build-Path from the provided .buildinfo file.</dd> 
<dt><b>--buildresult</b></dt> 
<dd>Directory for the build artifacts (default: ./)</dd> 
<dt><b>--cache</b>=<i>PATH</i></dt> 
<dd>Directory for caching of downloaded .deb packages. If empty or omitted, a temporary directory is used and discarded afterwards.</dd> 
<dt><b>--builder</b>=<i>BUILDER</i></dt> 
<dd>Which building software should be used. Possible values are none, sbuild, mmdebstrap, dpkg and sbuild+unshare. The default is none. See section BUILDER for details.</dd>
</dl>
<p>Note: debrebuild can parse buildinfo files with and without a GPG signature. However, the signature (if present) is discarded as debrebuild does not support verifying it. If the authenticity or integrity of the buildinfo files are important to you, checking these need to be done before invoking debrebuild, for example by using dscverify.</p>
<p>EXAMPLES</p>
<dl> 
 
<dd>$ debrebuild --buildresult=./artifacts --builder=mmdebstrap hello_2.10-2_amd64.buildinfo</dd>
</dl>
<p>BUILDERS</p>
<p>debrebuild can use different backends to perform the actual package rebuild. The desired backend is chosen using the <b>--builder</b> option. The default is &quot;none&quot;.</p>
<dl> 
<dt>none</dt> 
<dd>Dry-run mode. No build is performed.</dd> 
<dt>sbuild</dt> 
<dd>Use sbuild to build the package. This requires sbuild to be setup with schroot chroots of Debian stable distributions.</dd> 
<dt>mmdebstrap</dt> 
<dd>Use mmdebstrap to build the package. This requires no setup and no superuser privileges.</dd> 
<dt>dpkg</dt> 
<dd>Directly run apt-get and dpkg-buildpackage on the current system without chroot. This requires root privileges.</dd> 
<dt>sbuild+unshare</dt> 
<dd>Use sbuild with the unshare backend. This will create the chroot and perform the build without superuser privileges and without any setup.</dd>
</dl>
<p>UNSHARE</p>
<p>Before kernel 5.10.1 or before Debian 11 (Bullseye), unprivileged user namespaces were disabled in Debian for security reasons. Refer to Debian bug #898446 for details. To enable user namespaces, run:</p>
<dl> 
 
<dd>$ sudo sysctl -w kernel.unprivileged_userns_clone=1</dd>
</dl>
<p>The sbuild+unshare builder requires and the mmdebstrap builder benefits from having unprivileged user namespaces activated. On Ubuntu they are enabled by default.</p>
<p>LIMITATIONS</p>
<p>Currently, the code assumes that all packages were at some point part of Debian unstable main. This fails for packages from Debian ports, packages from experimental as well as for locally built packages or packages from third party repositories. Enabling support for Debian ports and experimental is conceptually possible and only needs somebody implementing it.</p>
