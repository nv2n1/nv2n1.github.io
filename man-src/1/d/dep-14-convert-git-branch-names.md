---
title: "dep-14-convert-git-branch-names(1)"
name: "dep-14-convert-git-branch-names"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dep-14-convert-git-branch-names/"
description: "dep-14-convert-git-branch-names – Convert git repository branch names to follow DEP-14."
---

<p>dep-14-convert-git-branch-names – Convert git repository branch names to follow DEP-14.</p> <h2>DESCRIPTION</h2>
<p>This helper tool assists in renaming the branch names by printing the necessary git commands for local repository and salsa commands remote repository to rename the branches and to update the default git branch. It also prints commands to create a gbp.conf with matching branch names.</p>
<p>As this script does not actually modify anything, so feel free to run this script in any Debian packaging repository to see what it outputs. Renaming is needed as git defaults to 'main' as the branch name. Previously git used 'master', and git-buildpackage still used 'master' as the branch name. This is not ideal for Debian packaging, as using the same default development branch names as upstream projects typically do may lead into branch name conflicts.</p>
<p>The DEP-14 (https://dep-team.pages.debian.net/deps/dep14/, status: candidate) states:</p>
<p> <br/> In Debian this means that uploads to unstable and experimental should be <br/> prepared either in the debian/latest branch or respectively in the <br/> debian/unstable and debian/experimental branches.</p>
<p>and:</p>
<p> <br/> The helper tools that do create those repositories should use a command like <br/> git symbolic-ref HEAD refs/heads/debian/latest to update HEAD to point to the <br/> desired branch.</p> <h2>SYNOPSIS</h2>
<p>dep-14-convert-git-branch-names [options]</p><dl> 
<dt>Options:</dt> 
 
<dt><b>--packaging-branch</b> &lt;name&gt;</dt> 
<dd>Branch for main packaging (e.g. 'debian/latest')</dd> 
<dt><b>--debug</b></dt> 
<dd>Display debug information while running</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help message</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information</dd>
</dl><h2>SEE ALSO</h2>
<p>DEP-14: https://dep-team.pages.debian.net/deps/dep14/</p>
