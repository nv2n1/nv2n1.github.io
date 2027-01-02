---
title: "git-debrebase(5)"
name: "git-debrebase"
section: "5"
letter: "g"
url: "/docs/linux/man/5-git-debrebase/"
description: "git-debrebase – git data model for Debian packaging"
---

<p>git-debrebase – git data model for Debian packaging</p> <h2>INTRODUCTION</h2>
<p>git-debrebase is a tool for representing in git, and manpulating, Debian packages based on upstream source code.</p>
<p>The Debian packaging has a fast forwarding history. The delta queue (changes to upstream files) is represented as a series of individual git commits, which can worked on with rebase, and also shared.</p> <h3>DISCUSSION</h3>
<p>git-debrebase is designed to work well with dgit. git-debrebase can also be used in workflows without source packages, for example to work on Debian-format packages outside or alongside Debian.</p>
<p>git-debrebase itself is not very suitable for use by Debian derivatives, to work on packages inherited from Debian, because it assumes that you want to throw away any packaging provided by your upstream. However, use of git-debrebase in Debian does not make anything harder for derivatives, and it can make some things easier.</p>
<p>When using gitk on branches managed by git-debrebase, <b>gitk --date-order</b>, <b>gitk --first-parent</b> and <b>gitk -- :.</b> (or <b>gitk .</b>) produce more useful output than the default.</p> <h2>TERMINOLOGY</h2>
<dl> 
<dt>Pseudomerge</dt> 
<dd>A merge which does not actually merge the trees; instead, it is constructed by taking the tree from one of the parents (ignoring the contents of the other parents). These are used to make a rewritten history fast forward from a previous tip, so that it can be pushed and pulled normally. Manual construction of pseudomerges can be done with &quot;git merge -s ours&quot; but is not normally needed when using git-debrebase.</dd> 
<dt>Packaging files</dt> 
<dd>Files in the source tree within <b>debian/</b>, excluding anything in <b>debian/patches/</b>.</dd> 
<dt>Upstream</dt> 
<dd>The version of the package without Debian's packaging. Typically provided by the actual upstream project, and sometimes tracked by Debian contributors in a branch &quot;upstream&quot;. <p>Upstream contains upstream files, but some upstreams also contain packaging files in <b>debian/</b>. Any such non-upstream files found in upstream are thrown away by git-debrebase each time a new upstream version is incorporated.</p> </dd> 
<dt>Upstream files</dt> 
<dd>Files in the source tree outside <b>debian/</b>. These may include unmodified source from upstream, but also files which have been modified or created for Debian.</dd> 
<dt>Delta queue</dt> 
<dd>Debian's changes to upstream files: a series of git commits.</dd> 
<dt>Quilt patches</dt> 
<dd>Files in <b>debian/patches/</b> generated for the benefit of dpkg-source's 3.0 (quilt) .dsc source package format. Not used, often deleted, and regenerated when needed (such as when uploading to Debian), by git-debrebase.</dd> 
<dt>Interchange branch; breakwater; stitched; laundered</dt> 
<dd>See &quot;BRANCHES AND BRANCH STATES - OVERVIEW&quot;.</dd> 
<dt>Anchor; Packaging</dt> 
<dd>See &quot;BRANCH CONTENTS - DETAILED SPECIFICATION&quot;.</dd> 
<dt>ffq-prev; debrebase-last</dt> 
<dd>See &quot;STITCHING, PSEUDO-MERGES, FFQ RECORD&quot;.</dd>
</dl> <h2>DIAGRAM</h2>
<pre>           ------/--A!----/--B3!--%--/--&gt; interchange view
                /        /          /      with debian/ directory
               %        %          %       entire delta queue applied
              /        /          /        3.0 (quilt) has debian/patches
             /        /          3*       &quot;master&quot; on Debian git servers
            /        /          /
           2*       2*         2
          /        /          /
         1        1          1    breakwater branch, merging baseline
        /        /          /     unmodified upstream code
    ---@-----@--A----@--B--C      plus debian/ (but no debian/patches)
      /     /       /                     no ref refers to this: we
   --#-----#-------#-----&gt; upstream        reconstruct its identity by
                                           inspecting interchange branch
    Key:
      1,2,3   commits touching upstream files only
      A,B,C   commits touching debian/ only
      B3      mixed commit (eg made by an NMUer)
      #       upstream releases
     -@-      anchor merge, takes contents of debian/ from the
     /         previous `breakwater' commit and rest from upstream
     -/-      pseudomerge; contents are identical to
     /         parent lower on diagram.
      %       dgit- or git-debrebase- generated commit of debian/patches.
              `3.0 (quilt)' only; generally dropped by git-debrebase.
      *       Maintainer's HEAD was here while they were editing,
              before they said they were done, at which point their
              tools made -/- (and maybe %) to convert to
              the fast-forwarding interchange branch.
      !       NMUer's HEAD was here when they said `dgit push'.
              Rebase branch launderer turns each ! into an
              equivalent *.
</pre> <h2>BRANCHES AND BRANCH STATES - OVERVIEW</h2>
<p>git-debrebase has one primary branch, the <b>interchange branch</b>. This branch is found on Debian contributors' workstations (typically, a maintainer would call it <b>master</b>), in the Debian dgit git server as the suite branch (<b>dgit/dgit/sid</b>) and on other git servers which support Debian work (eg <b>master</b> on salsa).</p>
<p>The interchange branch is fast-forwarding (by virtue of pseudomerges, where necessary).</p>
<p>It is possible to have multiple different interchange branches for the same package, stored as different local and remote git branches. However, divergence should be avoided where possible - see &quot;OTHER MERGES&quot;.</p>
<p>A suitable interchange branch can be used directly with dgit. In this case each dgit archive suite branch is a separate interchange branch.</p>
<p>Within the ancestry of the interchange branch, there is another important, implicit branch, the <b>breakwater</b>. The breakwater contains unmodified upstream source, but with Debian's packaging superimposed (replacing any &quot;debian/&quot; directory that may be in the upstream commits). The breakwater does not contain any representation of the delta queue (not even debian/patches). The part of the breakwater processed by git-debrebase is the part since the most recent <b>anchor</b>, which is usually a special merge generated by git-debrebase.</p>
<p>When working, locally, the user's branch can be in a rebasing state, known as <b>unstitched</b>. While a branch is unstitched, it is not in interchange format. The previous interchange branch tip is recorded, so that the previous history and the user's work can later be stitched into the fast-forwarding interchange form.</p>
<p>An unstitched branch may be in <b>laundered</b> state, which means it has a more particular special form convenient for manipulating the delta queue.</p> <h2>BRANCH CONTENTS - DETAILED SPECIFICATION</h2>
<p>It is most convenient to describe the <b>breakwater</b> branch first. A breakwater is <b>fast-forwarding</b>, but is not usually named by a ref. It contains <b>in this order</b> (ancestors first):</p>
<dl> 
<dt>Anchor</dt> 
<dd>An <b>anchor</b> commit, which is usually a special two-parent merge: <p>The first parent contains the most recent version, at that point, of the Debian packaging (in debian/); it also often contains upstream files, but they are to be ignored. Often the first parent is a previous breakwater tip.</p> <p>The second parent is an upstream source commit. It may sometimes contain a debian/ subdirectory, but if so that is to be ignored. The second parent's upstream files are identical to the anchor's. Anchor merges always contain &quot;[git-debrebase anchor: ...]&quot; as a line in the commit message.</p> <p>Alternatively, an anchor may be a single-parent commit which introduces the &quot;debian/&quot; directory and makes no other changes: ie, the start of Debian packaging.</p> </dd> 
<dt>Packaging</dt> 
<dd>Zero or more single-parent commits containing only packaging changes. (And no quilt patch changes.)</dd>
</dl>
<p>The <b>laundered</b> branch state is <b>rebasing</b>. A laundered branch is based on a breakwater but also contains, additionally, <b>after</b> the breakwater, a representation of the delta queue:</p>
<dl> 
<dt>Delta queue commits</dt> 
<dd>Zero or more single-parent commits containing only changes to upstream files.</dd>
</dl>
<p>The merely <b>unstitched</b> (ie, unstitched but unlaundered) branch state is also <b>rebasing</b>. It has the same contents as the laundered state, except that it may contain, additionally, <b>in any order but after the breakwater</b>:</p>
<dl> 
<dt>Linear commits to the source</dt> 
<dd>Further commit(s) containing changes to to upstream files and/or to packaging, possibly mixed within a single commit. (But not quilt patch changes.)</dd> 
<dt>Quilt patch addition for `3.0 (quilt)'</dt> 
<dd>Commit(s) which add patches to <b>debian/patches/</b>, and add those patches to the end of <b>series</b>. <p>These are only necessary when working with packages in &quot;.dsc 3.0 (quilt)&quot; format. For git-debrebase they are purely an output; they are deleted when branches are laundered. git-debrebase takes care to make a proper patch series out of the delta queue, so that any resulting source packages are nice.</p> </dd>
</dl>
<p>Finally, an <b>interchange</b> branch is <b>fast forwarding</b>. It has the same contents as an unlaundered branch state, but may (and usually will) additionally contain (in some order, possibly intermixed with the extra commits which may be found on an unstitched unlaundered branch):</p>
<dl> 
<dt>Pseudomerge to make fast forward</dt> 
<dd>A pseudomerge making the branch fast forward from previous history. The contributing parent is itself in interchange format. Normally the overwritten parent is a previous tip of an interchange branch, but this is not necessary as the overwritten parent is not examined. <p>If the two parents have identical trees, the one with the later commit date (or, if the commit dates are the same, the first parent) is treated as the contributing parent.</p> </dd> 
<dt>dgit dsc import pseudomerge</dt> 
<dd>Debian .dsc source package import(s) made by dgit (during dgit fetch of a package most recently uploaded to Debian without dgit, or during dgit import-dsc). <p>git-debrebase requires that each such import is in the fast-forwarding format produced by dgit: a two-parent pseudomerge, whose contributing parent is in the non-fast-forwarding dgit dsc import format (not described further here), and whose overwritten parent is the previous interchange tip (eg, the previous tip of the dgit suite branch).</p> </dd>
</dl> <h2>STITCHING, PSEUDO-MERGES, FFQ RECORD</h2>
<p>Whenever the branch &quot;refs/B&quot; is unstitched, the previous head is recorded in the git ref &quot;refs/ffq-prev/B&quot;.</p>
<p>Unstiched branches are not fast forward from the published interchange branches [1]. So before a branch can be pushed, the right pseudomerge must be reestablished. This is the stitch operation, which consumes the ffq-prev ref.</p>
<p>When the user has an unstitched branch, they may rewrite it freely, from the breakwater tip onwards. Such a git rebase is the default operation for git-debrebase. Rebases should not go back before the breakwater tip, and certainly not before the most recent anchor.</p>
<p>Unstitched branches must not be pushed to interchange branch refs (by the use of &quot;git push -f&quot; or equivalent). It is OK to share an unstitched branch in similar circumstances and with similar warnings to sharing any other rebasing git branch.</p>
<p>[1] Strictly, for a package which has never had a Debian delta queue, the interchange and breakwater branches may be identical, in which case the unstitched branch is fast forward from the interchange branch and no pseudomerge is needed.</p>
<p>When ffq-prev is not present, &quot;refs/debrebase-last/B&quot; records some ancestor of refs/B, (usually, the result of last stitch). This is used for status printing and some error checks - especially for printing guesses about what a problem is. To determine whether a branch is being maintained in git-debrebase form it is necessary to walk its history.</p> <h2>OTHER MERGES</h2>
<p>Note that the representation described here does not permit general merges on any of the relevant branches. For this reason the tools will try to help the user avoid divergence of the interchange branch.</p>
<p>See <b>dgit-maint-debrebase</b>(7) for a discussion of what kinds of behaviours should be avoided because they might generate such merges.</p>
<p>Nonlinear (merging) history in the interchange branch is awkward because it (obviously) does not preserve the linearity of the delta queue. Easy merging of divergent delta queues is a research problem.</p>
<p>If a general merge is detected, git-debrebase will treat each side of the merge as a git-debrebase interchange branch, and to attempt to resolve them into a coherent view. When this attempt succeeds, the output is likely to be correct.</p>
<p>If automatic resolution fails, an incomprehensible pile of multidimensional merge wreckage will be left in git refs under &quot;refs/debrebase/wreckage/&quot;. You are not likely to be able to resolve this without expert help. If this happens, please file a bug, with a formal Steps to Reproduce, including the URL for your public repository, the precise git commitid of your current branch.</p> <h2>LEGAL OPERATIONS</h2>
<p>The following basic operations follow from this model (refer to the diagram above):</p>
<dl> 
<dt>Append linear commits</dt> 
<dd>No matter the branch state, it is always fine to simply git commit (or cherry-pick etc.) commits containing upstream file changes, packaging changes, or both. <p>(This may make the branch unlaundered.)</p> </dd> 
<dt>Launder branch</dt> 
<dd>Record the previous head in ffq-prev, if we were stitched before (and delete debrebase-last). <p>Reorganise the current branch so that the packaging changes come first, followed by the delta queue, turning &quot;-@-A-1-2-B3&quot; into &quot;...@-A-B-1-2-3&quot;.</p> <p>Drop pseudomerges and any quilt patch additions.</p> </dd> 
<dt>Interactive rebase</dt> 
<dd>With a laundered branch, one can do an interactive git rebase of the delta queue.</dd> 
<dt>New upstream rebase</dt> 
<dd>Start rebasing onto a new upstream version, turning &quot;...#..@-A-B-1-2-3&quot; into &quot;(...#..@-A-B-, ...#'-)@'-1-2&quot;. <p>This has to be a wrapper around git-rebase, which prepares @' and then tries to rebase 1 2 onto @'. If the user asks for an interactive rebase, @' doesn't appear in the commit list, since @' is the newbase of the rebase (see <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1)).</p> <p>Note that the construction of @' cannot fail because @' simply copies debian/ from B and and everything else from #'. (Rebasing A and B is undesirable. We want the debian/ files to be non-rebasing so that git log shows the packaging history.)</p> </dd> 
<dt>Stitch</dt> 
<dd>Make a pseudomerge, whose contributing parent is the unstitched branch and whose overwritten parent is ffq-prev, consuming ffq-prev in the process (and writing debrebase-last instead). Ideally the contributing parent would be a laundered branch, or perhaps a laundered branch with a quilt patch addition commit.</dd> 
<dt>Commit quilt patches</dt> 
<dd>To generate a tree which can be represented as a 3.0 (quilt) .dsc source package, the delta queue must be reified inside the git tree in <b>debian/patches/</b>. These patch files can be stripped out and/or regenerated as needed.</dd>
</dl> <h2>ILLEGAL OPERATIONS</h2>
<p>Some git operations are not permitted in this data model. Performing them will break git-debrebase.</p>
<dl> 
<dt>General merges</dt> 
<dd>See &quot;OTHER MERGES&quot;, above.</dd> 
<dt>git-rebase starting too soon, or without base argument</dt> 
<dd>git-rebase must not be invoked in such a way that the chosen base is before the anchor, or before the last pseudomerge. This is because git-rebase mangles merges. git rebase --preserve-merges is also dangerous. <p>git-rebase without a base argument will often start too early.</p> <p>For these reasons, it is better to use git-debrebase and let it choose the base for your rebase. If you do realise you have made this mistake, it is best to use the reflog to recover to a suitable good previous state.</p> </dd> 
<dt>Editing debian/patches</dt> 
<dd>debian/patches is an output from git-debrebase, not an input. If you edit patches git-debrebase will complain and refuse to work. If you add patches your work is likely to be discarded. <p>Instead of editing patches, use git-debrebase to edit the corresponding commits.</p> </dd> 
<dt>Renaming (etc.) branch while unstitched</dt> 
<dd>The previous HEAD, which will be pseudomerged over by operations like git-debrebase stitch, is recorded in a ref name derived from your branch name. <p>If you rename unstitched branches, this information can get out of step.</p> <p>Conversely, creating a new branch from an unstitched branch is good for making a branch to play about in, but the result cannot be stitched.</p> </dd>
</dl> <h2>COMMIT MESSAGE ANNOTATIONS</h2>
<p>git-debrebase makes annotations in the messages of commits it generates.</p>
<p>The general form is</p>

<pre>  [git-debrebase COMMIT-TYPE [ ARGS...]: PROSE, MORE PROSE]
</pre>
<p>git-debrebase treats anything after the colon as a comment, paying no attention to PROSE.</p>
<p>The full set of annotations is: <br/> [git-debrebase split: mixed commit, debian part] <br/> [git-debrebase split: mixed commit, upstream-part] <br/> [git-debrebase convert dgit import: debian changes] <br/> [git-debrebase anchor: convert dgit import, upstream changes]</p>

<pre>  [git-debrebase upstream-combine . PIECE[ PIECE...]: new upstream]
  [git-debrebase anchor: new upstream NEW-UPSTREAM-VERSION, merge]
  [git-debrebase changelog: new upstream NEW-UPSTREAM-VERSION]
  [git-debrebase make-patches: export and commit patches]
  [git-debrebase convert-from-gbp: drop patches]
  [git-debrebase anchor: declare upstream]
  [git-debrebase pseudomerge: stitch]
  [git-debrebase merged-breakwater: constructed from vanilla merge]
  [git-debrebase convert-to-gbp: commit patches]
  [git-debrebase convert-from-dgit-view upstream-import-convert: VERSION]
  [git-debrebase convert-from-dgit-view drop-patches]
</pre>
<p>Only anchor merges have the &quot;[git-debrebase anchor: ...]&quot; tag. Single-parent anchors are not generated by git-debrebase, and when made manually should not contain any &quot;[git-debrebase ...]&quot; annotation.</p>
<p>The &quot;split mixed commit&quot; and &quot;convert dgit import&quot; tags are added to the pre-existing commit message, when git-debrebase rewrites the commit.</p> <h2>APPENDIX - DGIT IMPORT HANDLING</h2>
<p>The dgit .dsc import format is not documented or specified (so some of the following terms are not defined anywhere). The dgit import format it is defined by the implementation in dgit, of which git-debrebase has special knowledge.</p>
<p>Consider a non-dgit NMU followed by a dgit NMU:</p>

<pre>            interchange --/--B3!--%--//----D*--&gt;
                         /          /
                        %          4
                       /          3
                      /          2
                     /          1
                    2          &amp;_
                   /          /| \
                  1          0 00 =XBC%
                 /
                /
          --@--A     breakwater
           /
        --#--------&gt; upstream
 Supplementary key:
    =XBC%     dgit tarball import of .debian.tar.gz containing
               Debian packaging including changes B C and quilt patches
    0         dgit tarball import of upstream tarball
    00        dgit tarball import of supplementary upstream piece
    &amp;_        dgit import nearly-breakwater-anchor
    //        dgit fetch / import-dsc pseudomerge to make fast forward
    &amp;'        git-debrebase converted import (upstream files only)
    C'        git-debrebase converted packaging change import
    * **      before and after HEAD
</pre>
<p>We want to transform this into:</p>
<dl> 
<dt>I. No new upstream version</dt> 
<dd> <pre> (0 + 00 eq #)
                        --/--B3!--%--//-----D*-------------/--&gt;
                         /          /                     /
                        %          4                     4**
                       /          3                     3
                      /          2                     2
                     /          1                     1
                    2          &amp;_                    /
                   /          /| \                  /
                  1          0 00 =XBC%            /
                 /                                /
                /                                /
          --@--A-----B---------------------C'---D
           /
        --#-----------------------------------------&gt;
    </pre> </dd> 
<dt>II. New upstream</dt> 
<dd> <pre> (0 + 00 neq #)
                        --/--B3!--%--//-----D*-------------/--&gt;
                         /          /                     /
                        %          4                     4**
                       /          3                     3
                      /          2                     2
                     /          1                     1
                    2          &amp;_                    /
                   /          /| \                  /
                  1          0 00 =XBC%            /
                 /                                /
                /                                /
          --@--A-----B-----------------@---C'---D
           /                          /
        --#--------------------- - - / - - ---------&gt;
                                    /
                                   &amp;'
                                  /|
                                 0 00
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>git-debrebase</b>(1), <b>dgit-maint-rebase</b>(7), <b><a href="/docs/linux/man/1-dgit/">dgit</a></b>(1)</p>
