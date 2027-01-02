---
title: "dgit-maint-debrebase(7)"
name: "dgit-maint-debrebase"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dgit-maint-debrebase/"
description: "dgit – tutorial for package maintainers, using a workflow centered around git-debrebase(1)"
---

<p>dgit – tutorial for package maintainers, using a workflow centered around git-debrebase(1)</p> <h2>INTRODUCTION</h2>
<p>This document describes elements of a workflow for maintaining a non-native Debian package using <b>git-debrebase</b> and <b>git-debpush</b>, and a little <b>dgit</b>. We maintain the Debian delta as a series of git commits on our master branch. We use <b>git-debrebase</b>(1) to shuffle our branch such that this series of git commits appears at the end of the branch. All the public git history is fast-forwarding, i.e., we do not rewrite and force-push.</p>
<p>Some advantages of this workflow:</p>
<ul> <li>Manipulate the delta queue using the full power of <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1), instead of relying on <b><a href="/docs/linux/man/1-quilt/">quilt</a></b>(1), and without having to switch back and forth between patches-applied and patches-unapplied branches when committing changes and trying to build, as with <b>gbp-pq</b>(1).</li> <li>If you are using 3.0 (quilt), provide your delta queue as a properly separated series of quilt patches in the source package that you upload to the archive (unlike with <b>dgit-maint-merge</b>(7)).</li> <li>Avoid the git tree being dirtied by the application or unapplication of patches, as they are always applied.</li> <li>Benefit from dgit &amp; tag2upload's safety catches. In particular, ensure that your upload always matches exactly your git HEAD.</li> <li>Provide your full git history in a standard format on <b>dgit-repos</b>, where it can benefit downstream dgit users, such as people using dgit to do an NMU (see <b>dgit-nmu-simple</b>(7) and <b>dgit-user</b>(7)).</li> <li>Minimise the amount you need to know about 3.0 (quilt) in order to maintain Debian source packages which use that format.</li>
</ul>
<p>This workflow is appropriate for packages where the Debian delta contains multiple pieces which interact, or which you don't expect to be able to upstream soon. For packages with simple and/or short-lived Debian deltas, use of <b>git-debrebase</b>(1) introduces unneeded complexity. For such packages, consider the workflow described in <b>dgit-maint-merge</b>(7).</p> <h2>INITIAL DEBIANISATION</h2>
<p>This section explains how to start using this workflow with a new package. It should be skipped when converting an existing package to this workflow.</p> <h3>When upstream tags releases in git</h3>
<p>Suppose that the latest stable upstream release is 1.2.2, and this has been tagged '1.2.2' by upstream.</p>

<pre>    % git clone -oupstream https://some.upstream/foo.git
    % cd foo
    % git verify-tag 1.2.2
    % git reset --hard 1.2.2
    % git remote add -f origin git@salsa.debian.org:debian/foo.git
    % git push --follow-tags -u origin master
</pre>
<p>The final command also has the effect of detaching your master branch from the upstream remote, so that git doesn't try to push anything there, or merge unreleased upstream commits.</p>
<p>Now go ahead and Debianise your package. Make commits on the master branch, adding things in the <i>debian/</i> directory, or patching the upstream source. For technical reasons, <b>it is essential that your</b> <b>first commit introduces the debian/ directory containing at least one</b> <b>file, and does nothing else.</b> In other words, make a commit introducing <i>debian/</i> before patching the upstream source.</p>
<p>Finally, you need an orig tarball:</p>

<pre>    % git deborig
</pre>
<p>See <b>git-deborig</b>(1) if this fails.</p>
<p>This tarball is ephemeral and easily regenerated, so we don't commit it anywhere (e.g. with tools like <b>pristine-tar</b>(1)).</p>
<p><i>Comparing upstream's tarball releases</i></p>

<p>The above assumes that you know how to build the package from git and that doing so is straightforward.</p><p>If, as a user of the upstream source, you usually build from upstream tarball releases, rather than upstream git tags, you will sometimes find that the git tree doesn't contain everything that is in the tarball.</p>
<p>Additional build steps may be needed. For example, you may need your <i>debian/rules</i> to run autotools.</p>
<p>You can compare the upstream tarball release, and upstream git tag, within git, by importing the tarball into git as described in the next section, using a different value for 'upstream-tag', and then using <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) to compare the imported tarball to the release tag.</p> <p><i>Using untagged upstream commits</i></p>

<p>Sometimes upstream does not tag their releases, or you want to package an unreleased git snapshot. In such a case you can create your own upstream release tag, of the form <b>upstream/</b><i>ver</i>, where <i>ver</i> is the upstream version you plan to put in <i>debian/changelog</i>. The <b>upstream/</b> prefix ensures that your tag will not clash with any tags upstream later creates.</p><p>For example, suppose that the latest upstream release is 1.2.2 and you want to package git commit ab34c21 which was made on 2013-12-11. A common convention is to use the upstream version number 1.2.2+git20131211.ab34c21 and so you could use</p>

<pre>    % git tag -s upstream/1.2.2+git20131211.ab34c21 ab34c21
</pre> <p>to obtain a release tag, and then proceed as above.</p>
<p>One can generate such a versioned tag using git show's --pretty option. e.g.:</p>

<pre>    % git tag -s upstream/$(git show --date=format:%Y%m%d --pretty=format:&quot;1.2.2+git%cd.%h&quot; --quiet upstream/main) upstream/main
</pre>  <h3>When upstream releases only tarballs</h3>
<p>Because we want to work in git, we need a virtual upstream branch with virtual release tags. <b>gbp-import-orig</b>(1) can manage this for us. To begin</p>

<pre>    % mkdir foo
    % cd foo
    % git init
    % git checkout -b upstream
    % gbp import-orig \
        --upstream-branch=upstream --debian-branch=master \
        --upstream-tag='upstream/%(version)s' \
        --sign-tags --no-pristine-tar \
        ../foo_1.2.2.orig.tar.xz
    % git branch -f upstream
</pre>
<p>This should leave you on the master branch. Next, our upstream branch cannot be pushed to <b>dgit-repos</b>, but since we will need it whenever we import a new upstream version, we must push it somewhere. The usual choice is <b>salsa.debian.org</b>:</p>

<pre>    % git remote add -f origin salsa.debian.org:debian/foo.git
    % git push --follow-tags -u origin master upstream
</pre>
<p>You are now ready to proceed as above, making commits to the <i>debian/</i> directory and to the upstream source. As above, for technical reasons, <b>it is essential that your first commit introduces</b> <b>the debian/ directory containing at least one file, and does nothing</b> <b>else.</b> In other words, make a commit introducing <i>debian/</i> before patching the upstream source.</p>
<p>A convenient way to ensure this requirement is satisfied is to start by creating <i>debian/gbp.conf</i>:</p>

<pre>    [DEFAULT]
    upstream-branch = upstream
    debian-branch = master
    upstream-tag = upstream/%(version)s
    sign-tags = True
    pristine-tar = False
    pristine-tar-commit = False
    [import-orig]
    merge = False
</pre>
<p>and commit that:</p>

<pre>    % git add debian/gbp.conf &amp;&amp; git commit -m &quot;create gbp.conf&quot;
</pre>
<p>Note that we couldn't create <i>debian/gbp.conf</i> before now for the same technical reasons which require our first commit to introduce <i>debian/</i> without patching the upstream source. That's why we had to pass a lot of options to our first call to <b>gbp-import-orig</b>(1).</p> <h2>CONVERTING AN EXISTING PACKAGE</h2>
<p>This section explains how to convert an existing Debian package to this workflow. It should be skipped when debianising a new package.</p>
<p>If you have an existing git history that you have pushed to an ordinary git server like <b>salsa.debian.org</b>, we start with that. If you don't already have it locally, you'll need to clone it, and obtain the corresponding orig.tar from the archive:</p>

<pre>    % git clone salsa.debian.org:debian/foo
    % cd foo
    % dgit setup-new-tree
    % origtargz
</pre>
<p>If you don't have any existing git history, or you have history only on the special <b>dgit-repos</b> server, we start with <b>dgit clone</b>:</p>

<pre>    % dgit clone foo
    % cd foo
</pre>
<p>Then we make new upstream tags available:</p>

<pre>    % git remote add -f upstream https://some.upstream/foo.git
</pre>
<p>We now use a <b>git debrebase convert-from-*</b> command to convert your existing history to the <b>git-debrebase</b>(5) data model. Which command you should use depends on some facts about your repository:</p>
<dl> 
<dt>(A) There is no delta queue.</dt> 
<dd>If there do not exist any Debian patches, use</dd>
</dl> 
<pre>    % git debrebase convert-from-gbp
</pre> 
<dl> 
<dt>(B) There is a delta queue, and patches are unapplied.</dt> 
<dd>This is the standard <b>git-buildpackage</b>(1) workflow: there are Debian patches, but the upstream source is committed to git without those patches applied. Use</dd>
</dl> 
<pre>    % git debrebase convert-from-gbp
</pre> <p>If you were not previously using dgit to upload your package (i.e. you were not using the workflow described in <b>dgit-maint-gbp</b>(7)), and you happen to have run <b>dgit fetch sid</b> in this clone of the repository, you will need to pass <i>--fdiverged</i> to this command.</p> <dl> 
<dt>(C) There is a delta queue, and patches are applied.</dt> 
<dd>Use</dd>
</dl> 
<pre>    % git debrebase convert-from-dgit-view
</pre> 
<p>Finally, you need to ensure that your git HEAD is dgit-compatible, i.e., it is exactly what you would get if you deleted .git, invoked <b>dpkg-buildpackage -S</b>, and then unpacked the resultant source package.</p>
<p>To achieve this, you might need to delete <i>debian/source/local-options</i>. One way to have dgit check your progress is to run <b>dgit build-source</b>.</p> <h2>GIT CONFIGURATION</h2>
<p><b>git-debrebase</b>(1) does not yet support using <b>git merge</b> to merge divergent branches of development (see &quot;OTHER MERGES&quot; in <b>git-debrebase</b>(5)). You should configure git such that <b>git pull</b> does not try to merge:</p>

<pre>    % git config --local pull.rebase true
</pre>
<p>Now when you pull work from other Debian contributors, git will rebase your work on top of theirs.</p>
<p>If you use this clone for upstream development in addition to Debian packaging work, you may not want to set this global setting. Instead, see the <b>branch.autoSetupRebase</b> and <b>branch.&lt;name&gt;.rebase</b> settings in <b>git-config</b>(5).</p> <h2>IMPORTING NEW UPSTREAM RELEASES</h2>
<p>There are two steps: obtaining git refs that correspond to the new release, and importing that release using <b>git-debrebase</b>(1).</p> <h3>Obtaining the release</h3>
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
</pre> <h3>Importing the release</h3>
<pre>    % git debrebase new-upstream 1.2.3
</pre>
<p>This invocation of <b>git-debrebase</b>(1) involves a git rebase. You may need to resolve conflicts if the Debian delta queue does not apply cleanly to the new upstream source.</p>
<p>If all went well, you can now review the merge of the new upstream release:</p>

<pre>    git diff debian/1.2.2-1..HEAD -- . ':!debian'
</pre>
<p>Also, diff with <i>--name-status</i> and <i>--diff-filter=ADR</i> to see just the list of added or removed files, which is useful to determine whether there are any new or deleted files that may need accounting for in your copyright file.</p>
<p>If you obtained a tarball from upstream, you are ready to try a build. If you merged a git tag from upstream, you will first need to generate a tarball:</p>

<pre>    % git deborig
</pre> <h2>EDITING THE DEBIAN PACKAGING</h2>
<p>Just make commits on master that change the contents of <i>debian/</i>.</p> <h2>EDITING THE DELTA QUEUE</h2> <h3>Adding new patches</h3>
<p>Adding new patches is straightforward: just make commits touching only files outside of the <i>debian/</i> directory. You can also use tools like <b><a href="/docs/linux/man/1-git-revert/">git-revert</a></b>(1), <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1) and <b><a href="/docs/linux/man/1-git-cherry-pick/">git-cherry-pick</a></b>(1).</p> <h3>Editing patches: starting a debrebase</h3>
<p><b>git-debrebase</b>(1) is a wrapper around <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) which allows us to edit, re-order and delete patches. Run</p>

<pre>    % git debrebase -i
</pre>
<p>to start an interactive rebase. You can edit, re-order and delete commits just as you would during <b>git rebase -i</b>.</p> <h3>Editing patches: finishing a debrebase</h3>
<p>After completing the git rebase, your branch will not be a fast-forward of the git HEAD you had before the rebase. This means that we cannot push the branch anywhere. If you are ready to upload, <b>dgit push-source</b> (or <b>dgit push-built</b>) will take care of fixing this up for you.</p>
<p>If you are not yet ready to upload, and want to push your branch to a git remote such as <b>salsa.debian.org</b>,</p>

<pre>    % git debrebase conclude
</pre>
<p>Note that each time you conclude a debrebase you introduce a pseudomerge into your git history, which may make it harder to read. Try to do all of the editing of the delta queue that you think will be needed for this editing session in a single debrebase, so that there is a single debrebase stitch.</p> <h2>BUILDING AND UPLOADING</h2>
<p>You can use <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1) for test builds. When you are ready to build just prior to an upload, use <b>dgit sbuild</b>, <b>dgit pbuilder</b> or <b>dgit</b> <b>cowbuilder</b>. Routine source-only uploads can be made by just typing</p>

<pre>    % git debpush
</pre>
<p>The first time pass <i>--quilt=linear</i>. This is especially important if you have converted the package from another workflow. See <b>git-debpush</b>(1).</p>
<p>If you need to upload to NEW, you will need to use <b>dgit push-built</b>. Remember to pass <i>--new</i> if the package is new in the target suite, and to git push to <b>salsa.debian.org</b> afterwards.</p>
<p>In some cases where you used <b>git debrebase convert-from-gbp</b> since the last upload, and you are uploading with dgit, it is not possible for dgit to make your history fast-forwarding from the history on <b>dgit-repos</b>. In such cases you will have to pass <i>--trust-changelog</i> to dgit. git-debrebase will normally tell you if this will be needed. (git-debpush handles this transparently.)</p>
<p>Right before uploading, if you did not just already do so, you might want to have <b>git-debrebase</b>(1) shuffle your branch such that the Debian delta queue appears right at the tip of the branch you will push:</p>

<pre>    % git debrebase quick
    % git debpush
</pre>
<p>Note that this will introduce a new pseudomerge.</p> <h2>HANDLING DFSG-NON-FREE MATERIAL</h2> <h3>Illegal material</h3>
<p>Here we explain how to handle material that is merely DFSG-non-free. Material which is legally dangerous (for example, files which are actually illegal) cannot be handled this way.</p>
<p>If you encounter possibly-legally-dangerous material in the upstream source code you should seek advice. It is often best not to make a fuss on a public mailing list (at least, not at first). Instead, email your archive administrators. For Debian that is <br/> To: dgit-owner@debian.org, ftpmaster@ftp-master.debian.org</p> <h3>DFSG-non-free: When upstream tags releases in git</h3>
<p>Our approach is to maintain a DFSG-clean upstream branch, and create tags on this branch for each release that we want to import. We then import those tags per &quot;Importing the release&quot;, above. In the case of a new package, we base our initial Debianisation on our first DFSG-clean tag.</p>
<p>For the first upstream release that requires DFSG filtering:</p>

<pre>    % git checkout -b upstream-dfsg 1.2.3
    % git rm evil.bin
    % git commit -m &quot;upstream version 1.2.3 DFSG-cleaned&quot;
    % git tag -s 1.2.3+dfsg
    % git checkout master
</pre>
<p>Now either proceed with &quot;Importing the release&quot; on the 1.2.3+dfsg tag, or in the case of a new package,</p>

<pre>    % git branch --unset-upstream
    % git reset --hard 1.2.3+dfsg
</pre>
<p>and proceed with &quot;INITIAL DEBIANISATION&quot;.</p>
<p>For subsequent releases (whether or not they require additional filtering):</p>

<pre>    % git checkout upstream-dfsg
    % git merge 1.2.4
    % git rm further-evil.bin # if needed
    % git commit -m &quot;upstream version 1.2.4 DFSG-cleaned&quot; # if needed
    % git tag -s 1.2.4+dfsg
    % git checkout master
    % # proceed with &quot;Importing the release&quot; on 1.2.4+dfsg tag
</pre>
<p>Our upstream-dfsg branch cannot be pushed to <b>dgit-repos</b>, but since we will need it whenever we import a new upstream version, we must push it somewhere. Assuming that you have already set up an origin remote per the above,</p>

<pre>    % git push --follow-tags -u origin master upstream-dfsg
</pre> <h3>DFSG-non-free: When upstream releases only tarballs</h3>
<p>The easiest way to handle this is to add a <b>Files-Excluded</b> field to <i>debian/copyright</i>, and a <b>uversionmangle</b> setting in <i>debian/watch</i>. See <b><a href="/docs/linux/man/1-uscan/">uscan</a></b>(1). Alternatively, see the <i>--filter</i> option detailed in <b>gbp-import-orig</b>(1).</p> <h2>INCORPORATING NMUS</h2>
<p>In the simplest case,</p>

<pre>    % dgit fetch
    % git merge --ff-only dgit/dgit/sid
</pre>
<p>If that fails, because your branch and the NMUers' work represent divergent branches of development, you have a number of options. Here we describe the two simplest.</p>
<p>Note that you should not try to resolve the divergent branches by editing files in <i>debian/patches</i>. Changes there would either cause trouble, or be overwritten by <b>git-debrebase</b>(1).</p> <h3>Rebasing your work onto the NMU</h3>
<pre>    % git rebase dgit/dgit/sid
</pre>
<p>If the NMUer added new commits modifying the upstream source, you will probably want to debrebase before your next upload to tidy those up.</p>
<p>For example, the NMUer might have used <b><a href="/docs/linux/man/1-git-revert/">git-revert</a></b>(1) to unapply one of your patches. A debrebase can be used to strip both the patch and the reversion from the delta queue.</p> <h3>Manually applying the debdiff</h3>
<p>If you cannot rebase because you have already pushed to <b>salsa.debian.org</b>, say, you can manually apply the NMU debdiff, commit and debrebase. The next <b>dgit push</b> will require <i>--trust-changelog</i>.</p> <h2>HINTS AND TIPS</h2> <h3>Minimising pseudomerges</h3>
<p>Above we noted that each time you conclude a debrebase, you introduce a pseudomerge into your git history, which may make it harder to read.</p>
<p>A simple convention you can use to minimise the number of pseudomerges is to <b>git debrebase conclude</b> only right before you upload or push to <b>salsa.debian.org</b>.</p>
<p>It is possible, though much less convenient, to reduce the number of pseudomerges yet further. We debrebase only (i) when importing a new release, and (ii) right before uploading. Instead of editing the existing delta queue, you append fixup commits (and reversions of commits) that alter the upstream source to the required state. You can push and pull to and from <b>salsa.debian.org</b> during this. Just before uploading, you debrebase, once, to tidy everything up.</p> <h3>The debian/patches directory</h3>
<p>In this workflow, <i>debian/patches</i> is purely an output of <b>git-debrebase</b>(1). You should not make changes there. They will either cause trouble, or be ignored and overwritten by <b>git-debrebase</b>(1).</p>
<p><i>debian/patches</i> will often be out-of-date because <b>git-debrebase</b>(1) will only regenerate it when it needs to. So you should not rely on the information in that directory. When preparing patches to forward upstream, you should use <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1) on git commits, rather than sending files from <i>debian/patches</i>.</p> <h3>Upstream branches</h3>
<p>In this workflow, we specify upstream tags rather than any branches.</p>
<p>Except when (i) upstream releases only tarballs, (ii) we require DFSG filtering, or (iii) you also happen to be involved in upstream development, we do not maintain any local branch corresponding to upstream, except temporary branches used to prepare patches for forwarding, and the like.</p>
<p>The idea here is that from Debian's point of view, upstream releases are immutable points in history. We want to make sure that we are basing our Debian package on a properly identified upstream version, rather than some arbitrary commit on some branch. Tags are more useful for this.</p>
<p>Upstream's branches remain available as the git remote tracking branches for your upstream remote, e.g. <i>remotes/upstream/master</i>.</p> <h3>The first ever dgit push</h3>
<p>If this is the first ever dgit push of the package to this suite, consider passing <i>--deliberately-not-fast-forward</i> instead of <i>--trust-changelog</i>. This avoids introducing a new origin commit into your git history. (This origin commit would represent the most recent non-dgit upload of the package, but this should already be represented in your git history.)</p> <h3>Inspecting the history</h3>
<p>The git history made by git-debrebase can seem complicated. Here are some suggestions for helpful invocations of gitk and git. They can be adapted for other tools like <b><a href="/docs/linux/man/1-tig/">tig</a></b>(1), <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1), magit, etc.</p>
<p>History of package in Debian, disregarding history from upstream:</p>

<pre>    % gitk --first-parent
</pre>

<p>In a laundered branch, the delta queue is at the top.</p>
<p>History of the packaging, excluding the delta queue:</p>

<pre>    % gitk :/debian :!/debian/patches
</pre>
<p>Just the delta queue (i.e. Debian's changes to upstream):</p>

<pre>    % gitk --first-parent -- :/ :!/debian
</pre>
<p>Full history including old versions of the delta queue:</p>

<pre>    % gitk --date-order
</pre>

<p>The &quot;Declare fast forward&quot; commits you see have an older history (usually, an older delta queue) as one parent, and a newer history as the other. --date-order makes gitk show the delta queues in the right order.</p>
<p>Complete diff since the last upload:</p>

<pre>    % git diff dgit/dgit/sid..HEAD -- :/ :!/debian/patches
</pre>

<p>This includes changes to upstream files.</p>
<p>Interdiff of delta queue since last upload, if you really want it:</p>

<pre>    % git debrebase make-patches
    % git diff dgit/dgit/sid..HEAD -- debian/patches
</pre>
<p>And of course there is:</p>

<pre>    % git debrebase status
</pre> <h3>Alternative ways to start a debrebase</h3>
<p>Above we started an interactive debrebase by invoking <b>git-debrebase</b>(1) like this:</p>

<pre>    % git debrebase -i
</pre>
<p>It is also possible to perform a non-interactive rebase, like this:</p>

<pre>    % git debrebase -- [git-rebase options...]
</pre>
<p>A third alternative is to have <b>git-debrebase</b>(1) shuffle all the Debian changes to the end of your branch, and then manipulate them yourself using <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) directly. For example,</p>

<pre>    % git debrebase
    % git rebase -i HEAD~5      # there are 4 Debian patches
</pre>
<p>If you take this approach, you should be very careful not to start the rebase too early, including before the most recent pseudomerge. git-rebase without a base argument will often start the rebase too early, and should be avoided. Run git-debrebase instead. See also &quot;ILLEGAL OPERATIONS&quot; in <b>git-debrebase</b>(5).</p> <h2>SEE ALSO</h2>
<p><b>dgit</b>(1), <b>dgit</b>(7), <b>git-debrebase</b>(1), <b>git-debrebase</b>(5), <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7)</p> <h2>AUTHOR</h2>
<p>The original developer and author of this manpage is Sean Whitton &lt;spwhitton@spwhitton.name&gt;. It contains contributions from other dgit contributors too - see the dgit copyright file.</p>
