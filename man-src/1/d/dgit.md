---
title: "dgit(1)"
name: "dgit"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dgit/"
description: "dgit – git integration with the Debian archive"
---

<p>dgit – git integration with the Debian archive</p> <h2>SYNOPSIS</h2>
<pre><code>dgit [dgit-opts] clone [dgit-opts] package [suite] [./dir|/dir]
dgit [dgit-opts] fetch|pull [dgit-opts] [suite]
dgit [dgit-opts] build|sbuild|build-source [build-opts]
dgit [dgit-opts] pbuilder|cowbuilder [debbuildopts]
dgit [dgit-opts] push|push-built [dgit-opts] [suite]
dgit [dgit-opts] rpush|rpush-built build-host:build-dir [push args...]
dgit [dgit-opts] action ...</code></pre><h2>DESCRIPTION</h2>
<p><b>dgit</b> allows you to treat the Debian archive as if it were a git repository. Conversely, it allows Debian to publish the source of its packages as git branches, in a format which is directly usable by ordinary people.</p>
<p>This is the command line reference. Please read the tutorial(s):</p>
<table> <tr> <td><b>dgit-user(7)</b></td> <td>for users: edit, build and share packages</td> </tr> <tr> <td><b>dgit-nmu-simple(7)</b></td> <td>for DDs: do a straightforward NMU</td> </tr> <tr> <td><b>dgit-maint-native(7)</b></td> <td>for maintainers of Debian-native packages</td> </tr> <tr> <td><b>dgit-maint-debrebase(7)</b></td> <td>for maintainers: a pure-git rebasish workflow</td> </tr> <tr> <td><b>dgit-maint-merge(7)</b></td> <td>for maintainers: a pure-git merging workflow</td> </tr> <tr> <td><b>dgit-maint-gbp(7)</b></td> <td>for maintainers already using git-buildpackage</td> </tr> <tr> <td><b>dgit-sponsorship(7)</b></td> <td>for sponsors and sponsored contributors</td> </tr> <tr> <td><b>dgit-downstream-dsc(7)</b></td> <td>setting up dgit push for a new distro</td> </tr>
</table>
<p>See <b>dgit(7)</b> for detailed information about the data model, common problems likely to arise with certain kinds of package, etc.</p> <h2>OPERATIONS</h2>
<dl> 
<dt><b>dgit clone</b> <i>package</i> [<i>suite</i>] [<b>./</b><i>dir|</i><b>/</b><i></i><i>dir</i>]</dt> 
<dd>Consults the archive and dgit-repos to construct the git view of history for <i>package</i> in <i>suite</i> (<b>sid</b> by default) in a new directory (named <b>./</b><i>package</i> by default); also, downloads any necessary orig tarballs. <p>The suite's git tip is left on the local branch <b>dgit/</b><i>suite</i> ready for work, and on the corresponding dgit remote tracking branch. The <b>origin</b> remote will be set up to point to the package's dgit-repos tree for the distro to which <i>suite</i> belongs.</p> <p><i>suite</i> may be a combination of several underlying suites in the form <i>mainsuite</i><b>,</b><i>subsuite</i>...; see COMBINED SUITES in dgit(7).</p> <p>For your convenience, the <b>vcs-git</b> remote will be set up from the package's Vcs-Git field, if there is one - but note that in the general case the history found there may be different to or even disjoint from dgit's view. (See also dgit update-vcs-git.)</p> </dd> 
<dt><b>dgit fetch</b> [<i>suite</i>]</dt> 
<dd>Consults the archive and git-repos to update the git view of history for a specific suite (and downloads any necessary orig tarballs), and updates the remote tracking branch <b>remotes/dgit/dgit/</b><i>suite</i>. If the current branch is <b>dgit/</b><i>suite</i> then dgit fetch defaults to <i>suite</i>; otherwise it parses debian/changelog and uses the suite specified there. suite may be a combined suite, as for clone.</dd> 
<dt><b>dgit pull</b> [<i>suite</i>]</dt> 
<dd>Does dgit fetch, and then merges the new head of the remote tracking branch <b>remotes/dgit/dgit/</b><i>suite</i> into the current branch.</dd> 
<dt><b>dgit checkout</b> <i>suite</i></dt> 
<dd>Checks out the local branch <b>dgit/</b><i>suite</i>. <p>If the branch does not exist, dgit checkout creates it, and sets it up the same way as dgit clone would. In that case, if the archive remote tracking branch does not exist, dgit checkout will do a dgit fetch first.</p> <p>NB: dgit checkout will only do a fetch if it has to. If you already have the suite branch, and want to merge your branch with updates from the archive, use dgit pull.</p> <p>dgit checkout will normally need to access the archive server, to canonicalise the provided suite name. The exception is if you specify the canonical name, and the branch (or tracking branch) already exists.</p> </dd> 
<dt><b>dgit build</b> ...</dt> 
<dd>Runs <b>dpkg-buildpackage</b> with some suitable options. Options and arguments after build will be passed on to dpkg-buildpackage. It is not necessary to use dgit build when using dgit; it is OK to use any approach which ensures that the generated source package corresponds to the relevant git commit. <p>Tagging, signing and actually uploading should be left to dgit push.</p> <p>dgit's build operations access the network, to get the -v option right. See -v, below.</p> </dd> 
<dt><b>dgit build-source</b> ...</dt> 
<dd>Builds the source package, and a changes file for a prospective source-only upload, using <b>dpkg-source</b>. <p>The output is left in <i>package</i><b>_</b><i>version</i><b>.dsc</b> and <i>package</i><b>_</b><i>version</i><b>_source.changes</b>.</p> <p>Tagging, signing and actually uploading should be left to dgit push, or dgit push-built.</p> <p><b>dgit build-source</b> checks that the generated source package corresponds to the git HEAD (as canonicalised with the specified quilt mode, if applicable). The other <b>dgit *build*</b> options to not perform this check at build time, instead leaving it to <b>dgit push</b>.</p> </dd> 
<dt><b>dgit clean</b></dt> 
<dd>Cleans the current working tree (according to the --clean= option in force).</dd> 
<dt><b>dgit update-vcs-git</b> [<i>suite</i>|<b>.</b>] [<b>--</b>] [<i>git fetch options</i>]</dt> 
 
<dt><b>dgit update-vcs-git</b> [<i>suite|</i><b>.</b>] <b>-</b></dt> 
<dd>Sets up, or updates the url of, the vcs-git remote, and (unless <b>-</b> was specified) runs git fetch on it. <p>By default, the Vcs-Git field of the .dsc from Debian sid is used, as that is probably most up to date. Another suite may be specified, or <b>.</b> to indicate that the Vcs-Git of the cwd's debian/control should be used instead.</p> </dd> 
<dt><b>dgit help</b></dt> 
<dd>Print a usage summary.</dd> 
<dt><b>dgit sbuild</b> ...</dt> 
<dd>Constructs the source package, uses <b>sbuild</b> to do a binary build, and uses mergechanges to merge the source and binary changes files. Options and arguments after sbuild will be passed on to sbuild. The output is left in <i>package</i><b>_</b><i>version</i><b>_multi.changes</b>.</dd>
<dd>Tagging, signing and actually uploading should be left to dgit push.</dd></dl>
<dl> 
<dt><b>dgit pbuilder</b> [<i>debbuildopts</i>]</dt> 
<dd>Constructs the source package, uses <b>pbuilder</b> to do a binary build, and uses mergechanges to merge the source and binary changes files. The output is left in <i>package</i><b>_</b><i>version</i><b>_multi.changes</b>. <p>You should ensure that your dgit --build-products-dir setting matches your pbuilder --buildresult.</p> <p>The <i>debbuildopts</i> are passed to pbuilder using its --debbuildopts option. If you want to pass other options to pbuilder, use the <b>--pbuilder:</b> dgit option as described below (remember that dgit options should appear between <b>dgit</b> and <b>pbuilder</b>).</p> <p>You should ensure that in your pbuilderrc you do <b>not</b> have the setting <b>SOURCE_ONLY_CHANGES=yes</b> as this may cause trouble.</p> </dd> 
<dt><b>dgit cowbuilder</b> [<i>debbuildopts</i>]</dt> 
<dd>Like <b>dgit pbuilder</b>, but uses <b>cowbuilder</b> instead of <b>pbuilder.</b></dd> 
<dt><b>dgit gbp-build</b> ...</dt> 
<dd>Runs <b>git-buildpackage</b> with some suitable options. Options and arguments after gbp-build will be passed on to git-buildpackage. <p>By default this uses --quilt=gbp, so HEAD should be a git-buildpackage style branch, not a patches-applied branch.</p> <p>Tagging, signing and actually uploading should be left to dgit push.</p> </dd> 
<dt><b>dgit push</b><i>|</i><b>push-source</b> [<i>suite</i>]</dt> 
<dd>Does an `upload': sends the current HEAD to dgit-repos (as git commits), and to the archive (as a source package, built by this command). <p>This is the usual way to upload to Debian. It is like saying &quot;update the source code in the archive to match my git HEAD, and let the autobuilders do the rest.&quot;</p> <p>In more detail: dgit push-source builds a source package from HEAD. It then pushes the HEAD to the suite's dgit-repos branch, adjusts the .changes to include any .origs which the archive lacks and exclude .origs which the archive has (so -sa and -sd are not needed when building for dgit push), makes a signed git tag, edits the .dsc to contain the dgit metadata field, runs debsign to sign the upload (.dsc and .changes), pushes the signed tag, and finally uses dput to upload the .changes to the archive.</p> <p>dgit push always uses the package, suite and version specified in the debian/changelog and the .dsc, which must agree. If the command line specifies a suite then that must match too.</p> <p>When used on a git-debrebase branch, dgit calls git-debrebase to prepare the branch for source package upload and push.</p> <p>With <b>-C</b>, dgit push-source performs a dgit push-built, additionally ensuring that no binary packages are uploaded.</p> <p><b>dgit push</b> is a configurable alias for <b>dgit push-source</b>; see below.</p> </dd> 
<dt><b>dgit push-built</b> [<i>suite</i>]</dt> 
<dd>Does an `upload' of a previously built package, possibly including binaries. Sends the current HEAD to dgit-repos (as git commits); and, sends the previously built source package and binaries to the archive. <p>The package must already have been built ready for upload, with the .dsc and .changes left in the parent directory. It is normally best to do the build with dgit too (e.g. with dgit sbuild): some existing build tools pass unhelpful options to dpkg-source et al by default, which can result in the built source package not being identical to the git tree.</p> <p>dgit will check that the .dsc corresponds exactly to the current HEAD, ensuring that all users, whether of the dgit git view, or of the traditional archive, see the same source package.</p> </dd> 
<dt><b>dgit rpush</b>|<b>rpush-built</b>|<b>rpush-built</b> <i>build-host</i><b>:</b><i>src-dir</i> [<i>push args...</i>]</dt> 
<dd>Pushes the contents of the specified directory on a remote machine. This is like running dgit push on build-host with src-dir as the current directory; however, signing operations are done on the invoking host. This allows you to do a push when the system which has the source code (and any built binaries) has no access to the key:  <table> <tr> <td>1.</td> <td>Clone on build host (dgit clone)</td> </tr> <tr> <td>2.</td> <td>Edit code on build host (edit, git commit)</td> </tr> <tr> <td>3.</td> <td>Build package on build host (dgit build)</td> </tr> <tr> <td>4.</td> <td>Test package on build host or elsewhere (dpkg -i, test)</td> </tr> <tr> <td>5.</td> <td>Upload by invoking dgit rpush on host with your GPG key.</td> </tr> </table> <p>However, the build-host must be able to ssh to the dgit repos. If this is not already the case, you must organise it separately, for example by the use of ssh agent forwarding.</p> <p>The remaining arguments are treated just as dgit push-source or dgit push-built would handle them.</p> <p>build-host and build-dir can be passed as separate arguments; this is assumed to be the case if the first argument contains no : (except perhaps one in [ ], to support IPv6 address literals).</p> <p>You will need similar enough versions of dgit on the build-host and the invocation host. The build-host needs gnupg installed, with your public key, and that of any sponsee, in its keyring (but not your private key, obviously).</p> </dd> 
<dt><b>dgit push</b>|<b>rpush</b> <i>...</i></dt> 
<dd>Configurable aliases for <b>dgit push-source</b> and <b>dgit rpush-source</b>. <p>In older versions (up to dgit 14.x; Debian 13 ``trixie'') these were aliases for <b>dgit push-built</b> and <b>dgit rpush-built</b> by default.</p> <p>The behaviour of dgit push and dgit rpush is controlled by the <b>dgit.default.push-subcmd</b> git config option:</p> <table> <tr> <td><b>source</b></td> <td>runs <b>dgit push-source</b></td> <td>current default</td> </tr> <tr> <td><b>built,warn</b></td> <td>warns, and runs <b>dgit push-built</b></td> <td>10.2-14.x default</td> </tr> <tr> <td><b>reject</b></td> <td>fails</td> </tr> <tr> <td><b>built</b></td> <td>and runs <b>dgit push-built</b></td> <td>4.x-9.x</td> </tr> </table> <p>For dgit rpush, the behaviour is controlled by <b>dgit.default.rpush-subcmd</b>, falling back to <b>dgit.default.push-subcmd</b> if that is not set. Because dgit rpush is not typically run in a git working tree, only global git config options (and <b>-c</b> command line options) are relevant.</p> <p>These settings can safely be passed to older dgit (via <b>-c);</b> the value <b>built</b> will be supported indefinitely. This should be used in scripts that need to work with both very old versions of dgit that don't have <b>push-built</b> (dgit 9.x and earlier; Debian 11 ``bullseye'') and new versions (where <b>push-source</b> is the default).</p> </dd> 
<dt><b>dgit setup-new-tree</b></dt> 
<dd>Configure the current working tree the way that dgit clone would have set it up. Like running <b>dgit setup-useremail</b>, <b>setup-mergechangelogs</b> and <b>setup-gitattributes</b> (but only does each thing if dgit is configured to do it automatically). You can use these in any git repository, not just ones used with the other dgit operations. Does <b>not</b> run <b>update-vcs-git</b> (as that requires Debian packaging information).</dd> 
<dt><b>dgit setup-useremail</b></dt> 
<dd>Set the working tree's user.name and user.email from the distro-specific dgit configuration (<b>dgit-distro.</b><i>distro</i><b>.user-name</b> and <b>.user-email</b>), or DEBFULLNAME or DEBEMAIL.</dd> 
<dt><b>dgit setup-mergechangelogs</b></dt> 
<dd>Configures a git merge helper for the file <b>debian/changelog</b> which uses <b>dpkg-mergechangelogs</b>.</dd> 
<dt><b>dgit setup-gitattributes</b></dt> 
<dd>Set up the working tree's <b>.git/info/attributes</b> to disable all transforming attributes for all files. This is done by defining a macro attribute, <b>dgit-defuse-attrs,</b> and applying it to <b>*</b>. For why, see <b>GITATTRIBUTES</b> in <b>dgit(7)</b>. <p>If there is an existing macro attribute line <b>[attr]dgit-defuse-attrs</b> in .git/info/attributes, but it is insufficient, because it was made by an earlier version of dgit and git has since introduced new transforming attributes, this modifies the macro to disable the newer transformations.</p> <p>(If there is already a macro attribute line <b>[attr]dgit-defuse-attrs</b> in .git/info/attributes which does what dgit requires (whatever files it effects), this operation does nothing further. This fact can be used to defeat or partially defeat dgit setup-gitattributes and hence dgit setup-new-tree.)</p> </dd> 
<dt><b>dgit quilt-fixup</b></dt> 
<dd>`3.0 (quilt)' format source packages need changes representing not only in-tree but also as patches in debian/patches. dgit quilt-fixup checks whether this has been done; if not, dgit will make appropriate patches in debian/patches and also commit the resulting changes to git. <p>This is normally done automatically by dgit build and dgit push.</p> <p>dgit will try to turn each relevant commit in your git history into a new quilt patch. dgit cannot convert nontrivial merges, or certain other kinds of more exotic history. If dgit can't find a suitable linearisation of your history, by default it will fail, but you can ask it to generate a single squashed patch instead.</p> <p>When used with a git-debrebase branch, dgit will ask git-debrebase to prepare patches. However, dgit can make patches in some situations where git-debrebase fails, so dgit quilt-fixup can be useful in its own right. To always use dgit's own patch generator instead of git-debrebase make-patches, pass --git-debrebase=true to dgit.</p> <p>See <b>FORMAT 3.0 (QUILT)</b> in <b>dgit(7)</b>.</p> </dd> 
<dt><b>dgit import-dsc</b> [<i>sub-options</i>] <i>../path/to/.dsc</i> [<b>+</b>|<b>..</b>]branch</dt> 
<dd>Import a Debian-format source package, specified by its .dsc, into git, the way dgit fetch would do. <p>This does about half the work of dgit fetch: it will convert the .dsc into a new, orphan git branch. Since dgit has no access to a corresponding source package archive or knowledge of the history it does not consider whether this version is newer than any previous import or corresponding git branches; and it therefore does not make a pseudomerge to bind the import into any existing git history.</p> <p>Because a .dsc can contain a Dgit field naming a git commit (which you might not have), and specifying where to find that commit (and any history rewrite table), import-dsc might need online access. If this is a problem (or dgit's efforts to find the commit fail), consider --no-chase-dsc-distro or --force-import-dsc-with-dgit-field.</p> <p>There is only one sub-option:</p> <p><b>--require-valid-signature</b> causes dgit to insist that the signature on the .dsc is valid (using the same criteria as dpkg-source -x). Otherwise, dgit tries to verify the signature but the outcome is reported only as messages to stderr.</p> <p>If <i>branch</i> is prefixed with <b>+</b> then if it already exists, it will be simply overwritten, no matter its existing contents. If <i>branch</i> is prefixed with <b>..</b> then if it already exists and dgit actually imports the dsc (rather than simply reading the git commit out of the Dgit field), dgit will make a pseudomerge so that the result is necessarily fast forward from the existing branch. Otherwise, if <i>branch</i> already exists, dgit will stop with an error message.</p> <p>If <i>branch</i> does not start with refs/, refs/heads/ is prepended.</p> </dd> 
<dt><b>dgit download-unfetched-origs</b> [<i>options</i>]</dt> 
<dd>Consults the archive for any orig tarballs for this package and upstream version, and downloads them. <p>The suite declared in the changelog will be checked first.</p> <p>Failing that, the whole archive will be searched for suitable origs. If there are multiple sets of origs that may apply, fails with exit status 5. This can happen if different uploads of the same upstream version have different origs.</p> <p>If (some of) the selected origs are already present locally, they aren't re-downloaded, but their checksums are checked against data from the archive.</p> <p>download-unfetched-origs supports some subcommand-specific options:</p> </dd>
</dl> <dl> 
<dt><b>--write-sha256sums=</b><i>file</i></dt> 
<dd>Writes checksums of the selected origs to <i>file</i>, in sha256sum format. The files listed are a set suitable for a new upload or build, of the this package and version. The checksums file is written and correct, even if dgit download-unfetched-origs exits with status 3.</dd>
</dl> <dl> 
<dt><b>dgit version</b></dt> 
<dd>Prints version information and exits.</dd> 
<dt><b>dgit clone-dgit-repos-server</b><i> destdir</i></dt> 
<dd>Tries to fetch a copy of the source code for the dgit-repos-server, as actually being used on the dgit git server, as a git tree.</dd> 
<dt><b>dgit print-dgit-repos-server-source-url</b></dt> 
<dd>Prints the url used by dgit clone-dgit-repos-server. This is hopefully suitable for use as a git remote url. It may not be usable in a browser.</dd> 
<dt><b>dgit print-dpkg-source-ignores</b></dt> 
<dd>Prints the -i and -I arguments which must be passed to dpkg-souce to cause it to exclude exactly the .git directory and nothing else. The separate arguments are unquoted, separated by spaces, and do not contain spaces.</dd> 
<dt><b>dgit print-unapplied-treeish</b></dt> 
<dd>Constructs a tree-ish approximating the patches-unapplied state of your 3.0 (quilt) package, and prints the git object name to stdout. This requires appropriate .orig tarballs. This tree object is identical to your .origs as regards upstream files. The contents of the debian subdirectory is not interesting and should not be inspected; except that debian/patches will be identical to your HEAD. <p>To make this operate off-line, the access configuration key which is used to determine the build-products-dir is the uncanonicalised version of the suite name from the changelog, or (of course) dgit.default.build-products-dir. See ACCESS CONFIGURATION, below.</p> <p>This function is primarily provided for the benefit of git-debrebase.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b><i>keyid</i></dt> 
<dd>Use <i>keyid</i> for signing the tag and the upload. The default comes from the distro's <b>keyid</b> config setting (see CONFIGURATION, below), or failing that, the uploader trailer line in debian/changelog.</dd> 
<dt><b>--no-sign</b></dt> 
<dd>does not sign tags or uploads (meaningful only with push).</dd> 
<dt><b>-p</b><i>package</i></dt> 
<dd>Specifies that we should process source package <i>package</i>. <p>For dgit fetch and dgit pull, uses this value rather than looking in debian/control or debian/changelog.</p> <p>For dgit rpush, specifies that the invoking host should be willing to sign only a .dsc or .changes file for the source package <i>package</i>.</p> </dd> 
<dt><b>--clean=git</b> | <b>-wg</b></dt> 
<dd>Use <b>git clean -xdf</b> to clean the working tree, rather than running the package's rules clean target. <p>This will delete all files which are not tracked by git. (Including any files you forgot to git add.)</p> <p><b>--clean=</b><i>...</i> options other than dpkg-source are useful when the package's clean target is troublesome, or to avoid needing the build-dependencies.</p> <p>dgit will only actually clean the tree if it needs to (because it needs to build the source package or binaries from your working tree). Otherwise it will just check that there are no untracked unignored files. See --clean=git[-ff],always, below.</p> </dd> 
<dt><b>--clean=git-ff</b> | <b>-wgf</b></dt> 
<dd>Use <b>git clean -xdff</b> to clean the working tree. Like git clean -xdf but it also removes any subdirectories containing different git trees (which only unusual packages are likely to create).</dd> 
<dt><b>--clean=git</b>[<b>-ff</b>]<b>,always</b> | <b>-wga</b> | <b>-wgfa</b></dt> 
<dd>Like --clean=git, but always does the clean and not just a check, deleting any untracked un-ignored files.</dd> 
<dt><b>--clean=check</b> | <b>--clean=check,ignores</b> | <b>-wc</b> | <b>-wci</b></dt> 
<dd>Merely check that the tree is clean (does not contain uncommitted files). Avoids running rules clean, and can avoid needing the build-dependencies. <p>With <b>,ignores</b> or <b>-wci</b>, untracked files covered by .gitignore are tolerated, so only files which show up as <b>?</b> in git status (ie, ones you maybe forgot to git add) are treated as a problem.</p> </dd> 
<dt><b>--clean=none</b> | <b>-wn</b></dt> 
<dd>Do not clean the tree, nor check that it is clean. Avoids running rules clean, and can avoid needing the build-dependencies. If there are files which are not in git, or if the build creates such files, a subsequent dgit push will fail.</dd> 
<dt><b>--clean=dpkg-source</b>[<b>-d</b>] | <b>-wd</b> | <b>-wdd</b></dt> 
<dd>Use dpkg-buildpackage to do the clean, so that the source package is cleaned by dpkg-source running the package's clean target. --clean=dpkg-source is the default. <p>Without the extra <b>d</b>, requires the package's build dependencies.</p> <p>With <b>...</b>-d or <b>-wdd</b>, the build-dependencies are not checked (due to passing <b>-d</b> to dpkg-buildpackage), which violates policy, but may work in practice.</p> <p>The rules clean target will only be run if it is needed: when dgit is going to build source or binary packages from your working tree, rather than from your git branch (for example because of --include-dirty or because the binary package build uses your working tree).</p> <p>In all cases, dgit will check that there are (after rules clean, if applicable) no untracked un-ignored files, in case these are files you forgot to git add. (Except that this check is not done for a `3.0 (quilt)' package when dgit has to apply patches, dirtily, to the working tree.) If your package does not have a good .gitignore you will probably need --clean=dpkg-source,no-check aka -wdn.</p> </dd> 
<dt><b>--clean=dpkg-source</b>[<b>-d</b>]<b>,no-check</b> | <b>-wdn</b> | <b>-wddn</b></dt> 
<dd>Like --clean=dpkg-source, but does not care about untracked un-ignored files.</dd> 
<dt><b>--clean=dpkg-source</b>[<b>-d</b>]<b>,all-check</b> | <b>-wda</b> | <b>-wdda</b></dt> 
<dd>Like --clean=dpkg-source, but fails even on ignored untracked files. This could perhaps be used to detect bugs in your rules clean target.</dd> 
<dt><b>-N</b> | <b>--new</b></dt> 
<dd>The package is, or may be, new in this suite. Without this, dgit will refuse to push. Needing --new is not unusual; for example, it is frequently needed for uploading to Debian experimental. <p>Note that dgit may be unable to access the git history for an entirely new package which has not been accepted by the archive. So for an entirely new package you need to properly coordinate with anyone else who might upload.</p> </dd> 
<dt><b>--include-dirty</b></dt> 
<dd>Do not complain if the working tree does not match your git HEAD, and when building, include the changes from your working tree. This can be useful with build, if you plan to commit later. (dgit push will still ensure that the .dsc you upload and the git tree you push are identical, so this option won't make broken pushes.) <p>Note that this does <b>not</b> prevent dgit from cleaning your tree, so if the changes in your working tree are in the form of untracked files, those might still be deleted, especially with --clean=git. If you want to include untracked files in the build, you can use --clean=none or --clean=dpkg-source[-d] in addition to --include-dirty. Note that this combination can fail if the untracked files are under <i>debian/patches/</i>.</p> </dd> 
<dt><b>--ignore-dirty</b></dt> 
<dd>Deprecated alias for --include-dirty.</dd> 
<dt><b>--collab-non-dgit</b></dt> 
<dd>Make <b>dgit push</b>, behave more suitably for collaborating (using shared git history) with git-using co-developers who aren't using dgit. <p>With this option, dgit won't mind that the git history you're using isn't necessarily fast forward from the dgit view; instead, it will rely on the changelog to prevent accidentally overwriting changes.</p> <p>And, the synthetic commits needed to make the dgit git history fast forward will appear only on the dgit git server, and local dgit suite branches, not on your own main branch. So they won't end up in the maintainer-visible history, when you push your own branch to make a merge request.</p> <p>This is equivalent to <b>--split-view=always --trust-changelog</b>.</p> </dd> 
<dt><b>--trust-changelog</b> | <b>--overwrite</b>=<i>previous-version</i></dt> 
<dd>Declare that your HEAD really does contain all the (wanted) changes from all versions listed in its changelog; or, all (wanted) changes from <i>previous-version</i>. This promise is needed when your git branch is not a descendant of the version in the archive according to the git revision history. <p>It is safer to specify <b>--trust-changelog</b>, than <b>--overwrite=</b><i>previous-version</i>, and usually the latter is not needed.</p> <p><b>--trust-changelog</b> is useful if you are the maintainer, and you have incorporated NMU changes into your own git workflow in a way that doesn't make your branch a fast forward from the NMU. It can also be useful when there was an upload made without dgit since the most recent upload made with dgit.</p> <p>It is also usually necessary the first time a package is pushed with dgit push to a particular suite. See <b>dgit-maint-</b><i>*</i><b>(7)</b>.</p> <p>With <b>--trust-changelog</b> dgit will check that the version in the archive is mentioned in your debian/changelog. (This will avoid losing changes, unless someone committed to git a finalised changelog entry, and then made later changes to that version.)</p> <p>With <b>--overwrite=</b><i>previous-version</i> that version ought to be the version currently in the archive, and it will be unconditionally overwritten, regardless of what's in the changelog.</p> <p>These options will, if necessary, make a pseudo-merge (that is, something that looks like the result of git merge -s ours) to stitch the archive's version into your own git history, so that your push is a fast forward from the archive.</p> <p>(In quilt mode <b>gbp</b>, <b>dpm</b>, <b>unpatched</b> or <b>baredebian</b>*, implying a split between the dgit view and the maintainer view, the pseudo-merge will appear only in the dgit view; <b>--split-view=always</b> can be used to force that behaviour, e.g. in other quilt modes.)</p> <p><b>--overwrite</b> without a version number is an obsolete way of specifying <b>--trust-changelog</b>.</p> </dd> 
<dt><b>--delayed</b>=<i>days</i></dt> 
<dd>Upload to a DELAYED queue. <p><b>WARNING:</b> If the maintainer responds by cancelling your upload from the queue, and does not make an upload of their own, this will not rewind the git branch on the dgit git server. Other dgit users will then see your push (with a warning message from dgit) even though the maintainer wanted to abolish it. Such users might unwittingly reintroduce your changes.</p> <p>If this situation arises, someone should make a suitable dgit push to update the contents of dgit-repos to a version without the controversial changes.</p> </dd> 
<dt><b>--no-chase-dsc-distro</b></dt> 
<dd>Tells dgit not to look online for additional git repositories containing information about a particular .dsc being imported. Chasing is the default. <p>For most operations (such as fetch and pull), disabling chasing means dgit will access only the git server for the distro you are directly working with, even if the .dsc was copied verbatim from another distro. For import-dsc, disabling chasing means dgit will work completely offline.</p> <p>Disabling chasing can be hazardous: if the .dsc names a git commit which has been rewritten by those in charge of the distro, this option may prevent that rewrite from being effective. Also, it can mean that dgit fails to find necessary git commits.</p> </dd> 
<dt><b>--save-dgit-view=</b><i>branch</i>|<i>ref</i></dt> 
<dd>Specifies that when split view is in operation, and dgit calculates (or looks up in its cache) a dgit view corresponding to your HEAD, the dgit view will be left in <i>ref</i>. The specified ref is unconditionally overwritten, so don't specify a branch you want to keep. <p>This option is effective only with the following operations: quilt-fixup; push; all builds. And it is only effective when split view is actually in operation.</p> <p>If ref does not start with refs/ it is taken to be a branch - i.e. refs/heads/ is prepended.</p> <p><b>--dgit-view-save</b> is a deprecated alias for --save-dgit-view.</p> </dd> 
<dt><b>--deliberately-</b><i>something</i></dt> 
<dd>Declare that you are deliberately doing <i>something</i>. This can be used to override safety catches, including safety catches which relate to distro-specific policies. The use of --deliberately is declared and published in the signed tags generated for you by dgit, so that the archive software can give effect to your intent, and for the benefit of humans looking at the history. The meanings of <i>something</i>s understood in the context of Debian are discussed below:</dd> 
<dt><b>--deliberately-include-questionable-history</b> | <b>--untaint-history</b></dt> 
<dd>Declare that you are deliberately including, in the git history of your current push, history which contains a previously-submitted version of this package which was not approved (or has not yet been approved) by the ftpmasters. <p>When pushing to Debian, this option has a very specific use case. See the section <b>DEBIAN - TAINTED HISTORY</b> in <b>dgit(7)</b>.</p> <p><b>--untaint-history</b> is a convenience alias for <b>--deliberately-include-questionable-history</b>.</p> </dd> 
<dt><b>--deliberately-not-fast-forward</b></dt> 
<dd>Declare that you are deliberately rewriting history. This could be because your branch is not fast forward from the dgit server history, or not fast forward from a locally-synthesised dsc import. <p>When pushing to Debian, this option has two applications. For the most important one, see the section <b>DEBIAN - TAINTED HISTORY</b> in <b>dgit(7)</b>.</p> <p>In addition, exceptionally, you can use this for the very first upload with dgit to avoid a pseudomerge with an import of the archive's current content for the package.</p> <p>When split view is in operation, this also prevents the construction by dgit of a pseudomerge to make the dgit view fast forwarding. Normally only one of --trust-changelog (which creates a suitable pseudomerge) and --deliberately-not-fast-forward (which suppresses the pseudomerge and the fast forward checks) should be needed; --trust-changelog is usually better.</p> </dd> 
<dt><b>--deliberately-fresh-repo</b></dt> 
<dd>Declare that you are deliberately rewriting history and want to throw away the existing repo. Not relevant when pushing to Debian, as the Debian server will do this automatically when necessary.</dd> 
<dt><b>--quilt=linear</b></dt> 
<dd>With format `3.0 (quilt)', insist on a linear patch stack: one new patch for each relevant commit. If such a stack cannot be generated, fail. This is the default for Debian. <p>HEAD should be a series of plain commits (not touching debian/patches/), and pseudomerges, with as ancestor a patches-applied branch.</p> </dd> 
<dt><b>--quilt=try-linear</b></dt> 
<dd>With format `3.0 (quilt)', prefer a linear patch stack (as with --quilt=linear) but if that doesn't seem possible, try to generate a single squashed patch for all the changes made in git (as with --quilt=smash). This is not a good idea for an NMU in Debian.</dd> 
<dt><b>--quilt=smash</b></dt> 
<dd>With format `3.0 (quilt)', assume patches-applied (as obtained from dgit clone) and generate a single additional patch for all the changes made in git. This is not a good idea for an NMU in Debian. <p>(If HEAD has any in-tree patches already, they must apply cleanly. This will be the case for any trees produced by dgit fetch or clone; if you do not change the upstream version nor make changes in debian/patches, it will remain true.)</p> </dd> 
<dt><b>--quilt=single</b></dt> 
<dd>With format `3.0 (quilt)', assume patches-applied (as obtained from dgit clone), delete all the existing patches, and then generate a single patch for all the changes made in git. This is not a good idea for an NMU in Debian. <p>Use this instead of the <b>single-debian-patch</b> dpkg-source format option. That dpkg-source option cannot handle certain changes to the tree that dpkg-source otherwise permits, and in some cases it can generate strange source packages that dpkg-source appears to accept but which become corrupted when people later try to modify them.</p> </dd> 
<dt><b>--quilt=nofix</b></dt> 
<dd>With format `3.0 (quilt)', assume patches-applied (as obtained from dgit clone), and check that the patch metadata is up to date. If it isn't, fail; you must then fix the metadata yourself somehow before pushing. (NB that dpkg-source --commit will not work because the dgit git tree does not have a <b>.pc</b> directory.)</dd> 
<dt><b>--quilt=nocheck</b> | <b>--no-quilt-fixup</b></dt> 
<dd>With format `3.0 (quilt)', assume that the tree is patches-applied (as obtained from dgit clone), and <i>assume</i> that the patch metadata is up to date. If you use this option and the patch metadata is out of date, dgit push will fail.</dd> 
<dt><b>--</b>[<b>quilt=</b>]<b>gbp</b> | <b>--</b>[<b>quilt=</b>]<b>dpm</b> | <b>--quilt=unapplied</b> | <b>--</b>[<b>quilt=</b>]<b>baredebian</b>[<b>+git</b>|<b>+tarball</b>]</dt> 
<dd>Tell dgit that you are using a nearly-dgit-compatible git branch, aka a <b>maintainer view</b>, and do not want your branch changed by dgit. <p>These quilt modes are known as <b>splitting quilt modes</b>. See --split-view, below.</p> <p><b>--gbp</b> (short for <b>--quilt=gbp</b>) is for use with git-buildpackage. Your HEAD is expected to be a patches-unapplied git branch, except that it might contain changes to upstream .gitignore files. This is the default for dgit gbp-build.</p> <p><b>--dpm</b> (short for <b>--quilt=dpm</b>) is for use with git-dpm. Your HEAD is expected to be a patches-applied git branch, except that it might contain changes to upstream .gitignore files.</p> <p><b>--quilt=unapplied</b> specifies that your HEAD is a patches-unapplied git branch (and that any changes to upstream .gitignore files are represented as patches in debian/patches).</p> <p><b>--quilt=baredebian</b> (or its alias <b>--quilt=baredebian+git</b>) specifies that your HEAD contains only a debian/ directory, with any changes to upstream files represented as patches in debian/patches. The upstream source must be available in git, by default, in a suitably named git tag; see --upstream-commitish. In this mode, dgit cannot check that all edited upstream files are properly represented as patches: dgit relies on debian/patches being correct.</p> <p><b>--quilt=baredebian+tarball</b> is like --quilt=baredebian, but is used when there is no appropriate upstream git history. To construct the dgit view, dgit will import your orig tarballs' contents into git. In this mode, dgit cannot check that the upstream parts of your upload correspond to what you intend: dgit relies on the right orig tarball(s) existing, and debian/patches being correct.</p> <p>With --quilt=gbp|dpm|unapplied|baredebian*, dgit push (or precursors like quilt-fixup and build) will automatically generate a conversion of your git branch into the right form. dgit push will push the dgit-compatible form (the <b>dgit view</b>) to the dgit git server. The dgit view will be visible to you in the dgit remote tracking branches, but your own branch will not be modified. dgit push will create a tag <b>debian/</b><i>version</i> for the maintainer view, and the dgit tag <b>archive/debian/</b><i>version</i> for the dgit view. dgit quilt-fixup will merely do some checks, and cache the maintainer view.</p> <p><b>If you have a branch like this it is essential to specify the appropriate --quilt= option!</b> This is because it is not always possible to tell: a patches-unapplied git branch of a package with one patch, for example, looks very like a patches-applied branch where the user has used git revert to undo the patch, expecting to actually revert it. However, if you fail to specify the right --quilt option, and you aren't too lucky, dgit will notice the problem and stop, with a useful hint.</p> </dd> 
<dt><b>-d</b><i>distro</i> | <b>--distro=</b><i>distro</i></dt> 
<dd>Specifies that the suite to be operated on is part of distro <i>distro</i>. This overrides the default value found from the git config option <b>dgit-suite.</b><i>suite</i><b>.distro</b>. The only effect is that other configuration variables (used for accessing the archive and dgit-repos) used are <b>dgit-distro.</b><i>distro</i><b>.*</b>. <p>If your suite is part of a distro that dgit already knows about, you can use this option to make dgit work even if your dgit doesn't know about the suite. For example, specifying <b>-ddebian</b> will work when the suite is an unknown suite in the Debian archive.</p> <p>To define a new distro it is necessary to define methods and URLs for fetching (and, for dgit push, altering) a variety of information both in the archive and in dgit-repos. How to set this up is not yet documented.</p> </dd> 
<dt><b>--split-view=auto</b>|<b>always</b>|<b>never</b></dt> 
<dd>Controls whether dgit operates a split view, separating your own branch (as Debian maintainer) from that shown to users of dgit clone and dgit fetch. <p>When split view is in operation dgit will not make or merge any commits onto your own branch. Specifically, only the dgit view will contain dgit's pseudomerges, which bring into the git history previous uploads made with dgit push, and any commits in debian/patches required to make a correct `3.0 (quilt)' source package.</p> <p><b>auto</b> is the default, and splits the view only when needed: i.e., when you are working with a `3.0 (quilt)' source package and a splitting quilt mode: --[quilt=]gbp, dpm, unpatched or baredebian*.</p> <p><b>always</b> splits the view regardless of the source format and the quilt mode.</p> <p><b>never</b> will cause dgit to fail if split view is needed.</p> <p>When split view is in operation, the dgit view is visible in your local git clone, but only in refs specific to dgit: notably <b>remotes/dgit/dgit/</b><i>suite</i> and <b>archive/</b><i>distro</i><b>/</b><i>version</i>.</p> <p>Note that split view does not affect dgit fetch, and is not compatible with dgit pull.</p> </dd> 
<dt><b>-C</b><i>changesfile</i></dt> 
<dd>Specifies the .changes file which is to be uploaded. By default dgit push looks for a single .changes file in the parent directory whose filename suggests it is for the right package and version. <p>If the specified <i>changesfile</i> pathname contains slashes, the directory part is also used as the value for <b>--build-products-dir</b>; otherwise, the changes file is expected in that directory (by default, in <b>..</b>).</p> </dd> 
<dt><b>--upstream-commitish=</b><i>upstream</i></dt> 
<dd>For use with --quilt=baredebian only. Specifies the commit containing the upstream source. This commit must be identical to your .orig tarball. The default is to look for one of the git tags <i>U</i><b> v</b><i>U</i><b> upstream/</b><i>U</i> using the algorithm documented in UPSTREAM TAG SELECTION in <b>git-deborig</b>(1).</dd> 
<dt><b>--rm-old-changes</b></dt> 
<dd>When doing a build, delete any changes files matching <i>package</i><b>_</b><i>version</i><b>_*.changes</b> before starting. This ensures that dgit push (and dgit sbuild) will be able to unambiguously identify the relevant changes files from the most recent build, even if there have been previous builds with different tools or options. The default is not to remove, but <b>--no-rm-old-changes</b> can be used to override a previous --rm-old-changes or the .rm-old-changes configuration setting. <p>Note that <b>dgit push-source</b> will always find the right .changes, regardless of this option.</p> </dd> 
<dt><b>--build-products-dir=</b><i>directory</i></dt> 
<dd>Specifies where to find and create tarballs, binary packages, source packages, .changes files, and so on. <p>By default, dgit uses the parent directory (<b>..</b>).</p> <p>Changing this setting may necessitate moving .orig tarballs to the new directory, so it is probably best to use the <b>dgit.default.build-products-dir</b> configuration setting (see CONFIGURATION, below) which this command line option overrides).</p> </dd> 
<dt><b>--no-rm-on-error</b></dt> 
<dd>Do not delete the destination directory if clone fails.</dd> 
<dt><b>--dep14tag</b> | <b>--no-dep14tag</b></dt> 
<dd>Whether to push a DEP-14 tag (eg <b>debian/</b><i>version</i>) as well as a dgit tag (eg <b>archive/debian/</b><i>version</i>). <p>Pushing a DEP-14 tag is the default. In split view mode, a DEP-14 tag is always pushed, regardless of this option.</p> <p><b>--always-dep14tag</b> is an obsolete alias for --dep14tag, retained for compatibility.</p> </dd> 
<dt><b>--dep14tag-reuse=must</b>|<b>if-exists</b>|<b>replace-unsuitable</b>|<b>replace</b></dt> 
<dd>Whether to use an existing DEP-14 tag, or make a fresh one. Ignored if no DEP-14 tag is to be pushed.</dd>
</dl> <dl> 
<dt><b>--dep14tag-reuse=must</b></dt> 
<dd>Push an existing tag DEP-14 tag. If there is no existing tag, or the existing tag is unsuitable, fail.</dd> 
<dt><b>--dep14tag-reuse=if-exists</b></dt> 
<dd>Push an existing tag DEP-14 tag, if it exists. If there is no existing tag, make one. If there is an existing tag but it is unsuitable, fail. <p>This is the default.</p> </dd> 
<dt><b>--dep14tag-reuse=replace-unsuitable</b></dt> 
<dd>Push an existing tag DEP-14 tag, if it exists and is suitable. If there is no existing tag, or it's unsuitable, make a fresh tag, overwriting the corresponding git ref, and thus deleting any old tag.</dd> 
<dt><b>--dep14tag-reuse=replace</b></dt> 
<dd>Always make a fresh DEP-14 tag, overwriting the corresponding git ref, and thus deleting any old tag. <p>This was the default in dgit 11 and earlier.</p> </dd>
</dl> <dl> 
<dt><b>--dep14tag-verify</b> | <b>--no-dep14tag-verify</b></dt> 
<dd>Whether to verify an existing DEP-14 tag, as part of the suitability check. <p>The default is to consider an unsigned tag suitable (and not verify a signed one).</p> <p>Note that any DEP-14 tag being pushed will be, effectively, countersigned: the hash of the DEP-14 tag object (if there is one) is part of the metadata in the dgit view <b>archive/</b> tag message.</p> </dd> 
<dt><b>-D</b></dt> 
<dd>Prints debugging information to stderr. Repeating the option produces more output (currently, up to -DDDD is meaningfully different).</dd> 
<dt><b>--keep-playground</b>|<b>--no--keep-playground</b></dt> 
<dd>Controls whether to retain the &quot;playground&quot; working directory <b>.git/dgit/unpack</b> even on success, for examination and debugging. The default is <b>--no-keep-playground</b> which deletes the directory after a successful execution.</dd> 
<dt><b>-c</b><i>name</i><b>=</b><i>value</i></dt> 
<dd>Specifies a git configuration option, to be used for this run. dgit itself is also controlled by git configuration options.</dd> 
<dt><b>-v</b><i>version</i>|<b>_</b> | <i><b>--since-version=</b></i>version<i>|<b>_</b></i></dt> 
<dd>Specifies the <b>-v</b><i>version</i> option to pass to dpkg-genchanges, during builds. Changes (from debian/changelog) since this version will be included in the built changes file, and hence in the upload. If this option is not specified, dgit will query the archive and use the latest version uploaded to the intended suite. <p>Specifying <b>_</b> inhibits this, so that no -v option will be passed to dpkg-genchanges (and as a result, only the last stanza from debian/changelog will be used for the build and upload).</p> </dd> 
<dt><b>-m</b><i>maintaineraddress</i></dt> 
<dd>Passed to dpkg-genchanges (eventually).</dd> 
<dt><b>--ch:</b><i>option</i></dt> 
<dd>Specifies a single additional option to pass, eventually, to dpkg-genchanges. <p>Options which are safe to pass include <b>-C</b> (and also <b>-si -sa -sd</b> although these should never be necessary with Debian since dgit automatically calculates whether .origs need to be uploaded.)</p> <p>For other options the caveat below applies.</p> </dd> 
<dt><b>--dput:</b><i>option</i> | <b>--dput:</b><i>option</i> |...</dt> 
<dd>Specifies a single additional option to pass to <b>curl</b>, <b>dput</b>, <b>debsign</b>, <b>dpkg-source</b>, <b>dpkg-buildpackage</b>, <b>dpkg-genchanges</b>, <b>sbuild</b>, <b>pbuilder</b>, <b>cowbuilder</b>, <b>ssh</b>, <b>dgit</b>, <b>git-debrebase</b>, <b>apt-get</b>, <b>apt-cache</b>, <b>gbp-pq</b>, <b>gbp-build</b>, or <b>mergechanges</b>. Can be repeated as necessary. <p>Use of this ability should not normally be necessary. It is provided for working around bugs, or other unusual situations. If you use these options, you may violate dgit's assumptions about the behaviour of its subprograms and cause lossage.</p> <p>For dpkg-buildpackage, dpkg-genchanges, mergechanges and sbuild, the option applies only when the program is invoked directly by dgit. Usually, for passing options to dpkg-genchanges, you should use <b>--ch:</b><i>option</i>.</p> <p>Specifying --git is not effective for some lower-level read-only git operations performed by dgit, and also not when git is invoked by another program run by dgit.</p> <p><b>--curl</b> options are currently ignored, because dgit uses libcurl rather than <a href="/docs/linux/man/1-curl/">curl</a>(1).</p> <p>See notes below regarding ssh and dgit.</p> <p>NB that --gpg:option is not supported (because debsign does not have that facility). But see <b>-k</b> and the <b>keyid</b> distro config setting.</p> </dd> 
<dt><b>--dput!:</b><i>option</i> | <b>--dput!:</b><i>option</i> |...</dt> 
<dd>Specifies an option to remove from the command line for a program called by dgit, as for <b>--</b><i>program</i><i></i><b>:</b><i>option</i> (and the same caveats apply). <p>Any options or arguments exactly identical to <i>option</i> are removed. (It is not an error if there were none.)</p> <p>This can only be used to delete options which are always passed by default by dgit, or to undo a previous <b>--</b><i>program</i><i></i><b>:</b><i>option</i>. It cannot be used to override option(s) dynamically decided on by dgit.</p> </dd> 
<dt><b>--dput=</b><i>program</i> | <b>--dput=</b><i>program</i> |...</dt> 
<dd>Specifies alternative programs to use instead of <b>curl</b>, <b>dput</b>, <b>debsign</b>, <b>dpkg-source</b>, <b>dpkg-buildpackage</b>, <b>dpkg-genbuildinfo</b>, <b>dpkg-genchanges</b>, <b>dpkg-query</b>, <b>sbuild</b>, <b>pbuilder</b>, <b>cowbuilder</b>, <b>gpg</b>, <b>ssh</b>, <b>dgit</b>, <b>git-debrebase</b>, <b>apt-get</b>, <b>apt-cache</b>, <b>git</b>, <b>gbp-pq</b>, <b>gbp-build</b>, or <b>mergechanges</b>. <p>For <b>dpkg-buildpackage</b>, <b>dpkg-genbuildinfo</b>, <b>dpkg-genchanges</b>, <b>dpkg-query</b>, <b>mergechanges</b> and <b>sbuild</b>, this applies only when the program is invoked directly by dgit.</p> <p>For <b>dgit</b>, specifies the command to run on the remote host when dgit rpush needs to invoke a remote copy of itself. (dgit also reinvokes itself as the EDITOR for dpkg-source --commit; this is done using argv[0], and is not affected by --dgit=).</p> <p><b>gbp-build</b>'s value is used instead of gbp build or git-buildpackage. (The default is the latter unless the former exists on PATH.) <b>gbp-pq</b>'s value is used instead of gbp pq. In both cases, unusually, the specified value is split on whitespace to produce a command and possibly some options and/or arguments.</p> <p>For pbuilder and cowbuilder, the defaults are <b>sudo -E pbuilder</b> and <b>sudo -E cowbuilder</b> respectively. Like with gbp-build and gbp pq, the specified value is split on whitespace.</p> <p>For <b>ssh</b>, the default value is taken from the <b>DGIT_SSH</b> or <b>GIT_SSH</b> environment variables, if set (see below). And, for ssh, when accessing the archive and dgit-repos, this command line setting is overridden by the git config variables <b>dgit-distro.</b><i>distro</i><b>.ssh</b> and <b>.dgit.default.ssh</b> (which can in turn be overridden with -c). Also, when dgit is using git to access dgit-repos, only git's idea of what ssh to use (eg, <b>GIT_SSH</b>) is relevant.</p> </dd> 
<dt><b>--existing-package=</b><i>package</i></dt> 
<dd>dgit push needs to canonicalise the suite name. Sometimes, dgit lacks a way to ask the archive to do this without knowing the name of an existing package. Without --new we can just use the package we are trying to push. But with --new that will not work, so we guess <b>dpkg</b> or use the value of this option. This option is not needed with the default mechanisms for accessing the archive.</dd> 
<dt><b>-h</b>|<b>--help</b></dt> 
<dd>Print a usage summary.</dd> 
<dt><b>--initiator-tempdir=</b><i>directory</i></dt> 
<dd>dgit rpush uses a temporary directory on the invoking (signing) host. This option causes dgit to use <i>directory</i> instead. Furthermore, the specified directory will be emptied, removed and recreated before dgit starts, rather than removed after dgit finishes. The directory specified must be an absolute pathname.</dd> 
<dt><b>--dry-run</b> | <b>-n</b></dt> 
<dd>Go through the motions, fetching all information needed, but do not actually update the output(s). For push, dgit does the required checks and leaves the new .dsc and .changes in temporary files, but does not sign, tag, push or upload. <p>This is not a very good simulation. It can easily go wrong in ways that a for-real push wouldn't.</p> </dd> 
<dt><b>--damp-run</b> | <b>-L</b></dt> 
<dd>Go through many more of the motions: do everything that doesn't involve either signing things, or making changes on the public servers. <p>Using this will make unsigned tags, and possibly other local changes, that will get in the way of a for-real push. So be prepared to burn the version number you're using.</p> </dd> 
<dt><b>--force-</b><i>something</i></dt> 
<dd>Instructs dgit to try to proceed despite detecting what it thinks is going to be a fatal problem. <b>This is probably not going to work.</b> These options are provided as an escape hatch, in case dgit is confused. (They might also be useful for testing error cases.)</dd> 
<dt><b>--force-import-dsc-with-dgit-field</b></dt> 
<dd>Tell dgit import-dsc to treat a .dsc with a Dgit field like one without it. The result is a fresh import, discarding the git history that the person who pushed that .dsc was working with.</dd> 
<dt><b>--force-reusing-version</b></dt> 
<dd>Carry on even though this involves reusing a version number of a previous push or upload. It is normally best to give different versions different numbers. Some servers (including, usually, the Debian server) will reject attempts to reuse or replace already-pushed versions.</dd> 
<dt><b>--force-uploading-binaries</b></dt> 
<dd>Carry on and upload binaries even though dgit thinks your distro does not permit that.</dd> 
<dt><b>--force-uploading-source-only</b></dt> 
<dd>Carry on and do a source-only upload, without any binaries, even though dgit thinks your distro does not permit that, or does not permit that in this situation.</dd> 
<dt><b>--force-unrepresentable</b></dt> 
<dd>Carry on even if dgit thinks that your git tree contains changes (relative to your .orig tarballs) which dpkg-source is not able to represent. Your build or push will probably fail later.</dd> 
<dt><b>--force-changes-origs-exactly</b></dt> 
<dd>Use the set of .origs specified in your .changes, exactly, without regard to what is in the archive already. The archive may well reject your upload.</dd> 
<dt><b>--force-unsupported-source-format</b></dt> 
<dd>Carry on despite dgit not understanding your source package format. dgit will probably mishandle it.</dd> 
<dt><b>--force-dsc-changes-mismatch</b></dt> 
<dd>Do not check whether .dsc and .changes match. The archive will probably reject your upload.</dd> 
<dt><b>--force-import-gitapply-absurd</b> | <b>--force-import-gitapply-no-absurd</b></dt> 
<dd>Force on or off the use of the absurd git-apply emulation when running gbp pq import when importing a package from a .dsc. See Debian bug #841867.</dd> 
<dt><b>--force-push-tainted</b></dt> 
<dd>Go ahead and try to push even tainted git objects hat the server says it is going to reject, but without declaring any --deliberately. This option is provided for testing or strange situations, and is not the way to override the taint check: using it will probably just fail later, burning the version number you are using. Use the appropriate --deliberately option instead.</dd> 
<dt><b>--for-push</b></dt> 
<dd>Override the dgit-distro.distro.readonly configuration setting, to specify that we have read/write access and should use the corresponding git and achieve access approach even if the operation is a read-only one.</dd> 
<dt><b>--batch</b></dt> 
<dd>Set behaviours appropriate for noninteractive use. <p>Try to avoid prompting, and try to apply timeouts and perform retries. Batch mode is not completely effective, but may improve reliability in noninteractive settings.</p> <p>Currently the effects are:</p> </dd>
</dl> <dl> 
<dt><b>--retry-schedule=10,20,50,125,400</b></dt> 
<dd>implying 6 attempts taking up to just over 10 minutes.</dd> 
<dt>Various <b>--ssh:-oBatchMode=yes --ssh:-o</b><i>...</i> options</dt> 
<dd>making ssh noninteractive, and having it time out rather than possibly hang indefinitely. (This applies to ssh run by dgit rpush, but not ssh run by git; you may want to set GIT_SSH_COMMAND too.)</dd> 
<dt>Do not print advice on how to retry a failed dgit push.</dt> 

<dd>Further effects may be added in the future. Usually, specify <b>--batch</b> early on the command line, so that any other options you provide explicitly would override such future effects.</dd></dl>
<dl> 
<dt><b>--retry-schedule=</b><i>A</i>,<i>B</i>,<i>C..</i></dt> 
<dd>Retry failing operations, especially upload operations. <p>The argument value is a comma-separated list of timeouts (in seconds), to wait between attempts. There will be one more attempt than the number of timeouts specified.</p> <p>Retries are only partially implemented, but setting this option may improve reliability in the face of unreliable networks and unreliable services.</p> </dd> 
<dt><b>--no-mirror-fallback</b> | <b>--mirror-fallback</b></dt> 
<dd>Specifies whether to try to obtain missing archive artefacts from the distro's fallback mirror. (For Debian, the fallback mirror is <i>https://incoming.debian.org/debian-buildd/</i>.) <p>The default is to try the fallback mirror.</p> </dd> 
<dt><b>--expect-suite</b>=<i>suite</i></dt> 
<dd>Specifies that the dgit rpush invoking host should be willing to sign only a .dsc or .changes file with target suite <i>suite</i>.</dd> 
<dt><b>--expect-version</b>=<i>version</i></dt> 
<dd>Specifies that the dgit rpush invoking host should be willing to sign only a .dsc or .changes file with version <i>version</i>.</dd> 
<dt><b>--tag2upload-builder-mode</b>, <b>--t2u-</b><i>...</i></dt> 
<dd>These options activate configuration and behavioural changes needed when the tag2upload robot invokes dgit. They are not intended for users.</dd> 
<dt><b>--allow-unrelated-histories</b></dt> 
<dd>Pass --allow-unrelated-histories to git merge command when running dgit pull. This makes dgit pull easier to use when the main repository has never been used with dgit and hence has unrelated histories.</dd> 
<dt><b>--dsc-control-add=</b><i>FIELD</i><b>=</b><i>VALUE</i></dt> 
<dd>Add an additional control file field to the .dsc. <p>This is similar to using <b>--dpkg-source:-D</b><i>FIELD</i><b>=</b><i>VALUE</i> except that (i) you can only add an additional field, not override a value; and (ii) for an rpush, the field is added on the invoking (signing) host, not the build host.</p> </dd> 
<dt><b>--ch-control-add=</b><i>FIELD</i><b>=</b><i>VALUE</i></dt> 
<dd>Like <b>--dsc-control-add</b> but for adding fields to the .changes file.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Success.</dd> 
<dt>3</dt> 
<dd>With <b>dgit download-unfetched-origs</b>, the relevant origs were identified, but some of them couldn't be downloaded.</dd> 
<dt>4</dt> 
<dd>Source package does not exist in the requested suite. <p>With <b>dgit download-unfetched-origs</b>, no relevant origs exist in the archive.</p> </dd> 
<dt>5</dt> 
<dd>With <b>dgit download-unfetched-origs</b>, the selection of origs in the archive is confusing: multiple files exist (for the same component), so we cannot uniquely identify which to use.</dd> 
<dt>6</dt> 
<dd>Discrepancy between (generated) source package and git information. See <b>dgit</b>(7). <p>When <b>dgit build-source</b> exits with status 6, the source package *has* been built; it just might not be what was intended.</p> </dd> 
<dt>8</dt> 
<dd>Bad usage.</dd> 
<dt>12</dt> 
<dd>Invalid configuration.</dd> 
<dt>Other</dt> 
<dd>Catastrophic failure.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>dgit can be configured via the git config system. You may set keys with git-config (either in system-global or per-tree configuration), or provide <b>-c</b><i>key</i><b>=</b><i>value</i> on the dgit command line.</p>
<p>Settings likely to be useful for an end user include:</p>
<dl> 
<dt><b>dgit.default.build-products-dir</b></dt> 
<dd>Specifies where to find the built files to be uploaded, when --build-products-dir is not specified. The default is the parent directory (<b>..</b>).</dd> 
<dt><b>dgit-suite.</b><i>suite</i><b>.distro</b> <i>distro</i></dt> 
<dd>Specifies the distro for a suite. dgit keys off the suite name (which appears in changelogs etc.), and uses that to determine the distro which is involved. The config used is thereafter that for the distro. <p><i>suite</i> may be a glob pattern.</p> </dd> 
<dt><b>dgit.default.distro</b><i> distro</i></dt> 
<dd>The default distro for an unknown suite. <p>This is only used if no <b>/usr/share/distro-info/</b><i>somedistro</i><b>.csv</b> mentions the specified suite.</p> </dd> 
<dt><b>dgit.default.default-suite</b><i> suite</i></dt> 
<dd>The default suite (eg for clone).</dd> 
<dt><b>dgit.default.</b>*</dt> 
<dd>for each <b>dgit-distro.</b><i>distro</i><b>.</b>*, the default value used if there is no distro-specific setting.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.build-source-check-correspondence</b></dt> 
<dd>Whether <b>dgit build-source</b> should check that the resulting source package properly corresponds to the git HEAD. True by default. (Correspondence checking cannot be disabled for <b>dgit push!</b>, since that would lead to the publication of broken outputs.)</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.clean-mode</b></dt> 
<dd>One of the values for the command line --clean= option; used if --clean is not specified.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.clean-mode-newer</b></dt> 
<dd>Like .clean-mode, but ignored if the value is unknown to this version of dgit. Setting both .clean-mode and .clean-mode-newer is useful to provide a single git config compatible with different dgit versions.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.quilt-mode</b></dt> 
<dd>One of the values for the command line --quilt= option; used if --quilt is not specified. (Not used with operations that imply a quilt mode, such as <b>gbp-build</b>.)</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.quilt-mode-gbp</b></dt> 
<dd>The default quilt mode to use for <b>gbp-build</b>, if --quilt is not specified. Does not affect the meaning of <b>--gbp</b>, which is still just an alias for <b>--quilt=gbp</b> and therefore takes precedence over the configuration.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.split-view</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.rm-old-changes</b></dt> 
<dd>Boolean, used if neither --rm-old-changes nor --no-rm-old-changes is specified. The default is not to remove.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.readonly</b> <b>auto</b>|<b>a</b> | <b>true</b>|<b>t</b>|<b>y</b>|<b>1</b> | <b>false</b>|<b>f</b>|<b>n</b>|<b>0</b></dt> 
<dd>Whether you have push access to the distro. For Debian, it is OK to use auto, which uses readonly mode if you are not pushing right now; but, setting this to false will avoid relying on the mirror of the dgit git repository server.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.keyid</b></dt> 
<dd>See also <b>-k</b>.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.mirror</b><i> url</i></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.mirror-fallback</b><i> url</i></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.username</b></dt> 
<dd>Not relevant for Debian.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.upload-host</b></dt> 
<dd>Might be useful if you have an intermediate queue server.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.user-name</b><i> </i><b>dgit-distro.</b><i>distro</i><b>.user-email</b></dt> 
<dd>Values to configure for user.name and user.email in new git trees. If not specified, the DEBFULLNAME and DEBEMAIL environment variables are used, respectively. Only used if .setup-usermail is not disabled.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.setup-useremail</b></dt> 
<dd>Whether to set user.name and user.email in new git trees. True by default. Ignored for dgit setup-useremail, which does it anyway.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.setup-mergechangelogs</b></dt> 
<dd>Whether to set up a merge driver which uses dpkg-mergechangelogs for debian/changelog. True by default. Ignored for dgit setup-mergechangelogs, which does it anyway.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.setup-gitattributes</b></dt> 
<dd>Whether to configure .git/info/attributes to suppress checkin/checkout file content transformations in new git trees. True by default. Ignored for dgit setup-gitattributes, which does it anyway.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.cmd-</b><i>cmd</i></dt> 
<dd>Program to use instead of <i>cmd</i>. Works like <b>--</b><i>cmd</i><b>=</b>... .</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.opts-</b><i>cmd</i></dt> 
<dd>Extra options to pass to <i>cmd</i>. Works like <b>--</b><i>cmd</i><b>:</b>... . To pass several options, configure multiple values in git config (with git config --add). The options for <b>dgit.default.opts-</b><i>cmd</i> and <b>dgit-distro.</b><i>distro</i><b>/push.opts-</b><i>cmd</i> are all used, followed by options from dgit's command line.</dd>
</dl> <h2>ACCESS CONFIGURATION</h2>
<p>There are many other settings which specify how a particular distro's services (archive and git) are provided. These should not normally be adjusted, but are documented for the benefit of distros who wish to adopt dgit.</p>
<dl> 
<dt><b>dgit-distro.</b><i>distro</i><b>.nominal-distro</b></dt> 
<dd>Shown in git tags, Dgit fields, and so on.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.alias-canon</b></dt> 
<dd>Used for all access configuration lookup.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>/push.</b>*</dt> 
<dd>If set, overrides corresponding non <b>/push</b> config when <b>readonly=false</b>, or when pushing and <b>readonly=auto</b>.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.git-url</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.git-url</b>[<b>-suffix</b>]</dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.git-proto</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.git-path</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.git-check</b> <b>true</b>|<b>false</b>|<b>url</b>|<b>ssh-cmd</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.git-check-suffix</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.unsupported-error</b></dt> 
<dd>Reject attempts to access <i>distro</i>. Config is custom error message.</dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.policy-query-supported-ssh</b><i> </i><b>false</b><i>|</i><b>unknown</b><i>|</i><b>true</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.diverts.divert</b> <b>new-distro</b>|<b>/</b><i>distro-suffix</i></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.git-create</b><i> </i><b>ssh-cmd</b><i>|</i><b>true</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.archive-query</b> <b>ftpmasterapi:</b> | <b>madison:</b><i>distro</i> | <b>dummycat:</b><i>/path</i> | <b>aptget:</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.archive-query-</b>(<b>url</b>|<b>tls-key</b>|<b>curl-ca-args</b>)</dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.madison-distro</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.archive-query-default-component</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.dep14tag</b> <b>want</b>|<b>no</b>[|<b>always</b>]</dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.dep14tag-reuse</b> <b>must</b>|<b>if-exists</b>|<b>replace-unsuitable</b>|<b>replace</b></dt> 
<dd><b>dgit-distro.</b><i>distro</i><b>.dep14tag-verify</b> <b>true</b>|<b>false</b></dd> 
<dt><b>dgit-distro.</b><i>distro</i><b>.ssh</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.git-</b>(<b>user</b>|<b>host</b>|<b>user-force</b>)</dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.backports-quirk</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.rewrite-map-enable</b></dt> 
 
<dt><b>dgit-distro.</b><i>distro</i><b>.source-only-uploads</b> <b>ok</b>|<b>always</b>|<b>never</b>|<b>not-wholly-new</b></dt> 
 
<dt><b>dgit.default.old-dsc-distro</b></dt> 
 
<dt><b>dgit.dsc-url-proto-ok.</b><i>protocol</i></dt> 
 
<dt><b>dgit.dsc-url-proto-ok.bad-syntax</b></dt> 
 
<dt><b>dgit.default.dsc-url-proto-ok</b></dt> 
 
<dt><b>dgit.default.push-subcmd</b><i> </i><b>source</b><i>|</i><b>built</b><i>|</i><b>warn,built</b><i>|</i><b>reject</b></dt> 
<dd>Controls the behaviour of <b>dgit push</b>.</dd> 
<dt><b>dgit.vcs-git.suites</b> <i>suite</i>[<b>;</b>...]</dt> 

</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>DGIT_SSH</b>, <b>GIT_SSH</b></dt> 
<dd>specify an alternative default program (and perhaps arguments) to use instead of ssh. DGIT_SSH is consulted first and may contain arguments; if it contains any whitespace will be passed to the shell. GIT_SSH specifies just the program; no arguments can be specified, so dgit interprets it the same way as git does. See also the --ssh= and --ssh: options.</dd> 
<dt><b>DEBEMAIL</b>, <b>DEBFULLNAME</b></dt> 
<dd>Default git user.email and user.name for new trees. See <b>dgit setup-new-tree</b>.</dd> 
<dt><b>gpg</b>, <b>dpkg-</b>..., <b>debsign</b>, <b>git</b>, <b>libcurl</b>, <b>dput</b></dt> 
<dd>and other subprograms and modules used by dgit are affected by various environment variables. Consult the documentation for those programs for details.</dd>
</dl> <h2>SUPPORT ON OLD DISTRIBUTIONS</h2>
<p>We aim to make modern dgit installable and useable on old versions of Debian, and on derivatives. One reason this is helpful is that it can be necessary to upgrade to handle strange source packages that trigger bugs (in dgit or tools that dgit runs).</p>
<p>This version of <b>dgit.deb</b> is directly installable, and functional (with <b>apt install dgit.deb</b>) all the way back to Debian 12 bookworm) and later; this is tested in our CI. It is likely to work on many Debian derivatives, too.</p> <h2>BUGS</h2>
<p>There should be a `dgit rebase-prep' command or some such to turn a fast-forwarding branch containing pseudo-merges back into a rebasing patch stack. It might have to leave a note for a future dgit push.</p>
<p>If the dgit push fails halfway through, it is not necessarily restartable and idempotent. It would be good to check that the proposed signing key is available before starting work.</p>
<p>dgit's build functions, and dgit push, may make changes to your current HEAD. Sadly this is necessary for packages in the `3.0 (quilt)' source format. This is ultimately due to what I consider design problems in quilt and dpkg-source.</p>
<p>--dry-run does not always work properly, as not doing some of the git fetches may result in subsequent actions being different. Doing a non-dry-run dgit fetch first will help. --damp-run is likely to work much better.</p> <h2>SEE ALSO</h2>
<p><b>dgit</b>(7), <b>dgit-downstream-dsc</b>(7), <b>dgit-maint-bpo</b>(7), <b>dgit-maint-debrebase</b>(7), <b>dgit-maint-gbp</b>(7), <b>dgit-maint-merge</b>(7), <b>dgit-maint-native</b>(7), <b>dgit-nmu-simple</b>(7), <b>dgit-sponsorship</b>(7), <b>dgit-user</b>(7), <b><a href="/docs/linux/man/3-libcurl/">libcurl</a></b>(3), <b>dput</b>(1), <b><a href="/docs/linux/man/1-debsign/">debsign</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1), <b>git-buildpackage</b>(1), <b><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a></b>(1), <br/> https://browse.dgit.debian.org/</p>
