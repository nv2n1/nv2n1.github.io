---
title: "origtargz(1)"
name: "origtargz"
section: "1"
letter: "o"
url: "/docs/linux/man/1-origtargz/"
description: "origtargz – fetch the orig tarball of a Debian package from various sources, and unpack it"
---

<p>origtargz – fetch the orig tarball of a Debian package from various sources, and unpack it</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>origtargz</b> [<i>OPTIONS</i>] [<b>--unpack</b>[=<b>no</b>|<b>once</b>|<b>yes</b>]]</dt> 
 
<dt><b>origtargz</b> <b>--help</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>origtargz</b> downloads the orig tarball of a Debian package, and also unpacks it into the current directory, if it just contains a <i>debian</i> directory. The main use for <b>origtargz</b> is with debian-dir-only repository checkouts, but it is useful as a general tarball download wrapper. The version number for the tarball to be downloaded is determined from <i>debian/changelog</i>. It should be invoked from the top level directory of an unpacked Debian source package.</p>
<p>Various download locations are tried:</p>
<ul> <li>First, an existing file is looked for.</li> <li>Directories given with <b>--path</b> are searched.</li> <li><b>pristine-tar</b> is tried.</li> <li><b>pristine-lfs</b> is tried.</li> <li><b>apt-get source</b> is tried when <b>apt-cache showsrc</b> reports a matching version.</li> <li>Finally, <b>uscan --download --download-current-version</b> is tried.</li>
</ul>
<p>When asked to unpack the orig tarball, <b>origtargz</b> will remove all files and directories from the current directory, except the debian directory, and the VCS repository directories. <i>Note that this will drop all non-committed changes</i> for the patch system in use (e.g. source format &quot;3.0 (quilt)&quot;), and will even remove all patches from the package when no patch system is in use (the original &quot;1.0&quot; source format). Some VCS control files outside <i>debian/</i> preserved (<i>.bzr-builddeb</i>, <i>.bzr-ignore</i>, <i>.gitignore</i>, <i>.hgignore</i>), if stored in VCS.</p>
<p>The default behavior is to unpack the orig tarball if the current directory is empty except for a <i>debian</i> directory and the VCS files mentioned above.</p> <h2>NOTES</h2>
<p>Despite <b>origtargz</b> being called &quot;targz&quot;, it will work with any compression scheme used for the tarball.</p>
<p>A similar tool to unpack orig tarballs is <b>uupdate</b>(1). <b>uupdate</b> creates a new working directory, unpacks the tarball, and applies the Debian <i>.diff.gz</i> changes. In contrast, <b>origtargz</b> uses the current directory, keeping VCS metadata.</p>
<p>For Debian package repositories that keep the full upstream source, other tools should be used to upgrade the repository from the new tarball. See <b>gbp-import-orig</b>(1) and <b>svn-upgrade</b>(1) for examples. <b>origtargz</b> is still useful for downloading the current tarball.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b>, <b>--path</b> <i>directory</i></dt> 
<dd>Add <i>directory</i> to the list of locations to search for an existing tarball. When found, a hardlink is created if possible, otherwise a symlink.</dd> 
<dt><b>-u</b>, <b>--unpack</b>[=<b>no</b>|<b>once</b>|<b>yes</b>]</dt> 
<dd>Unpack the downloaded orig tarball to the current directory, replacing everything except the debian directory. Existing files are removed, except for <i>debian/</i> and VCS files. Preserved are: <i>.bzr</i>, <i>.bzrignore</i>, <i>.bzr-builddeb</i>, <i>.git</i>, <i>.gitignore</i>, <i>.hg</i>, <i>.hgignore</i>, <i>_darcs</i> and <i>.svn</i>.</dd>
</dl> <dl> 
<dt><b>no</b></dt> 
<dd>Do not unpack the orig tarball.</dd> 
<dt><b>once</b> (default when <b>--unpack</b> is not used)</dt> 
<dd>If the current directory contains only a <i>debian</i> directory (and possibly some dotfiles), unpack the orig tarball. This is the default behavior.</dd> 
<dt><b>yes</b> (default for <b>--unpack</b> without argument)</dt> 
<dd>Always unpack the orig tarball.</dd>
</dl> 
<dl> 
<dt><b>-d</b>, <b>--download-only</b></dt> 
<dd>Alias for <b>--unpack=no</b>.</dd> 
<dt><b>-t</b>, <b>--tar-only</b></dt> 
<dd>When using <b>apt-get source</b>, pass <b>--tar-only</b> to it. The default is to download the full source package including <i>.dsc</i> and <i>.diff.gz</i> or <i>.debian.tar.gz</i> components so <b>debdiff</b> can be used to diff the last upload to the next one. With <b>--tar-only</b>, only download the <i>.orig.tar.*</i> file.</dd> 
<dt><b>--clean</b></dt> 
<dd>Remove existing files as with <b>--unpack</b>. Note that like <b>--unpack</b>, this will remove upstream files even if they are stored in VCS.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>debcheckout</b>(1), <b>gbp-import-orig</b>(1), <b>pristine-tar</b>(1), <b>svn-upgrade</b>(1), <b>uupdate</b>(1)</p> <h2>AUTHOR</h2>
<p><b>origtargz</b> and this manpage have been written by Christoph Berg &lt;<i>myon@debian.org</i>&gt;.</p>
