---
title: "gbp-push(1)"
name: "gbp-push"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-push/"
description: "gbp-push – Push to a remote Git repository, aware of necessary packaging branch tracking"
---

<p>gbp-push – Push to a remote Git repository, aware of necessary packaging branch tracking</p> <h2>SYNOPSIS</h2>
<pre><code>gbp push
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--ignore-branch] [--debian-branch= branch_name] [--upstream-branch= branch_name] [--debian-tag= tag-format] [--upstream-tag= tag-format] [--[no-]pristine-tar] [--dry-run] [repository]</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp push</b> pushes your local changes to a remote repository. It is best run after uploading a Debian package to the archive to update you <b>debian-branch</b>, <b>upstream-branch</b>, pristine-tar branch and corresponding tags. It will in order</p>
<dl> 
<dt>•</dt> 
<dd>Verify that it is being executed from the <b>debian-branch</b>.</dd> 
<dt>•</dt> 
<dd>Determine the debian tag from <i>debian/changelog</i> and add it the list of things to push if the changelog does not indicate an unreleased package.</dd> 
<dt>•</dt> 
<dd>Determine the upstream tag from <i>debian/changelog</i> and add it to the list of things to push if it's not a native package.</dd> 
<dt>•</dt> 
<dd>Determine if the tags correspond to the branch tips of the corresponding upstream and debian branches. If so, these branches will be added to the list of things to push. If not the changes will only be pushed up to the commit that is referenced by the corresponding tag.</dd> 
<dt>•</dt> 
<dd>Determine if the pristine-tar branch needs to be pushed and if so adds it to the list of things to push.</dd> 
<dt>•</dt> 
<dd>Finally, if not in dry-run mode, pushes the above changes to the remote side.</dd>
</dl>
<p>If a <i>remote</i> is given on the command line the changes are pushed to the given remote repository. By default it will push to the current branches remote and fall back to <i>origin</i>.</p> <h2>OPTIONS</h2>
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
<dt><b>--ignore-branch</b></dt> 
<dd>Don't fail if the <b>debian-branch</b> does not match the currently checked out branch and push the current branch instead.</dd> 
<dt><b>--debian-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the Debian package is being developed on. If set to the empty value the branch will not be pushed.</dd> 
<dt><b>--debian-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Use this tag format when looking for tags corresponding to a Debian version. Default is <i>debian/%(version)s</i>. If set to the empty value the tag will not be pushed but gbp will push the tip of the <b>debian-branch</b>.</dd> 
<dt><b>--upstream-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the upstream sources are put onto. If set to the empty value the branch will not be pushed.</dd> 
<dt><b>--upstream-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Use this tag format when looking for tags of upstream versions. Default is <i>upstream/%(version)s</i>. If set to the empty value the tag will not be pushed.</dd> 
<dt><b>--pristine-tar</b></dt> 
<dd>Whether to update the pristine-tar branch too.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Pass the <b>--dry-run</b> to <b>git</b> <b>push</b>. So don't push anything, only check if things are pushable.</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage</b>(1), <b>gbp-clone</b>(1), <b>gbp-pull</b>(1), <b>gbp.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
