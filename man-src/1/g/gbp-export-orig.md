---
title: "gbp-export-orig(1)"
name: "gbp-export-orig"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-export-orig/"
description: "gbp-export-orig – Recreate upstream tarballs from a Git repository"
---

<p>gbp-export-orig – Recreate upstream tarballs from a Git repository</p> <h2>SYNOPSIS</h2>
<pre><code>gbp export-orig
[--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--upstream-branch= BRANCH_NAME] [--[no-]submodules] [--upstream-tag= tag-format] [--upstream-tree= [TAG|BRANCH|TREEISH]] [--tarball-dir= DIRECTORY] [--force-create] [--compression= TYPE] [--compression-level= LEVEL] [--component= component]... [--[no-]pristine-tar] [--[no-]pristine-tar-commit] [--upstream-signatures=[auto|on|off]]</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp export-orig</b> is used to export upstream tarballs from a Git repository. Usually upstream tarballs are created by <b>gbp buildpackage</b> when needed but if you don't want to perform a build you can use this command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--verbose</b></dt> 
<dd>verbose execution</dd> 
<dt><b>--color=</b>[auto|on|off]</dt> 
<dd>Whether to use colored output.</dd> 
<dt><b>--color-scheme</b>=<i>COLOR_SCHEME</i></dt> 
<dd>Colors to use in output (when color is enabled). The format for COLOR_SCHEME is '&lt;debug&gt;:&lt;info&gt;:&lt;warning&gt;:&lt;error&gt;'. Numerical values and color names are accepted, empty fields imply the default color. For example --color-scheme='cyan:34::' would show debug messages in cyan, info messages in blue and other messages in default (i.e. warning and error messages in red).</dd> 
<dt><b>--upstream-branch</b>=<i>BRANCH_NAME</i></dt> 
<dd>Branch to build the orig tarball from if <b>--upstream-tree</b> is set to <i>BRANCH</i>. Default is <i>upstream</i>.</dd> 
<dt><b>--[no-]submodules</b></dt> 
<dd>Include git submodules in the orig tarball.</dd> 
<dt><b>--upstream-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Use this tag format when looking for tags of upstream versions, default is <i>upstream/%(version)s</i>.</dd> 
<dt><b>--force-create</b></dt> 
<dd>Force creation of an orig tarball (overwriting a pre-existing one if present).</dd> 
<dt><b>--upstream-tree=</b><i>[BRANCH|TAG|TREEISH]</i></dt> 
<dd>How to find the upstream sources used to generate the tarball. <i>TAG</i> (the default) looks at a tag corresponding to the version in the changelog. <i>BRANCH</i> looks at the upstream branch given via the <b>--upstream-branch</b> option. <p>Other values are interpreted as treeishs.</p> <p>This doesn't have any effect if <b>--pristine-tar</b> is being used.</p> </dd> 
<dt><b>--tarball-dir=</b><i>DIRECTORY</i></dt> 
<dd>Search for original tarballs in <i>DIRECTORY</i> instead of generating them. <i>DIRECTORY</i> can contain a version format substitution pattern, eg: <i>foo-%(version)s</i>.</dd> 
<dt><b>--compression=</b><i>TYPE</i></dt> 
<dd>Specifies the upstream tarball compression type. This will be used to locate and build the upstream tarball if necessary. The default is <i>auto</i> which derives the compression type from the pristine-tar branch if available and falls back to gzip otherwise. Other options are <i>gzip</i>, <i>bzip2</i>, <i>lzma</i> and <i>xz</i>.</dd> 
<dt><b>--compression-level=</b><i>LEVEL</i></dt> 
<dd>Specifies the upstream tarball compression level if an upstream tarball needs to be built.</dd> 
<dt><b>--component=</b><i>COMPONENT</i></dt> 
<dd>When generating tarballs create an additional original tarball of directory <i>COMPONENT</i> in the source tree. Using additional original tarballs is a feature of the 3.0 (quilt) source format. See the <b>dpkg-source</b> manpage for details. Note that the <i>--pristine-tar-commit</i> option is currently incompatible with this option. <p>This is considered an experimental feature and might change incompatibly.</p> </dd> 
<dt><b>--pristine-tar</b></dt> 
<dd>Use pristine-tar when generating the upstream tarball if it doesn't exist.</dd> 
<dt><b>--pristine-tar-commit</b></dt> 
<dd>Commit the pristine-tar delta to the pristine-tar branch if a new tarball was generated and the pristine-tar data isn't already there.</dd> 
<dt><b>--upstream-signatures=</b>[auto|on|off]</dt> 
<dd>Whether to export with upstream signatures.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Generate an upstream tarball of the version currently referenced in the changelog using pristine-tar:</p>

<pre>      <b>gbp export-orig</b> --pristine-tar
    </pre>
<p>Same as above but generate and additional tarball for directory <i>foo</i>.</p>

<pre>      <b>gbp export-orig</b> --pristine-tar --component=foo
    </pre> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage</b>(1), <b>gbp-import-orig</b>(1), <b>gbp-pristine-tar</b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b>pristine-tar</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
