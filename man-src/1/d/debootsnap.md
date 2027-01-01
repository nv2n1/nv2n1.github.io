---
title: "debootsnap(1)"
name: "debootsnap"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debootsnap/"
description: "debootsnap – create debian chroot using snapshot.debian.org"
---

<p>debootsnap – create debian chroot using snapshot.debian.org</p> <h2>DESCRIPTION</h2>
<p>usage: debootsnap [-h] [--architecture ARCHITECTURE] [--ignore-notfound]</p>
<dl> 
 
<dd>[--cache CACHE] [--port PORT] [--nocache] (<b>--buildinfo</b> BUILDINFO | <b>--packages</b> PACKAGES) [--sources-list-only | output]</dd>
</dl>
<p>Combines debootstrap and snapshot.debian.org to create a chroot tarball with exact package versions from the past either to reproduce bugs or to test source package reproducibility.</p>
<p>To obtain a list of packages run the following command on one machine:</p>
<dl> 
 
<dd>$ dpkg-query --showformat '${binary:Package}=${Version}\n' --show</dd>
</dl>
<p>And pass the output to debootsnap with the <b>--packages</b> argument. The result will be a chroot tarball with precisely the package versions as they were found on the system that ran dpkg-query.</p> <h3>positional arguments:</h3>
<dl> 
<dt>output</dt> 
<dd>path to output chroot tarball</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--architecture</b>, <b>--nativearch</b> ARCHITECTURE</dt> 
<dd>native architecture of the chroot. Ignored if <b>--buildinfo</b> is used. Foreign architectures are inferred from the package list. Not required if packages are architecture qualified.</dd> 
<dt><b>--ignore-notfound</b></dt> 
<dd>only warn about packages that cannot be found on snapshot.debian.org instead of exiting</dd> 
<dt><b>--cache</b> CACHE</dt> 
<dd>cache directory <b>--</b> by default $TMPDIR is used</dd> 
<dt><b>--port</b> PORT</dt> 
<dd>manually choose port number for the apt cache instead of automatically choosing a free port</dd> 
<dt><b>--nocache</b></dt> 
<dd>disable cache</dd> 
<dt><b>--buildinfo</b> BUILDINFO</dt> 
<dd>use packages from a buildinfo file. Read buildinfo file from standard input if value is &quot;-&quot;.</dd> 
<dt><b>--packages</b>, <b>--pkgs</b> PACKAGES</dt> 
<dd>list of packages, optional architecture and version, separated by comma or linebreak. Read list from standard input if value is &quot;-&quot;. Read list from a file if value starts with &quot;./&quot; or &quot;/&quot;. The option can be specified multiple times. Package name, version and architecture are separated by one or more characters that are not legal in the respective adjacent field. Leading and trailing illegal characters are allowed. Example: pkg1:arch=ver1,pkg2:arch=ver2</dd> 
<dt><b>--sources-list-only</b></dt> 
<dd>only query metasnap.debian.net and print the sources.list needed to create chroot and exit</dd>
</dl> <h2>EXAMPLES</h2>
<p>On one system run:</p>
<dl> 
 
<dd>$ dpkg-query --showformat '${binary:Package}=${Version}\n' --show &gt; pkglist</dd>
</dl>
<p>Then copy over &quot;pkglist&quot; and on another system run:</p>
<dl> 
 
<dd>$ debootsnap --pkgs=./pkglist &gt; ./chroot.tar</dd>
</dl>
<p>Or use a buildinfo file as input:</p>
<dl> 
 
<dd>$ debootsnap --buildinfo=./package.buildinfo &gt; ./chroot.tar</dd>
</dl>
<p>A tarball of a chroot with precisely the requested package versions then be found in the file `./chroot.tar`.</p>
