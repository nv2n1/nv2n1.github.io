---
title: "gbp-import-ref(1)"
name: "gbp-import-ref"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-import-ref/"
description: "gbp-import-ref – Update upstream sources in a git only workflow"
---

<p>gbp-import-ref – Update upstream sources in a git only workflow</p> <h2>SYNOPSIS</h2>
<pre><code>gbp import-ref
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--upstream-version= version] [--merge-mode= [auto|merge|replace]] [--upstream-branch= branch_name] [--upstream-tag= tag_format] [--upstream-tree= [BRANCH|VERSION|commit-id]] [--debian-branch= branch_name] [--[no-]sign-tags] [--keyid= gpg-keyid] [--postimport=cmd] [--[no-]rollback]</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp import-ref</b> merges upstream git commits onto your <b>debian-branch</b> You can either specify a branch to merge, give an upstream version or specify the commit id directly. If no tag exists for the imported commit it will be automatically created.</p> <h2>OPTIONS</h2>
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
<dd>The upstream version to merge. The upstream tag to use will be determined via the <b>--upstream-tag</b>.</dd> 
<dt><b>--merge-mode=</b><i>[auto|merge|replace]</i></dt> 
<dd>How to fold the upstream commits onto the Debian packaging branch. <p><i>merge</i> does a Git <b>merge</b> leaving you on your own in case of merge conflict resolution.</p> <p><i>replace</i> mode on the other hand makes the head of the Debian packaging branch identical to the newly imported tree but preserves the content of the <i>debian/</i> directory while keeping the current head as well as the newly imported tree as parents of the generated commit. This is similar to a <b>theirs</b> merge strategy while preserving <i>debian/</i>.</p> <p>The default is <i>auto</i> which uses <i>replace</i> for 3.0 (quilt) packages and <i>merge</i> otherwise.</p> </dd> 
<dt><b>--upstream-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the upstream sources are on. Default is <i>upstream</i>.</dd> 
<dt><b>--upstream-tag=</b><i>tag-format</i></dt> 
<dd>Use this tag format when looking up upstream tags, default is <i>upstream/%(version)s</i>.</dd> 
<dt><b>--upstream-tree=</b><i>[BRANCH|VERSION|commit-id]</i></dt> 
<dd>What to merge into the <b>debian-branch</b>. <i>BRANCH</i> merges from the upstream branch. <i>VERSION</i> (the default) looks for a tag determined from the given upstream version number via the <b>--upstream-version</b> option. <p>Other values are interpreted as git commit id to merge from.</p> </dd> 
<dt><b>--debian-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the Debian package is being developed on, default is <i>master</i>.</dd> 
<dt><b>--[no-]sign-tags</b></dt> 
<dd>GPG sign all created tags.</dd> 
<dt><b>--keyid=</b><i>gpg-keyid</i></dt> 
<dd>Use this <i>keyid</i> for gpg signing tags.</dd> 
<dt><b>--import-msg=</b><i>msg-format</i></dt> 
<dd>Use this format string for the commit message when importing upstream versions, default is <i>New upstream version %(version)s</i>.</dd> 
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
<dt><b>--[no-]rollback</b></dt> 
<dd>Rollback changes in case of an error.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Merge commits from the <b>upstream-branch</b> into the <b>debian-branch</b> creating a tag for the version <i>0.0~git20180524</i>:</p>

<pre>    <b>gbp import-ref</b> --upstream-tree=BRANCH -u0.0~git20180524</pre>
<p>Merge commits from the tag corresponding to version <i>1.0</i>:</p>

<pre>    <b>gbp import-ref</b> --upstream-tree=VERSION -u1.0</pre>
<p>Merge commits given by a SHA1 creating a tag for the version <i>0.0~git20180524</i></p>

<pre>    <b>gbp import-ref</b> --upstream-tree=c4398912c -u0.0~git20180524</pre> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage</b>(1), <b>gbp-import-dsc</b>(1), <b>gbp-import-dscs</b>(1), <b>gbp-dch</b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b>pristine-tar</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
