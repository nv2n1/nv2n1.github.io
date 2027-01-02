---
title: "gbp-import-dscs(1)"
name: "gbp-import-dscs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-import-dscs/"
description: "gbp-import-dscs – Import several versions of a Debian source package into a Git repository, sorted by version number"
---

<p>gbp-import-dscs – Import several versions of a Debian source package into a Git repository, sorted by version number</p> <h2>SYNOPSIS</h2>
<pre><code>gbp import-dscs
[options] [gbp import-dsc options] pkg_1.dsc pkg_2.dsc ...
or
gbp import-dscs
{--debsnap} [options] [gbp import-dsc options] {package}</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp import-dscs</b> imports several versions of a Debian source package into a Git repository. To do so, it sorts the packages by their versions first, and then imports them via calling <b>gbp import-dsc</b> on each package.</p>
<p>If the current directory isn't a Git repository already, the repository is created in a subdir of the current working directory, named after the first imported package, otherwise the Git repository in the current working directory is being used. This allows for incremental imports.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debsnap</b></dt> 
<dd>Fetch snapshots from snapshots.debian.org using debsnap.</dd> 
<dt><b>--ignore-repo-config</b></dt> 
<dd>Ignore <i>gbp.conf</i> files stored in the git repository itself. This can be useful to ignore branch information and other options shipped in the package source.</dd>
</dl>
<p>All other options are passed on verbatim to <b>gbp import-dsc</b>.</p> <h2>EXAMPLES</h2>
<p>When run in an empty directory, download all versions of package <i>entr</i> available at Debian snapshots and import them into a new git repository:</p>

<pre>      gbp import-dscs --verbose --pristine-tar --create-missing-branches --debsnap entr
    </pre> <h2>SEE ALSO</h2>
<p><b>gbp-import-dsc</b>(1), <b>gbp-buildpackage</b>(1), <b>gbp-import-orig</b>(1), <b>gbp-dch</b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b>pristine-tar</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
