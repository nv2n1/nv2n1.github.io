---
title: "gbp-import-orig(1)"
name: "gbp-import-orig"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-import-orig/"
description: "gbp-import-orig – Import an upstream source from tarball, or git tag and tarball, into a git repository"
---

<p>gbp-import-orig – Import an upstream source from tarball, or git tag and tarball, into a git repository</p> <h2>SYNOPSIS</h2>
<pre><code>gbp import-orig
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--upstream-version= version] [--[no-]merge] [--merge-mode= [auto|merge|replace]] [--upstream-branch= branch_name] [--debian-branch= branch_name] [--upstream-vcs-tag= tag-format] [--[no-]sign-tags] [--keyid= gpg-keyid] [--upstream-tag= tag-format] [--filter= pattern]... [--component= component]... [--[no-]pristine-tar] [--[no-]filter-pristine-tar] [--[no-]symlink-orig] [--postimport=cmd] [--postunpack=cmd] [--[no-]interactive] [--[no-]rollback] [--upstream-signatures=[auto|on|off]] filename | url | --uscan</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp import-orig</b> imports upstream sources into a Git repository optionally linking to upstream's git history. It can import from three sources:</p>
<dl> 
<dt>1.</dt> 
<dd><i>filename</i>: A file in the local file system. Gzip, bzip2, lzma and xz compressed tar archives, zip archives and already unpacked source trees are supported.</dd> 
<dt>2.</dt> 
<dd><i>url</i>: The tarball is downloaded from a <i>http</i> or <i>https</i> <i>url</i>. This needs the python3-request package installed.</dd> 
<dt>3.</dt> 
<dd><b>--uscan</b>: The latest upstream or specified version is fetched via <b>uscan</b> relying on <i>debian/watch</i>.</dd>
</dl>
<p>If the tarballs name is already of the form <i>package-name_version.orig.tar.gz</i>, the version information is determined from the tarball's filename, otherwise it can be given on the command line via <b>--upstream-version</b>. If the source package name or version can't be determined, <b>gbp import-orig</b> will prompt for it unless <b>--no-interactive</b> is given.</p>
<p>The sources are placed on the upstream branch (default: <i>upstream</i>), tagged and merged onto the debian branch (default: <i>master</i>). This is either done using plain <b>git merge</b> or by creating a new tree that consists of the new upstream version plus the <i>debian/</i> directory. The later is used for source format 3.0 (quilt) packages since direct modifications of the upstream sources are not allowed in that format and so a 1:1 replacement of the upstream sources is almost always desired. It can be tweaked via the <b>--merge-mode</b>.</p>
<p>When using the <b>--upstream-vcs-tag</b> option the tag matching the version of the imported release will be added as additinoal parent of the commit created for the imported tarball. This ties the upstream git commit history to the Debian packaging history and allows for e.g. easy cherry-picking of patches and comparison of upstream git and the upstream tarball.</p>
<p>In case of an error <b>gbp import-orig</b> will rollback (undo) all changes it has done to the repository (see the <b>--rollback</b> option).</p>
<p>Note that for projects using multiple tarballs the name of the additional components needs to be specified via the <b>--component</b> command line option or via <i>gbp.conf</i> (see below for details).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print version of the program, i.e. version of the git-buildpackage suite</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose execution</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>--color=</b>[auto|on|off]</dt> 
<dd>Whether to use colored output.</dd> 
<dt><b>--color-scheme=</b><i>COLOR_SCHEME</i></dt> 
<dd>Colors to use in output (when color is enabled). The format for COLOR_SCHEME is '&lt;debug&gt;:&lt;info&gt;:&lt;warning&gt;:&lt;error&gt;'. Numerical values and color names are accepted, empty fields imply the default color. For example, <b>--git-color-scheme=</b>'cyan:34::' would show debug messages in cyan, info messages in blue and other messages in default (i.e. warning and error messages in red).</dd> 
<dt><b>--upstream-version</b>=<i>version</i>, <b>-u</b><i>version</i></dt> 
<dd>The upstream version number. With <b>--uscan</b>, passed to uscan as <b>--download-version</b></dd> 
<dt><b>--[no-]merge</b></dt> 
<dd>Merge the upstream branch to the Debian branch after import</dd> 
<dt><b>--merge-mode=</b><i>[auto|merge|replace]</i></dt> 
<dd>How to fold the newly imported upstream source to the Debian packaging branch after import. <p><i>merge</i> does a Git <b>merge</b> leaving you on your own in case of merge conflict resolution.</p> <p><i>replace</i> mode on the other hand makes the head of the Debian packaging branch identical to the newly imported tree but preserves the content of the <i>debian/</i> directory while keeping the current head as well as the newly imported tree as parents of the generated commit. This is similar to a <b>theirs</b> merge strategy while preserving <i>debian/</i>.</p> <p>The default is <i>auto</i> which uses <i>replace</i> for 3.0 (quilt) packages and <i>merge</i> otherwise.</p> </dd> 
<dt><b>--upstream-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the upstream sources are put onto. Default is <i>upstream</i>.</dd> 
<dt><b>--debian-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the Debian package is being developed on, default is <i>master</i>. After importing the new sources on the upstream branch, <b>gbp import-orig</b> will try to merge the new version onto this branch.</dd> 
<dt><b>--upstream-vcs-tag</b>=<i>tag-format</i></dt> 
<dd>Add <i>tag-format</i> as additional parent to the commit of the upstream tarball. Useful when upstream uses git and you want to link to its revision history. The <i>tag-format</i> can be a pattern similar to what <b>--upstream-tag</b> supports.</dd> 
<dt><b>--[no-]sign-tags</b></dt> 
<dd>GPG sign all created tags.</dd> 
<dt><b>--keyid=</b><i>gpg-keyid</i></dt> 
<dd>Use this <i>keyid</i> for gpg signing tags.</dd> 
<dt><b>--upstream-tag=</b><i>tag-format</i></dt> 
<dd>Use this tag format when tagging upstream versions, default is <i>upstream/%(version)s</i>.</dd> 
<dt><b>--import-msg=</b><i>msg-format</i></dt> 
<dd>Use this format string for the commit message when importing upstream versions, default is <i>New upstream version %(version)s</i>.</dd> 
<dt><b>--filter=</b><i>pattern</i></dt> 
<dd>Filter out files glob-matching <i>pattern</i>. This option can be given multiple times.</dd> 
<dt><b>--component=</b><i>COMPONENT</i></dt> 
<dd>When importing the upstream tarball also look for an additional tarball with component name <i>COMPONENT</i>. E.g. in <i>hello-debhelper_1.0.orig-foo.tar.gz</i> the component would be <i>foo</i>. The additional tarball is expected to be in the same directory than the upstream tarball and to use the same compression type. You also need to specify the components when using <b>--uscan</b>. <p>Using additional original tarballs is a feature of the 3.0 (quilt) source format. See the <b>dpkg-source</b> manpage for details. This is currently considered an experimental feature and might change incompatibly.</p> </dd> 
<dt><b>--[no-]pristine-tar</b></dt> 
<dd>Generate <b>pristine-tar</b> delta file.</dd> 
<dt><b>--[no-]filter-pristine-tar</b></dt> 
<dd>If using a filter, also filter the files out of the tarball passed to <b>pristine-tar</b>.</dd> 
<dt><b>--[no-]symlink-orig</b></dt> 
<dd>Whether to create and keep a symlink from the upstream tarball to a Debian policy conformant upstream tarball name located in <i>../</i>. <p>This is a good idea if not using <b>pristine-tar</b> since it avoids creating a new tarball with a different md5sum.</p> </dd> 
<dt><b>--postimport=</b><i>cmd</i></dt> 
<dd>Run <i>cmd</i> after the import. The hook gets the following environment variables passed:</dd>
</dl> <dl> 
<dt><b>GBP_BRANCH</b></dt> 
<dd>The name of the Debian packaging branch</dd> 
<dt><b>GBP_TAG</b></dt> 
<dd>The name of the just created upstream tag</dd> 
<dt><b>GBP_UPSTREAM_VERSION</b></dt> 
<dd>The just imported upstream version</dd> 
<dt><b>GBP_DEBIAN_VERSION</b></dt> 
<dd>The Debian version of the package with a Debian revision of '-1'</dd>
</dl> <dl> 
<dt><b>--postunpack=</b><i>cmd</i></dt> 
<dd>Run <i>cmd</i> after the import. This can be useful to e.g. convert or remove certain files prior to the import. The hook gets passed the following environment variables:</dd>
</dl> <dl> 
<dt><b>GBP_TMP_DIR</b></dt> 
<dd>The temporary directory the tarballs are unapcked into.</dd> 
<dt><b>GBP_SOURCES_DIR</b></dt> 
<dd>The temporary directory where the unpacked sources are.</dd> 
<dt><b>GBP_GIT_DIR</b></dt> 
<dd>The directory of the git repository where the tarball will be imported into.</dd>
</dl> <dl> 
<dt><b>--uscan</b></dt> 
<dd>Use <b>uscan</b> to fetch new upstream version. The version can be specified with <b>--upstream-version</b></dd> 
<dt><b>--[no-]interactive</b></dt> 
<dd>Run command interactively, i.e. ask package name and version if needed.</dd> 
<dt><b>--[no-]rollback</b></dt> 
<dd>Rollback changes in case of an error.</dd> 
<dt><b>--upstream-signatures=</b>[auto|on|off]</dt> 
<dd>Whether upstream signatures should be imported as well (when using pristine-tar). <i>off</i> turns this off completely while <i>on</i> always tries to import a signature (which can be useful if you want to fail if e.g. <b>uscan</b> did not fetch a signature). The default <i>auto</i> means to import a signature file if present but do nothing otherwise.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Download and import a new upstream version using the information from <i>debian/watch</i></p>

<pre>      <b>gbp import-orig</b> --uscan</pre>
<p>Fetch tarball from an URL</p>

<pre>      <b>gbp import-orig</b> https://debian.example.com/sid/upstream-tarball-0.1.tar.gz</pre>
<p>Import a local tarball</p>

<pre>      <b>gbp import-orig</b> ../upstream-tarball-0.1.tar.gz</pre> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage</b>(1), <b>gbp-import-dsc</b>(1), <b>gbp-import-dscs</b>(1), <b>gbp-dch</b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b>pristine-tar</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
