---
title: "git-buildpackage(1)"
name: "git-buildpackage"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-buildpackage/"
description: "gbp – Maintain Debian packages in Git"
---

<p>gbp – Maintain Debian packages in Git</p> <h2>SYNOPSIS</h2>
<pre><code>gbp
{--help | --version | --list-cmds | command[args]...}</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp</b> is used to maintain Debian source packages in the Git version control system. For a complete description of concepts, git repository layout and recommended workflows, see the online manual at https://gbp.sigxcpu.org/manual/.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>--version</b></dt> 
<dd>Print the programs version</dd> 
<dt><b>--list-cmds</b></dt> 
<dd>List all available commands</dd>
</dl> <h2>GBP COMMANDS</h2>
<p>These are the possible commands. For possible arguments to these commands, please see the corresponding man pages.</p>
<dl> 
<dt>buildpackage</dt> 
<dd>Build Debian source and binary packages from a Git repository</dd> 
<dt>import-orig</dt> 
<dd>Import an upstream source from tarball, or git tag and tarball, into a git repository</dd> 
<dt>import-ref</dt> 
<dd>Merge upstream git commits onto your <b>debian-branch</b></dd> 
<dt>export-orig</dt> 
<dd>Recreate upstream tarballs from a Git repository</dd> 
<dt>import-dsc</dt> 
<dd>Import a Debian source packages into a Git repository</dd> 
<dt>import-dscs</dt> 
<dd>Import several Debian source packages into a Git repository, sorted by version number</dd> 
<dt>dch</dt> 
<dd>Generate the <i>debian/changelog</i> from Git commit history</dd> 
<dt>pq</dt> 
<dd>Manage <i>debian/patches</i> in Git without any need for GNU Quilt</dd> 
<dt>pull</dt> 
<dd>Update a Git repository from a remote, aware of necessary packaging branch tracking</dd> 
<dt>clone</dt> 
<dd>Clone a Git repository from a remote and set up the necessary branch tracking</dd> 
<dt>create-remote-repo</dt> 
<dd>Create a remote Git repository</dd> 
<dt>tag</dt> 
<dd>Tag a Debian release in a Git repository</dd> 
<dt>push</dt> 
<dd>Push to a remote Git repository, aware of necessary packaging branch tracking</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage</b>(1), <b>gbp-clone</b>(1), <b>gbp-create-remote-repo</b>(1), <b>gbp-dch</b>(1), <b>gbp-export-orig</b>(1), <b>gbp-import-dsc</b>(1), <b>gbp-import-dscs</b>(1), <b>gbp-import-orig</b>(1), <b>gbp-import-ref</b>(1), <b>gbp-pq</b>(1), <b>gbp-pristine-tar</b>(1), <b>gbp-pull</b>(1), <b>gbp-push</b>(1), <b>gbp-tag</b>(1), <b>git-pbuilder</b>(1), <b>gbp.conf</b>(5), <b><a href="/docs/linux/man/1-debuild/">debuild</a></b>(1), <b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b>pristine-tar</b>(1), <br/> The Git-Buildpackage Manual ⟨file:///usr/share/doc/git-buildpackage/manual-html/index.html⟩</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
