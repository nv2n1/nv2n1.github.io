---
title: "git-debrebase(1)"
name: "git-debrebase"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-debrebase/"
description: "git-debrebase – tool to maintain series of Debian changes to upstream source"
---

<p>git-debrebase – tool to maintain series of Debian changes to upstream source</p> <h2>SYNOPSIS</h2>
<pre><code> git-debrebase [&lt;options...&gt;] [-- &lt;git-rebase options...&gt;]
 git-debrebase [&lt;options...&gt;] &lt;operation&gt; [&lt;operation options...&gt;</code></pre><h2>QUICK REFERENCE</h2>
<p>These are most of the commands you will regularly need:</p>

<pre> git debrebase -i                           # edit the patch queue
 git debrebase conclude &amp;&amp; git push         # push to eg salsa
 git debrebase conclude &amp;&amp; dgit push-source # source-only upload
 git debrebase new-upstream 1.2.3-1 [-i]    # uses tag, eg &quot;v1.2.3&quot;
 dpkg-buildpackage -uc -b                   # get test debs, at any time
</pre>
<p>To add patches, or edit the packaging, just make git commits. Ignore anything that may appear in debian/patches. Avoid using &quot;git pull&quot; and &quot;git merge&quot; without &quot;--ff-only&quot;.</p>
<p>When sharing branches, you should usually share a fast-forwarding branch (ie, use &quot;git-debrebase conclude&quot; (or &quot;prepush&quot;) before pushing.</p>
<p>git-debrebase has a special branch format, so see &quot;CONVERTING AN EXISTING PACKAGE&quot; in <b>dgit-maint-debrebase</b>(7).</p> <h2>GUIDE TO DOCUMENTATION</h2>
<p>This is the command line reference. There is also a detailed workflow tutorial at <b>dgit-maint-debrebase</b>(7) (on which the above &quot;QUICK REFERENCE&quot; is based). For background, theory of operation, and definitions see <b>git-debrebase</b>(5).</p>
<p>You should read this manpage in conjunction with &quot;TERMINOLOGY&quot; in <b>git-debrebase</b>(5), which defines many important terms used here.</p> <h2>PRINCIPAL OPERATIONS</h2>
<dl> 
<dt>git-debrebase [-- &lt;git-rebase options...&gt;]</dt> 
 
<dt>git-debrebase [-i &lt;further git-rebase options...&gt;]</dt> 
<dd>Unstitches and launders the branch. (See &quot;UNSTITCHING AND LAUNDERING&quot; below.) <p>Then, if any git-rebase options were supplied, edits the Debian delta queue, using git-rebase, by running</p>  <pre>    git rebase &lt;git-rebase options&gt; &lt;breakwater-tip&gt;
    </pre> <p>Do not pass a base branch argument: git-debrebase will supply that. Do not use --onto, or --fork-point. Useful git-rebase options include -i and --autosquash.</p> <p>If git-rebase stops for any reason, you may git-rebase --abort, --continue, or --skip, as usual. If you abort the git-rebase, the branch will still have been laundered, but everything in the rebase will be undone.</p> <p>The options for git-rebase must either start with &quot;-i&quot;, or be prececded by &quot;--&quot;, to distinguish them from options for git-debrebase.</p> <p>It is hazardous to use plain git-rebase on a git-debrebase branch, because git-rebase has a tendency to start the rebase too far back in history, and then drop important commits. See &quot;ILLEGAL OPERATIONS&quot; in <b>git-debrebase</b>(5)</p> </dd> 
<dt>git-debrebase status</dt> 
<dd>Analyses the current branch, both in terms of its contents, and the refs which are relevant to git-debrebase, and prints a human-readable summary. <p>To examine a commit, rather than your current branch, use &quot;git-debrebase examine&quot;.</p> <p>Please do not attempt to parse the output; it may be reformatted or reorganised in the future. Instead, use one of the &quot;UNDERLYING AND SUPPLEMENTARY OPERATIONS&quot; described below.</p> </dd> 
<dt>git-debrebase conclude</dt> 
<dd>Finishes a git-debrebase session, tidying up the branch and making it fast forward again. <p>Specifically: if the branch is unstitched, launders and restitches it, making a new pseudomerge. Otherwise, it is an error, unless --noop-ok.</p> </dd> 
<dt>git-debrebase quick</dt> 
<dd>Unconditionally launders and restitches the branch, consuming any ffq-prev and making a new pseudomerge. <p>If the branch is already laundered and stitched, does nothing.</p> </dd> 
<dt>git-debrebase prepush [--prose=&lt;for commit message&gt;]</dt> 
<dd>If the branch is unstitched, stitches it, consuming ffq-prev. <p>This is a good command to run before pushing to a git server. You should consider using <b>conclude</b> instead, because that launders the branch too.</p> </dd> 
<dt>git-debrebase stitch [--prose=&lt;for commit message&gt;]</dt> 
<dd>Stitches the branch, consuming ffq-prev. <p>If there is no ffq-prev, it is an error, unless --noop-ok.</p> <p>You should consider using <b>prepush</b> or <b>conclude</b> instead.</p> </dd> 
<dt>git-debrebase scrap</dt> 
<dd>Throws away all the work since the branch was last stitched. This is done by resetting you to ffq-prev and discarding all working tree changes. <p>If you are in the middle of a git-rebase, will abort that too.</p> <p>If there is nothing to scrap, it is an error, unless --noop-ok.</p> </dd> 
<dt>git-debrebase new-upstream &lt;new-version&gt; [&lt;upstream-details&gt;...] [--|-i &lt;git-rebase options...&gt;]</dt> 
<dd>Rebases the delta queue onto a new upstream version. In detail: <p>Firstly, checks that the proposed rebase seems to make sense: It is a snag unless the new upstream(s) are fast forward from the previous upstream(s) as found in the current breakwater anchor. And, in the case of a multi-piece upstream (a multi-component upstream, in dpkg-source terminology), if the pieces are not in the same order, with the same names.</p> <p>If all seems well, unstitches and launders the branch.</p> <p>Then, generates (in a private working area) a new anchor merge commit, on top of the breakwater tip, and on top of that a commit to update the version number in debian/changelog.</p> <p>Finally, starts a git-rebase of the delta queue onto these new commits.</p> <p>That git-rebase may complete successfully, or it may require your assistance, just like a normal git-rebase.</p> <p>If you git-rebase --abort, the whole new upstream operation is aborted, except for the laundering.</p> <p>&lt;new-version&gt; may be a whole new Debian version, including revision, or just the upstream part, in which case -1 will be appended to make the new Debian version.</p> <p>The &lt;upstream-details&gt; are, optionally, in order:</p> </dd>
</dl> <dl> 
<dt>&lt;upstream-commit-ish&gt;</dt> 
<dd>The new upstream branch (or commit-ish). The default is to look for one of these tags: <b>upstream/U U vU</b>, using the algorithm documented in UPSTREAM TAG SELECTION in <b><a href="/docs/linux/man/1-git-deborig/">git-deborig</a></b>(1). <p>It is a snag if the upstream contains a debian/ directory; if forced to proceed, git-debrebase will disregard the upstream's debian/ and take (only) the packaging from the current breakwater.</p> </dd> 
<dt>&lt;piece-name&gt; &lt;piece-upstream-commit-ish&gt;</dt> 
<dd>Specifies that this is a multi-piece upstream. May be repeated. <p>When such a pair is specified, git-debrebase will first combine the pieces of the upstream together, and then use the result as the combined new upstream.</p> <p>For each &lt;piece-name&gt;, the tree of the &lt;piece-upstream-commit-ish&gt; becomes the subdirectory &lt;piece-name&gt; in the combined new upstream (supplanting any subdirectory that might be there in the main upstream branch).</p> <p>&lt;piece-name&gt; has a restricted syntax: it may contain only ASCII alphanumerics and hyphens.</p> <p>The combined upstream is itself recorded as a commit, with each of the upstream pieces' commits as parents. The combined commit contains an annotation to allow a future git-debrebase new upstream operation to make the coherency checks described above.</p> </dd> 
<dt>&lt;git-rebase options&gt;</dt> 
<dd>These will be passed to git rebase. <p>If the upstream rebase is troublesome, -i may be helpful. As with plain git-debrebase, do not specify a base, or --onto, or --fork-point.</p> </dd>
</dl> <p>If you are planning to generate a .dsc, you will also need to have, or generate, actual orig tarball(s), which must be identical to the rev-spec(s) passed to git-debrebase. git-debrebase does not concern itself with source packages so neither helps with this, nor checks it. <b><a href="/docs/linux/man/1-git-deborig/">git-deborig</a></b>(1), <b><a href="/docs/linux/man/1-git-archive/">git-archive</a></b>(1), <b><a href="/docs/linux/man/1-dgit/">dgit</a></b>(1) and <b><a href="/docs/linux/man/1-gbp-import-orig/">gbp-import-orig</a></b>(1) may be able to help.</p> <dl> 
<dt>git-debrebase make-patches [--quiet-would-amend]</dt> 
<dd>Generate patches in debian/patches/ representing the changes made to upstream files. <p>It is not normally necessary to run this command explicitly. When uploading to Debian, dgit and git-debrebase will cooperate to regenerate patches as necessary. When working with pure git remotes, the patches are not needed.</p> <p>Normally git-debrebase make-patches will require a laundered branch. (A laundered branch does not contain any patches.) But if there are already some patches made by git-debrebase make-patches, and all that has happened is that more changes to upstream files have been committed, running it again can add the missing patches.</p> <p>If the patches implied by the current branch are not a simple superset of those already in debian/patches, make-patches will fail with exit status 7, and an error message. (The message can be suppressed with --quiet-would-amend.) If the problem is simply that the existing patches were not made by git-debrebase, using dgit quilt-fixup instead should succeed.</p> <p>If there are no (more) patches to make, it is an error, unless --noop-ok.</p> </dd> 
<dt>git-debrebase convert-from-unapplied [&lt;upstream-commit-ish&gt;]</dt> 
 
<dt>git-debrebase convert-from-gbp [&lt;upstream-commit-ish&gt;]</dt> 
<dd>Converts any of the following into a git-debrebase interchange branch:</dd>
</dl> <ul> <li>a gbp patches-unapplied branch (but not a gbp pq patch-queue branch)</li> <li>a patches-unapplied git packaging branch containing debian/patches, as used with quilt</li> <li>a git branch for a package which has no Debian delta - ie where upstream files are have not been modified in Debian, so there are no patches</li>
</ul> <p>(These two commands operate identically and are simply aliases.)</p>
<p>The conversion is done by generating a new anchor merge, converting any quilt patches as a delta queue, and dropping the patches from the tree.</p>
<p>The upstream commit-ish should correspond to the upstream branch or tag, if there is one. It is a snag if it is not an ancestor of HEAD, or if the history between the upstream and HEAD contains commits which make changes to upstream files. If it is not specified, the same algorithm is used as for git-debrebase new-upstream.</p>
<p>It is also a snag if the specified upstream has a debian/ subdirectory. This check exists to detect certain likely user errors, but if this situation is true and expected, forcing it is fine.</p>
<p>git-debrebase will try to look for the dgit archive view of the most recent release, and if it finds it will make a pseduomerge so that your new git-debrebase view is appropriately fast forward.</p>
<p>The result is a well-formed git-debrebase interchange branch. The result is also fast-forward from the original branch.</p>
<p>It is a snag if the new branch looks like it will have diverged, just as for a laundering/unstitching call to git-debrebase; See &quot;Establish the current branch's ffq-prev&quot;, below.</p>
<p>Note that it is dangerous not to know whether you are dealing with a (gbp) patches-unapplied branch containing quilt patches, or a git-debrebase interchange branch. At worst, using the wrong tool for the branch format might result in a dropped patch queue!</p> <dl> 
<dt>git-debrebase examine COMMITISH</dt> 
<dd>Analyses the contents of COMMITISH, and prints a human-readable summary. <p>As with &quot;git-debrebase status&quot;, please do not attempt to parse the output.</p> </dd>
</dl> <h2>UNDERLYING AND SUPPLEMENTARY OPERATIONS</h2>
<dl> 
<dt>git-debrebase breakwater</dt> 
<dd>Prints the breakwater tip commitid. If your HEAD branch is not fully laundered, prints the tip of the so-far-laundered breakwater.</dd> 
<dt>git-debrebase anchor</dt> 
<dd>Prints the breakwater anchor commitid.</dd> 
<dt>git-debrebase analyse</dt> 
<dd>Walks the history of the current branch, most recent commit first, back until the most recent anchor, printing the commit object id, and commit type and info (ie the semantics in the git-debrebase model) for each commit.</dd> 
<dt>git-debrebase record-ffq-prev</dt> 
<dd>Establishes the current branch's ffq-prev, as discussed in &quot;UNSTITCHING AND LAUNDERING&quot;, but does not launder the branch or move HEAD. <p>It is an error if the ffq-prev could not be recorded. It is also an error if an ffq-prev has already been recorded, unless --noop-ok.</p> </dd> 
<dt>git-debrebase convert-to-gbp</dt> 
<dd>Converts a laundered branch into a gbp patches-unapplied branch containing quilt patches. The result is not fast forward from the interchange branch, and any ffq-prev is deleted. <p>This is provided mostly for the test suite and for unusual situations. It should only be used with care and with a proper understanding of the underlying theory.</p> <p>Be sure to not accidentally treat the result as a git-debrebase branch, or you will drop all the patches!</p> </dd> 
<dt>git-debrebase convert-from-dgit-view [&lt;convert-options&gt;] [upstream]</dt> 
<dd>Converts any dgit-compatible git branch corresponding to a (possibly hypothetical) 3.0 quilt dsc source package into a git-debrebase-compatible branch. <p>This operation should not be used if the branch is already in git-debrebase form. Normally git-debrebase will refuse to continue in this case (or silently do nothing if the global --noop-ok option is used).</p> <p>Some representation of the original upstream source code will be needed. If <i>upstream</i> is supplied, that must be a suitable upstream commit. By default, git-debrebase will look first for git tags (as for new-upstream), and then for orig tarballs which it will ask dgit to process.</p> <p>The upstream source must be exactly right and all the patches in debian/patches must be up to date. Applying the patches from debian/patches to the upstream source must result in exactly your HEAD.</p> <p>The output is laundered and stitched. The resulting history is not particularly pretty, especially if orig tarball(s) were imported to produce a synthetic upstream commit.</p> <p>The available convert-options are as follows. (These must come after convert-from-dgit-view.)</p> </dd>
</dl> <dl> 
<dt>--[no-]diagnose</dt> 
<dd>Print additional error messages to help diagnose failure to find an appropriate upstream. --no-diagnose is the default.</dd> 
<dt>--build-products-dir</dt> 
<dd>Directory to look in for orig tarballs. The default is the git config option dgit.default.build-products-dir or failing that, &quot;..&quot;. Passed on to dgit, if git-debrebase invokes dgit.</dd> 
<dt>--[no-]origs</dt> 
<dd>Whether to try to look for or use any orig tarballs. --origs is the default.</dd> 
<dt>--[no-]tags</dt> 
<dd>Whether to try to look for or use any upstream git tags. --tags is the default.</dd> 
<dt>--always-convert-anyway</dt> 
<dd>Perform the conversion operation, producing unpleasant extra history, even if the branch seems to be in git-debrebase form already. This should not be done unless necessary, and it should not be necessary.</dd>
</dl> 
<dl> 
<dt>git-debrebase forget-was-ever-debrebase</dt> 
<dd>Deletes the ffq-prev and debrebase-last refs associated with this branch, that git-debrebase and dgit use to determine whether this branch is managed by git-debrebase, and what previous head may need to be stitched back in. <p>This can be useful if you were just playing with git-debrebase, and have used git-reset --hard to go back to a commit before your experiments.</p> <p>Do not use this if you expect to run git-debrebase on the branch again.</p> </dd>
</dl> <h2>OPTIONS</h2>
<p>This section documents the general options to git-debrebase (ie, the ones which immediately follow git-debrebase or git debrebase on the command line). Individual operations may have their own options which are docuented under each operation.</p>
<dl> 
<dt>-f&lt;snag-id&gt;</dt> 
<dd>Turns snag(s) with id &lt;snag-id&gt; into warnings. <p>Some troublesome things which git-debrebase encounters are <b>snag</b>s. (The specific instances are discussed in the text for the relevant operation.)</p> <p>When a snag is detected, a message is printed to stderr containing the snag id (in the form &quot;-f&lt;snag-id&gt;&quot;), along with some prose.</p> <p>If snags are detected, git-debrebase does not continue, unless the relevant -f&lt;snag-id&gt; is specified, or --force is specified.</p> </dd> 
<dt>--force</dt> 
<dd>Turns all snags into warnings. See the -f&lt;snag-id&gt; option. <p>Do not invoke git-debrebase --force in scripts and aliases; instead, specify the particular -f&lt;snag-id&gt; for expected snags.</p> </dd> 
<dt>--noop-ok</dt> 
<dd>Suppresses the error in some situations where git-debrebase does nothing, because there is nothing to do. <p>The specific instances are discussed in the text for the relvant operation.</p> </dd> 
<dt>--anchor=&lt;commit-ish&gt;</dt> 
<dd>Treats &lt;commit-ish&gt; as an anchor. This overrides the usual logic which automatically classifies commits as anchors, pseudomerges, delta queue commits, etc. <p>It also disables some coherency checks which depend on metadata extracted from its commit message, so it is a snag (&quot;-fanchor-treated&quot;) if &lt;commit-ish&gt; is the anchor for the previous upstream version in git-debrebase new-upstream operations. You have to check yourself that the new upstream is fast forward from the old one, and has the right components (as if applicable).</p> </dd> 
<dt>--dgit=&lt;program&gt;</dt> 
<dd>Run &lt;program&gt;, instead of dgit from PATH, when invocation of dgit is necessary. This is provided mostly for the benefit of the test suite.</dd> 
<dt>-D</dt> 
<dd>Requests (more) debugging. May be repeated.</dd> 
<dt>--experimental-merge-resolution</dt> 
<dd>No-op option still accepted for compatibilty. <p>In previous versions this enabled attempting to handle general merges, but that attempt is now made unconditonally.</p> </dd>
</dl> <h2>UNSTITCHING AND LAUNDERING</h2>
<p>Several operations unstitch and launder the branch first. In detail this means:</p> <h3>Establish the current branch's ffq-prev</h3>
<p>If ffq-prev is not yet recorded, git-debrebase checks that the current branch is ahead of relevant remote tracking branches. The relevant branches depend on the current branch (and its git configuration) and are as follows:</p>
<ul> <li>The branch that git would merge from (remote.&lt;branch&gt;.merge, remote.&lt;branch&gt;.remote);</li> <li>The branch git would push to, if different (remote.&lt;branch&gt;.pushRemote etc.);</li> <li>For local dgit suite branches, the corresponding tracking remote;</li> <li>If you are on &quot;master&quot;, remotes/dgit/dgit/sid.</li>
</ul>
<p>The apparently relevant ref names to check are filtered through branch.&lt;branch&gt;.ffq-ffrefs, which is a semicolon-separated list of glob patterns, each optionally preceded by !; first match wins.</p>
<p>In each case it is a snag if the local HEAD is behind the checked remote, or if local HEAD has diverged from it. All the checks are done locally using the remote tracking refs: git-debrebase does not fetch anything from anywhere.</p>
<p>If these checks pass, or are forced, git-debrebse then records the current tip as ffq-prev.</p> <h3>Examine the branch</h3>
<p>git-debrebase analyses the current HEAD's history to find the anchor in its breakwater, and the most recent breakwater tip.</p> <h3>Rewrite the commits into laundered form</h3>
<p>Mixed debian+upstream commits are split into two commits each. Delta queue (upstream files) commits bubble to the top. Pseudomerges, and quilt patch additions, are dropped.</p>
<p>This rewrite will always succeed, by construction. The result is the laundered branch.</p> <h2>SEE ALSO</h2>
<p><b>git-debrebase</b>(5), <b>dgit-maint-debrebase</b>(7), <b><a href="/docs/linux/man/1-dgit/">dgit</a></b>(1), <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7)</p>
