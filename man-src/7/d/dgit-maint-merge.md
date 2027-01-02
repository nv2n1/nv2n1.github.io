---
title: "dgit-maint-merge(7)"
name: "dgit-maint-merge"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dgit-maint-merge/"
description: "dgit – tutorial for package maintainers, using a workflow centered around git-merge(1)"
---

<p>dgit – tutorial for package maintainers, using a workflow centered around <a href="/docs/linux/man/1-git-merge/">git-merge</a>(1)</p> <h2>INTRODUCTION</h2>
<p>This document describes elements of a workflow for maintaining a non-native Debian package using <b>dgit</b> and <b>git-debpush</b>. The workflow makes the following opinionated assumptions:</p>
<ul> <li>Git histories should be the non-linear histories produced by <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1), preserving all information about divergent development that was later brought together.</li> <li>Maintaining convenient and powerful git workflows takes priority over the usefulness of the raw Debian source package. The Debian archive is thought of as an output format. <p>For example, we don't spend time curating a series of quilt patches. However, in straightforward cases, the information such a series would contain is readily available from <b>dgit-repos</b>.</p> </li> <li>It is more important to have the Debian package's git history be a descendent of upstream's git history than to use exactly the orig.tar that upstream makes available for download.</li>
</ul>
<p>This workflow is less suitable for some packages. When the Debian delta contains multiple pieces which interact, or which you aren't going to be able to upstream soon, it might be preferable to maintain the delta as a rebasing patch series. For such a workflow see for example <b>dgit-maint-debrebase</b>(7) and <b>dgit-maint-gbp</b>(7).</p> <h2>INITIAL DEBIANISATION</h2>
<p>This section explains how to start using this workflow with a new package. It should be skipped when converting an existing package to this workflow.</p> <h3>When upstream tags releases in git</h3>
<p>Suppose that the latest stable upstream release is 1.2.2, and this has been tagged '1.2.2' by upstream.</p>

<pre>    % git clone -oupstream https://some.upstream/foo.git
    % cd foo
    % git verify-tag 1.2.2
    % git reset --hard 1.2.2
    % git remote add -f origin salsa.debian.org:debian/foo.git
    % git push --follow-tags -u origin master
</pre>
<p>The final command also has the effect of detaching your master branch from the upstream remote, so that git doesn't try to push anything there, or merge unreleased upstream commits.</p>
<p>Now go ahead and Debianise your package. Just make commits on the master branch, adding things in the <i>debian/</i> directory. If you need to patch the upstream source, just make commits that change files outside of the <i>debian/</i> directory. It is best to separate commits that touch <i>debian/</i> from commits that touch upstream source, so that the latter can be cherry-picked by upstream.</p>
<p>Note that there is no need to maintain a separate 'upstream' branch, unless you also happen to be involved in upstream development. We work with upstream tags rather than any branches, except when forwarding patches (see FORWARDING PATCHES UPSTREAM, below).</p>
<p>Finally, you need an orig tarball:</p>

<pre>    % git deborig
</pre>
<p>See <b>git-deborig</b>(1) if this fails.</p>
<p>This tarball is ephemeral and easily regenerated, so we don't commit it anywhere (e.g. with tools like <b>pristine-tar</b>(1)).</p>
<p><i>Verifying upstream's tarball releases</i></p>

<p>It can be a good idea to compare upstream's released tarballs with the release tags, at least for the first upload of the package. If they are different, you might need to add some additional steps to your <i>debian/rules</i>, such as running autotools.</p><p>A convenient way to perform this check is to import the tarball as described in the following section, using a different value for 'upstream-tag', and then use <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) to compare the imported tarball to the release tag. If they are the same, you can use upstream's tarball instead of running <b>git-deborig</b>(1).</p> <p><i>Using untagged upstream commits</i></p>

<p>Sometimes upstream does not tag their releases, or you want to package an unreleased git snapshot. In such a case you can create your own upstream release tag, of the form <b>upstream/</b><i>ver</i>, where <i>ver</i> is the upstream version you plan to put in <i>debian/changelog</i>. The <b>upstream/</b> prefix ensures that your tag will not clash with any tags upstream later creates.</p><p>For example, suppose that the latest upstream release is 1.2.2 and you want to package git commit ab34c21 which was made on 2013-12-11. A common convention is to use the upstream version number 1.2.2+git20131211.ab34c21 and so you could use</p>

<pre>    % git tag -s upstream/1.2.2+git20131211.ab34c21 ab34c21
</pre> <p>to obtain a release tag, and then proceed as above.</p>
<p>One can generate such a versioned tag using git show's --pretty option. e.g.:</p>

<pre>    % git tag -s upstream/$(git show --date=format:%Y%m%d --pretty=format:&quot;1.2.2+git%cd.%h&quot; --quiet upstream/main) upstream/main
</pre>  <h3>When upstream releases only tarballs</h3>
<p>We need a virtual upstream branch with virtual release tags. <b>gbp-import-orig</b>(1) can manage this for us. To begin</p>

<pre>    % mkdir foo
    % cd foo
    % git init
</pre>
<p>Now create <i>debian/gbp.conf</i>:</p>

<pre>    [DEFAULT]
    upstream-branch = upstream
    debian-branch = master
    upstream-tag = upstream/%(version)s
    sign-tags = True
    pristine-tar = False
    pristine-tar-commit = False
    [import-orig]
    merge-mode = merge
    merge = False
</pre>
<p><b>gbp-import-orig</b>(1) requires a pre-existing upstream branch:</p>

<pre>    % git add debian/gbp.conf &amp;&amp; git commit -m &quot;create gbp.conf&quot;
    % git checkout --orphan upstream
    % git rm -rf .
    % git commit --allow-empty -m &quot;initial, empty branch for upstream source&quot;
    % git checkout -f master
</pre>
<p>Then we can import the upstream version:</p>

<pre>    % gbp import-orig --merge --merge-mode=replace ../foo_1.2.2.orig.tar.xz
</pre>
<p>Our upstream branch cannot be pushed to <b>dgit-repos</b>, but since we will need it whenever we import a new upstream version, we must push it somewhere. The usual choice is <b>salsa.debian.org</b>:</p>

<pre>    % git remote add -f origin salsa.debian.org:debian/foo.git
    % git push --follow-tags -u origin master upstream
</pre>
<p>You are now ready to proceed as above, making commits to both the upstream source and the <i>debian/</i> directory.</p> <h2>CONVERTING AN EXISTING PACKAGE</h2>
<p>This section explains how to convert an existing Debian package to this workflow. It should be skipped when debianising a new package.</p> <h3>No existing git history</h3>
<pre>    % dgit clone foo
    % cd foo
    % git remote add -f upstream https://some.upstream/foo.git
</pre> <h3>Existing git history using another workflow</h3>
<p>First, if you don't already have the git history locally, clone it, and obtain the corresponding orig.tar from the archive:</p>

<pre>    % git clone salsa.debian.org:debian/foo
    % cd foo
    % origtargz
</pre>
<p>Now dump any existing patch queue:</p>

<pre>    % git rm -rf debian/patches
    % git commit -m &quot;drop existing quilt patch queue&quot;
</pre>
<p>Then make new upstream tags available:</p>

<pre>    % git remote add -f upstream https://some.upstream/foo.git
</pre>
<p>Now you simply need to ensure that your git HEAD is dgit-compatible, i.e., it is exactly what you would get if you ran <b>dpkg-buildpackage -i'(?:^|/)\.git(?:/|$)' -I.git -S</b> and then unpacked the resultant source package.</p>
<p>To achieve this, you might need to delete <i>debian/source/local-options</i>. One way to have dgit check your progress is to run <b>dgit build-source</b>.</p>
<p>The first dgit push will require <i>--trust-changelog</i>. If this is the first ever dgit push of the package, consider passing <i>--deliberately-not-fast-forward</i> instead of <i>--trust-changelog</i>. This avoids introducing a new origin commit into your git history. (This origin commit would represent the most recent non-dgit upload of the package, but this should already be represented in your git history.)</p> <h2>SOURCE PACKAGE AND GIT CONFIGURATION</h2> <h3>dgit configuration</h3>
<p>We must tell dgit not to try to maintain a linear queue of patches to the upstream source:</p>

<pre>    git config dgit.default.quilt-mode single
</pre>
<p>This command should be executed in each git clone of this package, including your co-maintainer's. Don't set it more globally, because it is not a good default for working on Debian source packages in general.</p> <h3>debian/source/options</h3>
<p>We set a source package option to help dpkg handle changes to the upstream source:</p>

<pre>    auto-commit
</pre>
<p>You don't need to create this file if you are using the version 1.0 source package format.</p> <h2>BUILDING AND UPLOADING</h2>
<p>You can use <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1) for test builds. When you are ready to build just prior to an upload, use <b>dgit sbuild</b>, <b>dgit pbuilder</b> or <b>dgit</b> <b>cowbuilder</b>, as detailed in <b>dgit</b>(1). Routine source-only uploads can be made by just typing</p>

<pre>    % git debpush
</pre>
<p>The first time pass <i>--quilt=single</i>. This is especially important if you have converted the package from another workflow. See <b>git-debpush</b>(1).</p>
<p>If you need to upload to NEW, you will need to use <b>dgit push-built</b>. Remember to pass <i>--new</i> if the package is new in the target suite, and to git push to <b>salsa.debian.org</b> afterwards.</p>
<p>As another alternative to <b>dgit build</b> and friends, you can use a tool like <b>gitpkg</b>(1). This works because like dgit, <b>gitpkg</b>(1) enforces that HEAD has exactly the contents of the source package. <b>gitpkg</b>(1) is highly configurable, and one dgit user reports using it to produce and test multiple source packages, from different branches corresponding to each of the current Debian suites.</p> <h2>NEW UPSTREAM RELEASES</h2> <h3>Obtaining the release</h3>
<p><i>When upstream tags releases in git</i></p>

<pre>    % git fetch --tags upstream
</pre>
<p>If you want to package an untagged upstream commit (because upstream does not tag releases or because you want to package an upstream development snapshot), see &quot;Using untagged upstream commits&quot; above.</p>
<p><i>When upstream releases only tarballs</i></p>
<p>You will need the <i>debian/gbp.conf</i> from &quot;When upstream releases only tarballs&quot;, above. You will also need your upstream branch. Above, we pushed this to <b>salsa.debian.org</b>. You will need to clone or fetch from there, instead of relying on <b>dgit clone</b>/<b>dgit fetch</b> alone.</p>
<p>Then, either</p>

<pre>    % gbp import-orig ../foo_1.2.3.orig.tar.xz
</pre>
<p>or if you have a working watch file</p>

<pre>    % gbp import-orig --uscan
</pre>
<p>In the following, replace <i>1.2.3</i> with <i>upstream/1.2.3</i>.</p> <h3>Reviewing &amp; merging the release</h3>
<p>It's a good idea to preview the merge of the new upstream release. First, just check for any new or deleted files that may need accounting for in your copyright file:</p>

<pre>    % git diff --name-status --diff-filter=ADR master..1.2.3 -- . ':!debian'
</pre>
<p>You can then review the full merge diff:</p>

<pre>    % git merge-tree `git merge-base master 1.2.3` master 1.2.3 | $PAGER
</pre>
<p>Once you're satisfied with what will be merged, update your package:</p>

<pre>    % git merge 1.2.3
    % dch -v1.2.3-1 New upstream release.
    % git add debian/changelog &amp;&amp; git commit -m changelog
</pre>
<p>If you obtained a tarball from upstream, you are ready to try a build. If you merged a git tag from upstream, you will first need to generate a tarball:</p>

<pre>    % git deborig
</pre> <h2>HANDLING DFSG-NON-FREE MATERIAL</h2> <h3>When upstream tags releases in git</h3>
<p>We create a DFSG-clean tag to merge to master:</p>

<pre>    % git checkout -b pre-dfsg 1.2.3
    % git rm evil.bin
    % git commit -m &quot;upstream version 1.2.3 DFSG-cleaned&quot;
    % git tag -s 1.2.3+dfsg
    % git checkout master
    % git branch -D pre-dfsg
</pre>
<p>Before merging the new 1.2.3+dfsg tag to master, you should first determine whether it would be legally dangerous for the non-free material to be publicly accessible in the git history on <b>dgit-repos</b>.</p>
<p>If it would be dangerous, there is a big problem; in this case please consult your archive administrators (for Debian this is the dgit administrator dgit-owner@debian.org and the ftpmasters ftpmaster@ftp-master.debian.org).</p> <h3>When upstream releases only tarballs</h3>
<p>The easiest way to handle this is to add a <b>Files-Excluded</b> field to <i>debian/copyright</i>, and a <b>uversionmangle</b> setting in <i>debian/watch</i>. See <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1). Alternatively, see the <i>--filter</i> option detailed in <b>gbp-import-orig</b>(1).</p> <h2>FORWARDING PATCHES UPSTREAM</h2>
<p>The basic steps are:</p>
<dl> 
<dt>1.</dt> 
<dd>Create a new branch based off upstream's master branch.</dd> 
<dt>2.</dt> 
<dd><b><a href="/docs/linux/man/1-git-cherry-pick/">git-cherry-pick</a></b>(1) commits from your master branch onto your new branch.</dd> 
<dt>3.</dt> 
<dd>Push the branch somewhere and ask upstream to merge it, or use <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1) or <b><a href="/docs/linux/man/1-git-request-pull/">git-request-pull</a></b>(1).</dd>
</dl>
<p>For example (and it is only an example):</p>

<pre>    % # fork foo.git on GitHub
    % git remote add -f fork git@github.com:spwhitton/foo.git
    % git checkout -b fix-error upstream/master
    % git config branch.fix-error.pushRemote fork
    % git cherry-pick master^2
    % git push
    % # submit pull request on GitHub
</pre>
<p>Note that when you merge an upstream release containing your forwarded patches, git and dgit will transparently handle &quot;dropping&quot; the patches that have been forwarded, &quot;retaining&quot; the ones that haven't.</p> <h2>INCORPORATING NMUS</h2>
<pre>    % dgit pull
</pre>
<p>Alternatively, you can apply the NMU diff to your repository. The next push will then require <i>--trust-changelog</i>.</p> <h2>SEE ALSO</h2>
<p><b>dgit</b>(1), <b>dgit</b>(7), <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7)</p> <h2>AUTHOR</h2>
<p>The original developer and author of this manpage is Sean Whitton &lt;spwhitton@spwhitton.name&gt;. It contains contributions from other dgit contributors too - see the dgit copyright file.</p>
