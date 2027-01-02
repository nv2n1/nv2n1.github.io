---
title: "gbp-import-srpm(1)"
name: "gbp-import-srpm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-import-srpm/"
description: "gbp-import-srpm – Import source RPM packages into a Git repository"
---

<p>gbp-import-srpm – Import source RPM packages into a Git repository</p> <h2>SYNOPSIS</h2>
<pre><code>gbp import-srpm
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--vendor= VENDOR] [--allow-same-versions] [--author-is-committer] [--packaging-branch= BRANCH-NAME] [--packaging-tag= TAG-FORMAT] [--skip-packaging-tag] [--packaging-dir= DIRECTORY] [--filter= PATTERN] [--keyid= GPG-KEYID] [--[no-]create-missing-branches] [--[no-]pristine-tar] [--[no-]sign-tags] [--upstream-branch= BRANCH-NAME] [--upstream-tag= TAG-FORMAT] [--upstream-vcs-tag= TAG-FORMAT] [--native] [--repo-user= [GIT|DEBIAN]] [--repo-email= [GIT|DEBIAN]] SRPM | DIRECTORY [target]
gbp import-srpm
[options] URL [target]</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp import-srpm</b> imports an RPM source package into a Git repository, notes the package version in the commit logs, and commits the change. All information, including package name, version and upstream source is automatically detected from the source package but you can override the location of the new repository by optionally specifying the <i>target</i> argument. The tool supports importing both archived (src.rpm files) or unpacked (directory) source RPMs. It also imports from http(s)-URLs.</p> <h2>OPTIONS</h2>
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
<dt><b>--vendor</b>=<i>VENDOR</i></dt> 
<dd>Distribution vendor name.</dd> 
<dt><b>--upstream-branch</b>=<i>BRANCH-NAME</i></dt> 
<dd>The branch in the Git repository the upstream sources are put onto. Default is <i>upstream</i>.</dd> 
<dt><b>--packaging-branch</b>=<i>BRANCH-NAME</i></dt> 
<dd>The branch in the Git repository the packaging files are put onto. Default is <i>master</i>.</dd> 
<dt><b>--[no-]sign-tags</b></dt> 
<dd>GPG sign all created tags.</dd> 
<dt><b>--keyid=</b><i>GPG-KEYID</i></dt> 
<dd>Use this keyid for gpg signing tags.</dd> 
<dt><b>--packaging-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Use this tag format when tagging released versions, default is <i>%(vendor)s/%(version)s</i>.</dd> 
<dt><b>--skip-packaging-tag</b></dt> 
<dd>Do not create packaging tag after importing the packaging files.</dd> 
<dt><b>--upstream-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Use this tag format when tagging upstream versions, default is <i>upstream/%(version)s</i>.</dd> 
<dt><b>--upstream-vcs-tag</b>=<i>TAG-NAME</i></dt> 
<dd>Add <i>TAG-FORMAT</i> as an additional parent of the commit of the upstream tarball. Useful when upstream uses git and you want to link to its revision history. <i>TAG-FORMAT</i> can be a pattern similar to what <b>--upstream-tag</b> supports.</dd> 
<dt><b>--git-packaging-dir=</b><i>DIRECTORY</i></dt> 
<dd>Subdirectory where to put the RPM packaging files.</dd> 
<dt><b>--filter=</b><i>PATTERN</i></dt> 
<dd>Filter out files glob-matching pattern. Can be given multiple times.</dd> 
<dt><b>--pristine-tar</b></dt> 
<dd>Generate pristine-tar delta file.</dd> 
<dt><b>--allow-same-version</b></dt> 
<dd>Allow one to re-import a package with an already existing version. This will not re-import the upstream sources - only packaging files will be re-imported.</dd> 
<dt><b>--author-is-committer</b></dt> 
<dd>Use the author identity as the committer when importing upstream sources and packaging files.</dd> 
<dt><b>--[no-]create-missing-branches</b></dt> 
<dd>Create missing upstream and/or packaging branch if missing.</dd> 
<dt><b>--orphan-packaging</b></dt> 
<dd>Import packaging files into an orphan branch that will not be based on the upstream branch. Useful if you want to maintain (non-native) package using the 'orphan-packaging' model. This option have no effect if <b>--native</b> is used.</dd> 
<dt><b>--native</b></dt> 
<dd>Treat the package as native package. No separate upstream branch or upstream tags will be created.</dd> 
<dt><b>--repo-user=</b><b>[GIT|DEBIAN]</b></dt> 
<dd>When set to <b>DEBIAN</b> use the <b>DEBFULLNAME</b> environment variable to set the user.name Git configuration otherwise use Git's defaults. Only affects newly created repos.</dd> 
<dt><b>--repo-email=</b><b>[GIT|DEBIAN]</b></dt> 
<dd>When set to <b>DEBIAN</b> use the <b>DEBEMAIL</b> environment variable to set the user.email Git configuration otherwise use Git's defaults. Only affects newly created repos.</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage-rpm</b>(1), <b>gbp-pq-rpm</b>(1), <b>gbp-rpm-ch</b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b>pristine-tar</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩</p> <h2>AUTHOR</h2>
<p>Markus Lehtonen &lt;markus.lehtonen@linux.intel.com&gt;</p>
