---
title: "dgit(7)"
name: "dgit"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dgit/"
description: "dgit – principles of operation"
---

<p>dgit – principles of operation</p> <h2>SUMMARY</h2>
<p><b>dgit</b> treats the Debian archive as a version control system, and bidirectionally gateways between the archive and git. The git view of the package can contain the usual upstream git history, and will be augmented by commits representing uploads done by other developers not using dgit. This git history is stored in a canonical location known as <b>dgit-repos</b> which lives on a dedicated git server.</p>
<p>git branches suitable for use with dgit can be edited directly in git, and used directly for building binary packages. They can be shared using all conventional means for sharing git branches. It is not necessary to use dgit to work with dgitish git branches. However, dgit is (usually) needed in order to convert to or from Debian-format source packages.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b>dgit</b>(1)</dt> 
<dd>Reference manual and documentation catalogue.</dd> 
<dt><b>dgit-*</b><b>(7)</b></dt> 
<dd>Tutorials and workflow guides. See dgit(1) for a list.</dd>
</dl> <h2>MODEL</h2>
<p>You may use any suitable git workflow with dgit, provided you satisfy dgit's requirements:</p>
<p>dgit maintains a pseudo-remote called <b>dgit</b>, with one branch per suite. This remote cannot be used with plain git.</p>
<p>The <b>dgit-repos</b> repository for each package contains one ref per suite named <b>refs/dgit/</b><i>suite</i>. These should be pushed to only by dgit. They are fast forwarding. Each push on this branch corresponds to an upload (or attempted upload).</p>
<p>However, it is perfectly fine to have other branches in dgit-repos; the dgit-repos repo for the package can even be the same as the `origin' remote, although this is not generally the case in Debian.</p>
<p>dgit push-* will also make signed tags called <b>archive/debian/</b><i>version</i> (with version encoded a la DEP-14) and push them to dgit-repos. These are used at the server to authenticate pushes.</p>
<p>Uploads made by dgit contain an additional field <b>Dgit</b> in the source package .dsc. (This is added by dgit push-*.) This specifies: a commit (an ancestor of the dgit/suite branch) whose tree is identical to the unpacked source upload; the distro to which the upload was made; a tag name which can be used to fetch the git commits; and a url to use as a hint for the dgit git server for that distro.</p>
<p>Uploads not made by dgit are represented in git by commits which are synthesised by dgit. The tree of each such commit corresponds to the unpacked source; there is a commit with the contents, and a pseudo-merge from last known upload - that is, from the contents of the dgit/suite branch. Depending on the source package format, the contents commit may have a more complex structure, but ultimately it will be a convergence of stubby branches from origin commits representing the components of the source package.</p>
<p>dgit expects trees that it works with to have a <b>dgit</b> (pseudo) remote. This refers to the dgit-created git view of the corresponding archive.</p>
<p>The dgit archive tracking view is synthesised locally, on demand, by each copy of dgit. The tracking view is always a descendant of the dgit-repos suite branch (if one exists), but may be ahead of it if uploads have been done without dgit. The archive tracking view is always fast forwarding within each suite.</p>
<p>dgit push-* can operate on any commit which is a descendant of the suite tracking branch.</p>
<p>dgit does not make a systematic record of its imports of orig tarball(s). So it does not work by finding git tags or branches referring to orig tarball(s). The orig tarballs are downloaded (by dgit clone) into the parent directory, as with a traditional (non-gitish) dpkg-source workflow. You need to retain these tarballs in the parent directory for dgit build and dgit push-*. (They are not needed for purely-git-based workflows.)</p>
<p>dgit repositories could be cloned with standard (git) methods. However, the dgit repositories do not contain uploads not made with dgit. And for sourceful builds / uploads the orig tarball(s) will need to be present in the parent directory.</p>
<p>To a user looking at the archive, changes pushed in a simple NMU using dgit look like reasonable changes made in an NMU: in a `3.0 (quilt)' package the delta from the previous upload is recorded in new patch(es) constructed by dpkg-source.</p> <h2>COMBINED SUITES</h2>
<p>dgit can synthesize a combined view of several underlying suites. This is requested by specifying, for <i>suite,</i> a comma-separated list:</p>
<dl> 
 
<dd><i>mainsuite</i><b>,</b><i>subsuite</i>...</dd>
</dl>
<p>This facility is available with dgit clone, fetch and pull, only.</p>
<p>dgit will fetch the same package from each specified underlying suite, separately (as if with dgit fetch). dgit will then generate a pseudomerge commit on the tracking branch <b>remotes/dgit/dgit/</b><i>suite</i> which has the tip of each of the underlying suites as an ancestor, and which contains the same as the suite which has the highest version of the package.</p>
<p>The package must exist in mainsuite, but need not exist in the subsuites.</p>
<p>If a specified subsuite starts with <b>-</b> then mainsuite is prepended.</p>
<p>So, for example, <b>stable,-security</b> means to look for the package in stable, and stable-security, taking whichever is newer. If stable is currently trixie, dgit clone would leave you on the branch <b>dgit/trixie,-security</b>.</p>
<p>Combined suites are not supported by the dgit build operations. This is because those options are intended for building for uploading source packages, and look in the changelog to find the relevant suite. It does not make sense to name a dgit-synthesised combined suite in a changelog, or to try to upload to it.</p>
<p>When using this facility, it is important to always specify the same suites in the same order: dgit will not make a coherent fast-forwarding history view otherwise.</p>
<p>The history generated by this feature is not normally suitable for merging back into upstreams, as it necessarily contains unattractive pseudomerges.</p> <h2>LIMITATIONS</h2>
<p>Because the synthesis of the suite tracking branches is done locally based only on the current archive state, it will not necessarily see every upload not done with dgit. Also, different versions of dgit (or the software it calls) might import the same .dscs differently (although we try to minimise this). As a consequence, the dgit tracking views of the same suite, made by different instances of dgit, may vary. They will have the same contents, but may have different history.</p>
<p>There is no uniform linkage between the tracking branches for different suites. The Debian infrastructure does not do any automatic import of uploads made without dgit. It would be possible for a distro's infrastructure to do this; in that case, different dgit client instances would see exactly the same history.</p>
<p>There has been no bulk import of historical uploads into Debian's dgit infrastructure. To do this it would be necessary to decide whether to import existing vcs history (which might not be faithful to dgit's invariants) or previous non-Dgit uploads (which would not provide a very rich history).</p>
<p>git represents only file executability. git does not represent empty directories, or any leaf objects other than plain files and symlinks. The behaviour of Debian source package formats on objects with unusual permissions is complicated. Some pathological Debian source packages will no longer build if empty directories are pruned (or if other things not reproduced by git are changed). Such sources cannot be worked with properly in git, and therefore not with dgit either.</p> <h2>READ-ONLY DISTROS</h2>
<p>Distros which do not maintain a set of dgit history git repositories can still be used in a read-only mode with dgit. Currently Ubuntu is configured this way.</p> <h2>GITATTRIBUTES</h2>
<p>git has features which can automatically transform files as they are being copied between the working tree and the git history. The attributes can be specified in the source tree itself, in <b>.gitattributes</b>. See <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5).</p>
<p>These transformations are context-sensitive and not, in general, reversible, so dgit operates on the principle that the dgit git history contains the actual contents of the package. (When dgit is manipulating a .dsc, it does so in a private area, where the transforming gitattributes are defused, to achieve this.)</p>
<p>If transforming gitattributes are used, they can cause trouble, because the working tree files can differ from the git revision history (and therefore from the source packages). dgit warns if it finds a .gitattributes file (in a package being fetched or imported), unless the transforming gitattributes have been defused.</p>
<p>dgit clone and dgit setup-new-tree disable transforming gitattributes by default, by creating a suitable .git/info/attributes. See <b>dgit setup-new-tree</b> and <b>dgit setup-gitattributes</b> in dgit(1).</p>
<p>Since dgit 14.x (forky), attributes affecting only git archive are also suppressed. Previously, <b>export-ignore</b> and <b>export-subst</b> were not suppressed, so .origs generated by hand might be wrong.</p>
<p>If upstream relies on gitattributes for anything important, you must reproduce the effect in debian/rules and/or a Debian-specific patch.</p> <h2>DEBIAN - TAINTED HISTORY</h2> <h3>Background; server-side behaviour</h3>
<p>New packages in Debian are subject to review and can be rejected by the DFSG Team or the legacy archive. The git depository, *.dgit.debian.org, has a special history tainting mechanism. It is intended to to help avoid publishing, in the git history, dangerous material discovered during NEW review, and REJECTed. This applies only to completely new source packages, not binary-NEW.</p>
<p>Newly uploaded source packages' git histories are visible only to authorised users. They are made public when the package is ACCEPTed. If the package is REJECTed, the git history is removed on the dgit git server; additionally, key git commits are recorded as <b>tainted</b>: they are recorded in a server-side database, in the table of tainted git object IDs.</p>
<p>The maintainer must then fix the problems, and, depending on the way the fixes have been done, pass either <b>--untaint-history</b> or <b>--deliberately-not-fast-forward</b> to the next git-debpush or dgit push.</p>
<p>Choice of which of these options to use depends on the nature of the problem and the measures you have taken to fix it.</p>
 <h3>Categories of problem with the troublesome files</h3>
<p>The appropriate remedy by the maintainer (henceforh, ``you'') depends on the nature of the problem. (And then, the appropriate -eliberately option will depend on wwhat you did - see the next subsection.)</p>
<p>From least to most serious:</p>
 
<dl> 
<dt>Problems with documentation of the licence(s)</dt> 
<dd> <p>For example, missing information in debian/copyright. You can readily fix this simply by adding the necessary documentation, as new commits. The result will be fast forward from the previous REJECTed upload, so you can use <b>--untaint-history</b>.</p>  </dd> 
<dt>Non-free files</dt> 
<dd> <p>This includes files with a clearly non-free licence, or files where the licence is unclear. It also includes generated (non-source-code) files with unclear provenance. In this case, you must remove the files from the source package.</p> <p>This means you must also delete them from git -- but this does not mean you must also delete them from your git history:</p> <p>Debian is OK with distributing such material as part of upstream history on its official git servers, including both Salsa and the dgit git depositories, so long as it's appropriately buried in the git history and therefore not visible at the tips of the Debian packaging git branches or in Debian's orig tarballs.</p> <p>You must remove the non-free files from both (i) the Debian packaging branch, and (ii) any git representation of the upstream source used for making orig tarballs in non-native source formats. You can do this this however is most convenient. Many approaches will produce a fast forward Debian git packaging branch, but you might instead rewind and rewrite some of the history. Normally, you should avoid rewriting upstream history.</p>  </dd> 
<dt>Dangerous material</dt> 
<dd> <p>This includes files which might be criminal to possess or distribute, unwarranted personal data, badly corrupted commits, and anything else that we absolutely must avoid distributing.</p> <p>Dealing with such a situation can be very sensitive. You should seek advice by private email from dgit-owner@debian.org and/or the Debian DFSG team. As a first step you should switch any Salsa repositories to be private (and, any other public repositories under your control).</p> <p>If the problem is confirmed, the upstream project's git history will probably need to be rewritten with the bad material filtered out. That is very disruptive and would need ecosystem-wide coordination.</p> <p>Happily, this is extremely rare. Dangerous files are very rare in upstream public git histories, especially when hosted on big or curated forges, for obvious reasons.</p> <p>There may be cases where the bad files are sufficiently risky that we don't want to host them on Debian infrastructure, but upstream doesn't agree. In that case, you must either maintain a filtered version of upstream's git, or base your work on an edited, repacked, tarball.</p>  </dd>
</dl>  <h3>Pushing the fixed package</h3>
<p>Choosing the right <b>--deliberately</b> option:</p>
 
<dl> 
<dt>Update was fast forward - no rewind, no force push</dt> 
<dd> <p>I.e., you did not need to rewind/edit the git branch, and did not need to force push to any servers eg Salsa.</p> <p>Specify <b>--untaint-history</b></p> <p>This will override the taint record, and mark the commits untainted. Subsequent uploads will not need special options. (--untaint-history is a convenience alias for <b>--deliberately-include-questionable-history</b>.)</p>  </dd> 
<dt>Update was not fast forward - branch rewound, and force pushed</dt> 
<dd> <p>I.e., you needed to ``rewrite git history'', filter commits, etc., and force push to servers.</p> <p>So, your branch will no longer contain the tainted commits that were previously uploaded. Instead, your branch is now no longer fast forward from the version on the dgit git depository.</p> <p>Specify <b>--deliberately-not-fast-forward</b></p> <p>The server will then allow your upload to rewind the relevant suite branch on the git depository. This is only allowed for source packages that have never yet been ACCEPTed. Once the package is accepted, the history becomes public, and administrator action is needed if it must be rewound for any reason.</p> <p>The commits from the previous upload will remain tainted. That will prevent them ever being uploaded in the future. If there were particularly bad files, please contact dgit-owner@debian.org so that we can manually taint those specific git blob objects so that they can't ever be pushed accidentally.</p>  </dd>
</dl>  <h2>PACKAGE SOURCE FORMATS</h2>
<p>If you are not the maintainer, you do not need to worry about the source format of the package. You can just make changes as you like in git. If the package is a `3.0 (quilt)' package, the patch stack will usually not be represented in the git history.</p> <h2>FILE EXECUTABILITY</h2>
<p>Debian source package formats do not always faithfully reproduce changes to executability. But dgit insists that the result of dgit clone is identical (as far as git can represent - see Limitations, above) to the result of dpkg-source -x.</p>
<p>So files that are executable in your git tree must be executable in the result of dpkg-source -x (but often aren't). If a package has such troublesome files, they have to be non-executable in dgit-compatible git branches.</p> <h2>FORMAT 3.0 (QUILT)</h2>
<p>For a format `3.0 (quilt)' source package, dgit may have to make a commit on your current branch to contain metadata used by quilt and dpkg-source.</p>
<p>This is because `3.0 (quilt)' source format represents the patch stack as files in debian/patches/ actually inside the source tree. This means that, taking the whole tree (as seen by git or ls) (i) dpkg-source cannot represent certain trees, and (ii) packing up a tree in `3.0 (quilt)' and then unpacking it does not always yield the same tree.</p>
<p>dgit will automatically work around this for you when building and pushing. The only thing you need to know is that dgit build, sbuild, etc., may make new commits on your HEAD. If you're not a quilt user this commit won't contain any changes to files you care about.</p>
<p>Simply committing to source files (whether in debian/ or not, but not to patches) will result in a branch that dgit quilt-fixup can linearise. Other kinds of changes, including editing patches or merging, cannot be handled this way.</p>
<p>You can explicitly request that dgit do just this fixup, by running dgit quilt-fixup.</p>
<p>If you are a quilt user you need to know that dgit's git trees are `patches applied packaging branches' and do not contain the .pc directory (which is used by quilt to record which patches are applied). If you want to manipulate the patch stack you probably want to be looking at tools like git-debrebase, gbp pq, or git-dpm.</p>
 <h3>quilt fixup error messages</h3>
<p>When dgit's quilt fixup fails, it prints messages like this:</p>

<pre>dgit: base trees orig=5531f03d8456b702eab6 o+d/p=135338e9cc253cc85f84
dgit: quilt differences: src:  == orig ##     gitignores:  == orig ##
dgit: quilt differences:      HEAD ## o+d/p               HEAD ## o+d/p
starting quiltify (multiple patches, linear mode)
dgit: error: quilt fixup cannot be linear.  Stopped at:
dgit:  696c9bd5..84ae8f96: changed debian/patches/test-gitignore
</pre>

<dl> 
<dt><b>orig</b></dt> 
<dd>is an import of the .orig tarballs dgit found, with the debian/ directory from your HEAD substituted. This is a git tree object, not a commit: you can pass its hash to git-diff but not git-log.  </dd> 
<dt><b>o+d/p</b></dt> 
<dd>is another tree object, which is the same as orig but with the patches from debian/patches applied.  </dd> 
<dt><b>HEAD</b></dt> 
<dd>is of course your own git HEAD.  </dd> 
<dt><b>quilt differences</b></dt> 
<dd>shows whether each of the these trees differs from the others (i) in upstream files excluding .gitignore files; (ii) in upstream .gitignore files. <b>==</b> indicates equality; <b>##</b> indicates inequality.</dd>
</dl>
<p>dgit quilt-fixup --quilt=linear walks commits backwards from your HEAD trying to construct a linear set of additional patches, starting at the end. It hopes to eventually find an ancestor whose tree is identical to o+d/p in all upstream files.</p>
<p>In the error message, 696c9bd5..84ae8f96 is the first commit child-parent edge which cannot sensibly be either ignored, or turned into a patch in debian/patches. In this example, this is because it itself changes files in debian/patches, indicating that something unusual is going on and that continuing is not safe. But you might also see other kinds of troublesome commit or edge.</p>
<p>Your appropriate response depends on the cause and the context. If you have been freely merging your git branch and do not need need a pretty linear patch queue, you can use <b>--quilt=single</b> or <b>--quilt=smash</b>. (Don't use the <b>single-debian-patch</b> dpkg source format option; it has strange properties.) If you want a pretty linear series, and this message is unexpected, it can mean that you have unwittingly committed changes that are not representable by dpkg-source (such as some mode changes). Or maybe you just forgot a necessary <b>--quilt=</b> option.</p>
<p>Finally, this problem can occur if you have provided Debian git tooling such as git-debrebase, git-dpm or git-buildpackage with upstream git commit(s) or tag(s) which are not 100% identical to your orig tarball(s).</p> <h2>SPLIT VIEW AND SPLITTING QUILT MODES</h2>
<p>When working with git branches intended for use with the `3.0 (quilt)' source format dgit can automatically convert a suitable maintainer-provided git branch (in one of a variety of formats) into a dgit branch.</p>
<p>When a splitting quilt mode is selected dgit build commands and dgit push-* will, on each invocation, convert the user's HEAD into the dgit view, so that it can be built and/or uploaded.</p>
<p>Split view mode can also be enabled explicitly with the --split-view command line option and the .split-view access configuration key.</p>
<p>When split view is in operation, regardless of the quilt mode, any dgit-generated pseudomerges and any quilt fixup commits will appear only in the dgit view. dgit push-* will push the dgit view to the dgit git server. The dgit view is always a descendant of the maintainer view. dgit push-* will also make a maintainer view tag according to DEP-14 and push that to the dgit git server.</p>
<p>Splitting quilt modes must be enabled explicitly (by the use of the applicable command line options, subcommands, or configuration). This is because it is not possible to reliably tell (for example) whether a git tree for a dpkg-source `3.0 (quilt)' package is a patches-applied or patches-unapplied tree.</p>
<p>Split view conversions are cached in the ref dgit-intern/quilt-cache. This should not be manipulated directly.</p> <h2>FILES IN THE ORIG TARBALL BUT NOT IN GIT - AUTOTOOLS ETC.</h2>
<p>This section is mainly of interest to maintainers who want to use dgit with their existing git history for the Debian package.</p>
<p>Some developers like to have an extra-clean git tree which lacks files which are normally found in source tarballs and therefore in Debian source packages. For example, it is conventional to ship ./configure in the source tarball, but some people prefer not to have it present in the git view of their project.</p>
<p>dgit requires that the source package unpacks to exactly the same files as are in the git commit on which dgit push-* operates. So if you just try to dgit push-* directly from one of these extra-clean git branches, it will fail.</p>
<p>As the maintainer you therefore have the following options:</p>
<dl> 
<dt>•</dt> 
<dd>Delete the files from your git branches, and your Debian source packages, and carry the deletion as a delta from upstream. (With `3.0 (quilt)' this means representing the deletions as patches. You may need to pass --include-removal to dpkg-source --commit, or pass corresponding options to other tools.) This can make the Debian source package less useful for people without Debian build infrastructure.</dd> 
<dt>•</dt> 
<dd>Persuade upstream that the source code in their git history and the source they ship as tarballs should be identical. Of course simply removing the files from the tarball may make the tarball hard for people to use.</dd>
<dd>One answer is to commit the (maybe autogenerated) files, perhaps with some simple automation to deal with conflicts and spurious changes. This has the advantage that someone who clones the git repository finds the program just as easy to build as someone who uses the tarball.</dd></dl>
<p>Of course it may also be that the differences are due to build system bugs, which cause unintended files to end up in the source package. dgit will notice this and complain. You may have to fix these bugs before you can unify your existing git history with dgit's.</p> <h2>FILES IN THE SOURCE PACKAGE BUT NOT IN GIT - DOCS, BINARIES ETC.</h2>
<p>Some upstream tarballs contain build artifacts which upstream expects some users not to want to rebuild (or indeed to find hard to rebuild), but which in Debian we always rebuild.</p>
<p>Examples sometimes include crossbuild firmware binaries and documentation. To avoid problems when building updated source packages (in particular, to avoid trying to represent as changes in the source package uninteresting or perhaps unrepresentable changes to such files) many maintainers arrange for the package clean target to delete these files.</p>
<p>dpkg-source does not (with any of the commonly used source formats) represent deletion of binaries (outside debian/) present in upstream. Thus deleting such files in a dpkg-source working tree does not actually result in them being deleted from the source package. Thus deleting the files in rules clean sweeps this problem under the rug.</p>
<p>However, git does always properly record file deletion. Since dgit's principle is that the dgit git tree is the same of dpkg-source -x, that means that a dgit-compatible git tree always contains these files.</p>
<p>For the non-maintainer, this can be observed in the following suboptimal occurrences:</p>
<dl> 
<dt>•</dt> 
<dd>The package clean target often deletes these files, making the git tree dirty trying to build the source package, etc. This can be fixed by using <b>dgit -wg</b> aka <b>--clean=git</b>, so that the package clean target is never run.</dd> 
<dt>•</dt> 
<dd>The package build modifies these files, so that builds make the git tree dirty. This can be worked around by using `git reset --hard' after each build (or at least before each commit or push).</dd>
</dl>
<p>From the maintainer's point of view, the main consequence is that to make a dgit-compatible git branch it is necessary to commit these files to git. The maintainer has a few additional options for mitigation: for example, it may be possible for the rules file to arrange to do the build in a temporary area, which avoids updating the troublesome files; they can then be left in the git tree without seeing trouble.</p> <h2>PROBLEMS WITH PACKAGE CLEAN TARGETS ETC.</h2>
<p>A related problem is other unexpected behaviour by a package's <b>clean</b> target. If a package's rules modify files which are distributed in the package, or simply forget to remove certain files, dgit will complain that the tree is dirty.</p>
<p>Again, the solution is to use <b>dgit -wg</b> aka <b>--clean=git</b>, which instructs dgit to use git clean instead of the package's build target, along with perhaps <b>git reset --hard</b> before each build.</p>
<p>This is 100% reliable, but has the downside that if you forget to git add or to commit, and then use <b>dgit -wg</b> or <b>git reset --hard</b>, your changes may be lost.</p>
