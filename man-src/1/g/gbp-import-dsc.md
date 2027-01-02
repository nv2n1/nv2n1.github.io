---
title: "gbp-import-dsc(1)"
name: "gbp-import-dsc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-import-dsc/"
description: "gbp-import-dsc – Import a Debian source package into a Git repository"
---

<p>gbp-import-dsc – Import a Debian source package into a Git repository</p> <h2>SYNOPSIS</h2>
<pre><code>gbp import-dsc
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--allow-same-versions] [--author-date-is-committer-date] [--author-is-committer] [--debian-branch= branch_name] [--debian-tag= tag-format] [--filter= pattern]... [--keyid= gpg-keyid] [--[no-]create-missing-branches] [--[no-]pristine-tar] [--[no-]sign-tags] [--skip-debian-tag] [--upstream-branch= branch_name] [--upstream-tag= tag-format] [--upstream-vcs-tag= tag-format] [--repo-user= [GIT|DEBIAN]] [--repo-email= [GIT|DEBIAN]] debian-source.dsc [target]
gbp import-dsc
[options] [--[no-]allow-unauthenticated] URL [target]</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp import-dsc</b> imports a Debian source package into a Git repository, notes the package version in the commit logs, and commits the change. All information, including package name, version, Debian modifications and upstream source, is automatically detected from the source package. After import the repository can be used with the other <b>gbp</b> tools.</p>
<p>If the command is run from within an existing Git repository, it will import into it; if not, a new repository named as the Debian source package is created. You can override the location of the new repository by specifying the optional <i>target</i> argument.</p>
<p>When given a <i>URL</i> <b>gbp import-dsc</b> will download the source package prior to importing it. dget is used for all schemes except for the special scheme <i>apt:///</i> which uses apt-get (and therefore needs <i>deb-src</i> entries in your <i>/etc/apt/sources.list</i>). The later can be abbreviated by using the pseudo URL <i>apt:</i>.</p> <h2>OPTIONS</h2>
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
<dt><b>--upstream-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the upstream sources are put onto. Default is <i>upstream</i>.</dd> 
<dt><b>--debian-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the debian sources are put onto. Default is <i>master</i>.</dd> 
<dt><b>--[no-]sign-tags</b></dt> 
<dd>GPG sign all created tags</dd> 
<dt><b>--keyid=</b><i>gpg-keyid</i></dt> 
<dd>Use this keyid for gpg signing tags.</dd> 
<dt><b>--debian-tag=</b><i>tag-format</i></dt> 
<dd>Use this tag format when tagging Debian versions, default is <i>debian/%(version)s</i>.</dd> 
<dt><b>--upstream-tag=</b><i>tag-format</i></dt> 
<dd>Use this tag format when tagging upstream versions, default is <i>upstream/%(version)s</i>.</dd> 
<dt><b>--upstream-vcs-tag</b>=<i>tag-format</i></dt> 
<dd>Add <i>tag-format</i> as additional parent to the commit of the upstream tarball. Useful when upstream uses git and you want to link to its revision history. The <i>tag-format</i> can be a pattern similar to what <b>--upstream-tag</b> supports. <p>The default is to not add upstream tags as additional parents since this requires additional setup to have the upstream sources in the same repository.</p> </dd> 
<dt><b>--skip-debian-tag</b></dt> 
<dd>Don't create Debian tag after importing the Debian patch. This can be useful if you already created a package but want to further work on it after importing it into git.</dd> 
<dt><b>--filter=</b><i>pattern</i></dt> 
<dd>Filter out files glob-matching <i>pattern</i> from upstream tarballs and the debian tarball of 3.0(quilt) packages. Note that the <i>.diff.gz</i> of 1.0 source format packages is currently not filtered. <p>This option can be given multiple times.</p> </dd> 
<dt><b>--pristine-tar</b></dt> 
<dd>Generate pristine-tar delta file.</dd> 
<dt><b>--allow-unauthenticated</b></dt> 
<dd>Whether to skip signature verification on downloads. Passed on verbatim to dget and apt-get respectively. Use with care.</dd> 
<dt><b>--allow-same-version</b></dt> 
<dd>Allow one to import a package with the same debian version.</dd> 
<dt><b>--author-is-committer</b></dt> 
<dd>When importing the Debian patch, use the author identity as committer identity.</dd> 
<dt><b>--author-date-is-committer-date</b></dt> 
<dd>When importing the Debian patch, use the author date as committer date.</dd>
</dl>
<p><b>Warning</b></p><p>Git will subtly misbehave if the committer date of a commit is not later than or equal to all its parents.</p> <dl> 
<dt><b>--[no-]create-missing-branches</b></dt> 
<dd>Create upstream and debian branch if missing.</dd> 
<dt><b>--repo-user=</b><b>[GIT|DEBIAN]</b></dt> 
<dd>When set to <b>DEBIAN</b> use the <b>DEBFULLNAME</b> environment variable to set the user.name Git configuration otherwise use Git's defaults. Only affects newly created repos.</dd> 
<dt><b>--repo-email=</b><b>[GIT|DEBIAN]</b></dt> 
<dd>When set to <b>DEBIAN</b> use the <b>DEBEMAIL</b> environment variable to set the user.email Git configuration otherwise use Git's defaults. Only affects newly created repos.</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>EXAMPLES</h2>
<p>Download and import a source package from a URL:</p>

<pre>      <b>gbp import-dsc</b> http://http.debian.net/debian/pool/main/h/hello/hello_2.10-1.dsc
    </pre>
<p>Ensure that the local git repository has the latest version of the package available in Debian unstable by downloading and attempting to import the source package via <b>apt-get source</b>:</p>

<pre>      <b>gbp import-dsc</b> apt:hello/sid
    </pre>
<p>Import a source package in the local file system:</p>

<pre>      <b>gbp import-dsc</b> ../hello_2.10-1.dsc
    </pre> <h2>SEE ALSO</h2>
<p><b>gbp-import-dscs</b>(1), <b>gbp-buildpackage</b>(1), <b>gbp-import-orig</b>(1), <b>gbp-dch</b>(1), <b>apt-get</b>(1), <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5), <b><a href="/docs/linux/man/1-dget/">dget</a></b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b>pristine-tar</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
