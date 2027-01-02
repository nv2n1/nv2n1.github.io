---
title: "acngfs(8)"
name: "acngfs"
section: "8"
letter: "a"
url: "/docs/linux/man/8-acngfs/"
description: "acngfs – Virtual file system for use with apt-cacher-ng"
---

<p><b>acngfs</b> - Virtual file system for use with apt-cacher-ng</p> <h2>SYNOPSIS</h2>
<pre><code>acngfs BaseURL MountPoint [ proxy=ProxyHost:ProxyPort ] [ cachedir=CachePath ] [ more_acng=settings] [FUSE Mount Options]</code></pre><h2>DESCRIPTION</h2>
<p>acngfs is a FUSE based filesystem which represents files downloadable via HTTP as part of a local filesystem. It has been developed for very specific purposes and is not intended to be a general purpose HTTP filesystem.</p>
<p>The main use case for <i>acngfs</i> is a situation where:</p>
<dl> 
<dt><b>•</b></dt> 
<dd>The files must not be stored on extra space on the user's system (e.g. because of insufficient disk space to make a temporary copy of downloaded files)</dd> 
<dt><b>•</b></dt> 
<dd>Local programs (e.g. apt, dpkg) need to read the packages from a local filesystem</dd> 
<dt><b>•</b></dt> 
<dd>When reading, certain files might need to be fetched in background (or updated) and this process needs to be triggered somehow</dd> 
<dt><b>•</b></dt> 
<dd>Network latency and speed are not relevant, e.g. accessing apt-cacher-ng via localhost connection</dd> 
<dt><b>•</b></dt> 
<dd>The proxy service can work efficiently with many requests for small data ranges (apt-cacher-ng, for example)</dd> 
<dt><b>•</b></dt> 
<dd>Pattern matching on paths is sufficient to distinguish file and directory names</dd>
</dl>
<p>If the apt-cacher-ng instance happens to run on the same system as acngfs or its cache repository is mounted via fast remote file system, this cache repository can be optionally specified as alternative source path. In this cache, acngfs will attempt to read files directly from this filesystem where possible, reducing network latency and avoiding additional load of apt-cacher-ng server. The directory levels of BaseURL and CachePath should match.</p> <h2>EXAMPLES</h2>
<p>Typical use may be to let apt/dpkg use package file like they are present on the local filesystem so there is no need to download them. In sources.list, the source appears as a file:/ type URL, like:</p>
<p><b>deb file:/var/local/acngfs_debian unstable main contrib</b></p>
<p>and the filesystem backend is prepared with a command like:</p>
<p><b>/usr/lib/apt-cacher-ng/acngfs http://ftp.uni-kl.de/debian proxy=cacheBox:3142 /var/local/acngfs_debian -o allow_root</b></p>
<p>or for a locally installed apt-cacher-ng with common Debian cache repository stored in /var/cache/apt-cacher-ng/debrep:</p>
<p><b>/usr/lib/apt-cacher-ng/acngfs http://ftp.uni-kl.de/debian /var/cache/apt-cacher-ng/debrep proxy=localhost:3142 cachedir=/var/local/acngfs_debian -o allow_root</b></p> <h2>OPTIONS</h2>
<p>The command-line options supported by <b>acngfs</b> are:</p>
<dl> 
<dt><b>BaseURL</b></dt> 
<dd>Remote mirror to be used as real source, like <b>http://ftp2.de.debian.org/debian</b>. NOTE: the mirror subdirectory part (like <b>debian</b>) should be added either to <b>BaseURL</b> or to the path in sources.list, not to both.</dd> 
<dt><b>ProxyURL</b></dt> 
<dd>Complete or simplified host and port specification of the proxy server, <b>http://localhost:3142</b>.</dd> 
<dt><b>CachePath</b></dt> 
<dd>Optional hint, a directory path pointing to the internal cache subdirectory of apt-cacher-ng where it stores data downloaded from <b>BaseURL</b>. For more details see <b>apt-cacher-ng</b> manual, chapter &quot;Advanced configuration&quot;.</dd> 
<dt><b>mountpoint</b></dt> 
<dd>Directory representing the URL in the local filesytem.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a help summary and additional FUSE application options</dd> 
<dt><b>FuseOptions</b></dt> 
<dd>Various options for the FUSE subsystem to control filesystem behaviour. See --help output and FUSE documentation for more details.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/lib/apt-cacher-ng/acngfs</b></dt> 
<dd>Executable binary documented in this manual page</dd>
</dl> <h2>NOTES</h2>
<p>Permissions of the files are important when using mounting when sharing data with other users (including root!). To mount as user and let root use the package management tools (apt, dpkg), one may need to use FUSE options like in the following example:</p>
<p><b>acngfs http://ftp.uni-kl.de/debian http://localhost:3142 /mnt/misc -o allow_root</b></p>
<p>See FUSE documentation for details about file permissions representation.</p> <h2>BUGS</h2>
<p>Software is still experimental, use at your own risk!</p>
<p>There are natural limitations on capabilities of the FS: no directory browsing is allowed (only blind descending), permissions of files are inherited from the mount point as well as other properties of the filesystem.</p>
<p>Should be used with apt-cacher-ng version 0.2pre2 or newer; otherwise it could flood log files with many requests from small file chunks.</p> <h2>SEE ALSO</h2>
<p><b>apt-cacher-ng</b>(8), <b><a href="/docs/linux/man/1-fusermount/">fusermount</a></b>(1)</p>
<p>For more information on Apt-Cacher NG, read the User Manual which can be found either in the doc/pdf directory of the software source package or installed in the documentation directory of apt-cacher-ng by your distribution.</p>
