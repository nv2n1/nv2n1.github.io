---

title: "git-cherry-pick(1)"
name: "git-cherry-pick"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-cherry-pick/"
description: "git-cherry-pick – Apply the changes introduced by some existing commits"
---

<p>git-cherry-pick – Apply the changes introduced by some existing commits</p> <h2>SYNOPSIS</h2>
<pre><code>git cherry-pick [--edit] [-n] [-m &lt;parent-number&gt;] [-s] [-x] [--ff]
                  [-S[&lt;keyid&gt;]] &lt;commit&gt;...
git cherry-pick (--continue | --skip | --abort | --quit)</code></pre><h2>DESCRIPTION</h2>
<p>Given one or more existing commits, apply the change each one introduces, recording a new commit for each. This requires your working tree to be clean (no modifications from the HEAD commit).</p>
<p>When it is not obvious how to apply a change, the following happens:</p>

<p>1.The current branch and <b>HEAD</b> pointer stay at the last commit successfully made.</p>

<p>2.The <b>CHERRY_PICK_HEAD</b> ref is set to point at the commit that introduced the change that is difficult to apply.</p>

<p>3.Paths in which the change applied cleanly are updated both in the index file and in your working tree.</p>

<p>4.For conflicting paths, the index file records up to three versions, as described in the &quot;TRUE MERGE&quot; section of <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1). The working tree files will include a description of the conflict bracketed by the usual conflict markers &lt;&lt;&lt;&lt;&lt;&lt;&lt; and &gt;&gt;&gt;&gt;&gt;&gt;&gt;.</p>

<p>5.No other modifications are made.</p>
<p>See <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1) for some hints on resolving such conflicts.</p> <h2>OPTIONS</h2>
<p>&lt;commit&gt;...</p>
<p>Commits to cherry-pick. For a more complete list of ways to spell commits, see <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7). Sets of commits can be passed but no traversal is done by default, as if the <b>--no-walk</b> option was specified, see <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1). Note that specifying a range will feed all &lt;commit&gt;... arguments to a single revision walk (see a later example that uses <i>maint master..next</i>).</p>
<p>-e, --edit</p>
<p>With this option, <i>git cherry-pick</i> will let you edit the commit message prior to committing.</p>
<p>--cleanup=&lt;mode&gt;</p>
<p>This option determines how the commit message will be cleaned up before being passed on to the commit machinery. See <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1) for more details. In particular, if the <i>&lt;mode&gt;</i> is given a value of <b>scissors</b>, scissors will be appended to <b>MERGE_MSG</b> before being passed on in the case of a conflict.</p>
<p>-x</p>
<p>When recording the commit, append a line that says &quot;(cherry picked from commit ...)&quot; to the original commit message in order to indicate which commit this change was cherry-picked from. This is done only for cherry picks without conflicts. Do not use this option if you are cherry-picking from your private branch because the information is useless to the recipient. If on the other hand you are cherry-picking between two publicly visible branches (e.g. backporting a fix to a maintenance branch for an older release from a development branch), adding this information can be useful.</p>
<p>-r</p>
<p>It used to be that the command defaulted to do <b>-x</b> described above, and <b>-r</b> was to disable it. Now the default is not to do <b>-x</b> so this option is a no-op.</p>
<p>-m &lt;parent-number&gt;, --mainline &lt;parent-number&gt;</p>
<p>Usually you cannot cherry-pick a merge because you do not know which side of the merge should be considered the mainline. This option specifies the parent number (starting from 1) of the mainline and allows cherry-pick to replay the change relative to the specified parent.</p>
<p>-n, --no-commit</p>
<p>Usually the command automatically creates a sequence of commits. This flag applies the changes necessary to cherry-pick each named commit to your working tree and the index, without making any commit. In addition, when this option is used, your index does not have to match the HEAD commit. The cherry-pick is done against the beginning state of your index.</p><p>This is useful when cherry-picking more than one commits' effect to your index in a row.</p> <p>-s, --signoff</p>
<p>Add a <b>Signed-off-by</b> trailer at the end of the commit message. See the signoff option in <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1) for more information.</p>
<p>-S[&lt;keyid&gt;], --gpg-sign[=&lt;keyid&gt;], --no-gpg-sign</p>
<p>GPG-sign commits. The <b>keyid</b> argument is optional and defaults to the committer identity; if specified, it must be stuck to the option without a space. <b>--no-gpg-sign</b> is useful to countermand both <b>commit.gpgSign</b> configuration variable, and earlier <b>--gpg-sign</b>.</p>
<p>--ff</p>
<p>If the current HEAD is the same as the parent of the cherry-pick’ed commit, then a fast forward to this commit will be performed.</p>
<p>--allow-empty</p>
<p>By default, cherry-picking an empty commit will fail, indicating that an explicit invocation of <b>git</b> <b>commit</b> <b>--allow-empty</b> is required. This option overrides that behavior, allowing empty commits to be preserved automatically in a cherry-pick. Note that when &quot;--ff&quot; is in effect, empty commits that meet the &quot;fast-forward&quot; requirement will be kept even without this option. Note also, that use of this option only keeps commits that were initially empty (i.e. the commit recorded the same tree as its parent). Commits which are made empty due to a previous commit will cause the cherry-pick to fail. To force the inclusion of those commits, use <b>--empty=keep</b>.</p>
<p>--allow-empty-message</p>
<p>By default, cherry-picking a commit with an empty message will fail. This option overrides that behavior, allowing commits with empty messages to be cherry picked.</p>
<p>--empty=(drop|keep|stop)</p>
<p>How to handle commits being cherry-picked that are redundant with changes already in the current history.</p><p><b>drop</b></p>
<p>The commit will be dropped.</p>
<p><b>keep</b></p>
<p>The commit will be kept. Implies <b>--allow-empty</b>.</p>
<p><b>stop</b></p>
<p>The cherry-pick will stop when the commit is applied, allowing you to examine the commit. This is the default behavior.</p>
<p>Note that <b>--empty=drop</b> and <b>--empty=stop</b> only specify how to handle a commit that was not initially empty, but rather became empty due to a previous commit. Commits that were initially empty will still cause the cherry-pick to fail unless one of <b>--empty=keep</b> or <b>--allow-empty</b> are specified.</p> <p>--keep-redundant-commits</p>
<p>Deprecated synonym for <b>--empty=keep</b>.</p>
<p>--strategy=&lt;strategy&gt;</p>
<p>Use the given merge strategy. Should only be used once. See the MERGE STRATEGIES section in <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1) for details.</p>
<p>-X&lt;option&gt;, --strategy-option=&lt;option&gt;</p>
<p>Pass the merge strategy-specific option through to the merge strategy. See <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1) for details.</p>
<p><b>--rerere-autoupdate</b>, <b>--no-rerere-autoupdate</b></p>
<p>After the rerere mechanism reuses a recorded resolution on the current conflict to update the files in the working tree, allow it to also update the index with the result of resolution. <b>--no-rerere-autoupdate</b> is a good way to double-check what <b><a href="/docs/linux/man/1-git-rerere/">git-rerere</a></b>(1) did and catch potential mismerges, before committing the result to the index with a separate <b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1).</p> <h2>SEQUENCER SUBCOMMANDS</h2>
<p>--continue</p>
<p>Continue the operation in progress using the information in <b>.git/sequencer</b>. Can be used to continue after resolving conflicts in a failed cherry-pick or revert.</p>
<p>--skip</p>
<p>Skip the current commit and continue with the rest of the sequence.</p>
<p>--quit</p>
<p>Forget about the current operation in progress. Can be used to clear the sequencer state after a failed cherry-pick or revert.</p>
<p>--abort</p>
<p>Cancel the operation and return to the pre-sequence state.</p> <h2>EXAMPLES</h2>
<p><b>git</b> <b>cherry-pick</b> <b>master</b></p>
<p>Apply the change introduced by the commit at the tip of the master branch and create a new commit with this change.</p>
<p><b>git</b> <b>cherry-pick</b> <b>..</b><b>master</b>, <b>git</b> <b>cherry-pick</b> <b>^HEAD</b> <b>master</b></p>
<p>Apply the changes introduced by all commits that are ancestors of master but not of HEAD to produce new commits.</p>
<p><b>git</b> <b>cherry-pick</b> <b>maint</b> <b>next</b> <b>^master</b>, <b>git</b> <b>cherry-pick</b> <b>maint</b> <b>master</b><b>..</b><b>next</b></p>
<p>Apply the changes introduced by all commits that are ancestors of maint or next, but not master or any of its ancestors. Note that the latter does not mean <b>maint</b> and everything between <b>master</b> and <b>next</b>; specifically, <b>maint</b> will not be used if it is included in <b>master</b>.</p>
<p><b>git</b> <b>cherry-pick</b> <b>master~4</b> <b>master~2</b></p>
<p>Apply the changes introduced by the fifth and third last commits pointed to by master and create 2 new commits with these changes.</p>
<p><b>git</b> <b>cherry-pick</b> <b>-n</b> <b>master~1</b> <b>next</b></p>
<p>Apply to the working tree and the index the changes introduced by the second last commit pointed to by master and by the last commit pointed to by next, but do not create any commit with these changes.</p>
<p><b>git</b> <b>cherry-pick</b> <b>--ff</b> <b>..</b><b>next</b></p>
<p>If history is linear and HEAD is an ancestor of next, update the working tree and advance the HEAD pointer to match next. Otherwise, apply the changes introduced by those commits that are in next but not HEAD to the current branch, creating a new commit for each new change.</p>
<p><b>git</b> <b>rev-list</b> <b>--reverse</b> <b>master</b> <b>--</b> <b>README</b> | <b>git</b> <b>cherry-pick</b> <b>-n</b> <b>--stdin</b></p>
<p>Apply the changes introduced by all commits on the master branch that touched README to the working tree and index, so the result can be inspected and made into a single new commit if suitable.</p>
<p>The following sequence attempts to backport a patch, bails out because the code the patch applies to has changed too much, and then tries again, this time exercising more care about matching up context lines.</p>
 <pre>$ git cherry-pick topic^             <b>(1)</b>
$ git diff                           <b>(2)</b>
$ git cherry-pick --abort            <b>(3)</b>
$ git cherry-pick -Xpatience topic^  <b>(4)</b></pre> 
<table> <tr> <td style="text-align: right;"><b>1.</b></td> <td>apply the change that would be shown by <b>git</b> <b>show</b> <b>topic^</b>. In this example, the patch does not apply cleanly, so information about the conflict is written to the index and working tree and no new commit results.</td> </tr> <tr> <td style="text-align: right;"><b>2.</b></td> <td>summarize changes to be reconciled</td> </tr> <tr> <td style="text-align: right;"><b>3.</b></td> <td>cancel the cherry-pick. In other words, return to the pre-cherry-pick state, preserving any local modifications you had in the working tree.</td> </tr> <tr> <td style="text-align: right;"><b>4.</b></td> <td>try to apply the change introduced by <b>topic^</b> again, spending extra time to avoid mistakes based on incorrectly matching context lines.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-revert/">git-revert</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
