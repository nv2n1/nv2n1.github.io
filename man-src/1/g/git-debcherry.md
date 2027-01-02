---
title: "git-debcherry(1)"
name: "git-debcherry"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-debcherry/"
description: "git-debcherry – export commits touching upstream source as patches"
---

<p>git-debcherry – export commits touching upstream source as patches</p> <h2>SYNOPSIS</h2>
<pre><code>git-debcherry [options] upstream [integration]</code></pre><h2>DESCRIPTION</h2>
<p>This program will analyze git history and try to create a set of patches meeting the following conditions:</p>

<p>1. Is guaranteed to apply to <i>upstream</i></p><p>2. Produces the same work tree as <i>integration</i>, outside <i>./debian</i></p>
<p>3. Does not touch <i>./debian</i></p>
<p>4. As much as possible, matches the git history from <i>upstream</i> to <i>integration</i></p>  <h2>BRANCH PARAMETERS</h2>
<dl> 
<dt><i>upstream</i></dt> 
<dd> <p>This ref should be suitable for export as a <i>.orig.tar.gz.</i> In particular note that quilt has no way of deleting files that does not include the material to be deleted in the patch, so your <i>upstream</i> branch should include any necessary file deletions.</p>  </dd> 
<dt><i>integration</i></dt> 
<dd> <p>This branch contains all debian packaging, plus any changes introduced to upstream source by the debian packager. This argument is optional. If <i>integration</i> is not passed <b>git-debcherry</b> will use <i>HEAD</i>.</p> </dd>
</dl>
 <h2>OPTIONS</h2>
<p>The following options are available:</p>

<dl> 
<dt><b>-o, --output-directory </b><i>directory</i></dt> 
<dd> <p>Place output (patches and series file) in <i>directory</i>. If unspecified, output patches (in mbox format) to stdout.</p> </dd> 
<dt><b>-s, --stat</b></dt> 
<dd> <p>Only output diffstat of patches</p> </dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Output some debugging information. Probably only useful to developers or those reporting bugs.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>To export the patches between tag <i>v3.0+dfsg1</i> and the current branch into <i>./debian/patches</i>:</p>

<pre> $ git-debcherry -o debian/patches v3.0+dfsg1</pre>
 <h2>NOTES</h2> <h3>PERFORMANCE</h3>
<p><b>git-debcherry</b> currently uses <b><a href="/docs/linux/man/1-git-filter-branch/">git-filter-branch</a></b>(1) to rewrite all commits on the integration branch not present upstream. Depending on the number of such commits, this can be noticeably slow.</p>
 <h3>DELETED FILES</h3>
<p><b>git-debcherry</b> currently follows <b><a href="/docs/linux/man/1-dpkg-source/">dpkg-source</a></b>(1) in ignoring file deletions. This has the positive side effect of not bloating the patches, but if you really need the files deleted for the build and/or licensing reasons, you should delete them in <i>upstream</i>.</p>
 <h2>SEE ALSO</h2>
<p><b>gitpkg</b>(1)</p>
 <h2>AUTHOR</h2>
<p><b>git-debcherry</b> was written by David Bremner &lt;bremner@debian.org&gt;.</p>
