---

title: "git-rebase(1)"
name: "git-rebase"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-rebase/"
description: "git-rebase – Reapply commits on top of another base tip"
---

<p>git-rebase – Reapply commits on top of another base tip</p> <h2>SYNOPSIS</h2>
<pre><code>git rebase [-i | --interactive] [&lt;options&gt;] [--exec &lt;cmd&gt;]
        [--onto &lt;newbase&gt; | --keep-base] [&lt;upstream&gt; [&lt;branch&gt;]]
git rebase [-i | --interactive] [&lt;options&gt;] [--exec &lt;cmd&gt;] [--onto &lt;newbase&gt;]
        --root [&lt;branch&gt;]
git rebase (--continue|--skip|--abort|--quit|--edit-todo|--show-current-patch)</code></pre><h2>DESCRIPTION</h2>
<p>Transplant a series of commits onto a different starting point. You can also use <b>git</b> <b>rebase</b> to reorder or combine commits: see INTERACTIVE MODE below for how to do that.</p>
<p>For example, imagine that you have been working on the <b>topic</b> branch in this history, and you want to &quot;catch up&quot; to the work done on the <b>master</b> branch.</p>
 <pre>          A---B---C topic
         /
    D---E---F---G master</pre> 
<p>You want to transplant the commits you made on <b>topic</b> since it diverged from <b>master</b> (i.e. A, B, and C), on top of the current <b>master</b>. You can do this by running <b>git</b> <b>rebase</b> <b>master</b> while the <b>topic</b> branch is checked out. If you want to rebase <b>topic</b> while on another branch, <b>git</b> <b>rebase</b> <b>master</b> <b>topic</b> is a shortcut for <b>git</b> <b>checkout</b> <b>topic</b> &amp;&amp; <b>git</b> <b>rebase</b> <b>master</b>.</p>
 <pre>                  A'--B'--C' topic
                 /
    D---E---F---G master</pre> 
<p>If there is a merge conflict during this process, <b>git</b> <b>rebase</b> will stop at the first problematic commit and leave conflict markers. If this happens, you can do one of these things:</p>

<p>1.Resolve the conflict. You can use <b>git</b> <b>diff</b> to find the markers (&lt;&lt;&lt;&lt;&lt;&lt;) and make edits to resolve the conflict. For each file you edit, you need to tell Git that the conflict has been resolved. You can mark the conflict as resolved with <b>git</b> <b>add</b> <i>&lt;filename&gt;</i>. After resolving all of the conflicts, you can continue the rebasing process with</p> <pre>git rebase --continue</pre> 
<p>2.Stop the <b>git</b> <b>rebase</b> and return your branch to its original state with</p> <pre>git rebase --abort</pre> 
<p>3.Skip the commit that caused the merge conflict with</p> <pre>git rebase --skip</pre> <p>If you don’t specify an <i>&lt;upstream&gt;</i> to rebase onto, the upstream configured in <b>branch.</b><i>&lt;name&gt;</i><b>.remote</b> and <b>branch.</b><i>&lt;name&gt;</i><b>.merge</b> options will be used (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for details) and the <b>--fork-point</b> option is assumed. If you are currently not on any branch or if the current branch does not have a configured upstream, the rebase will abort.</p>
<p>Here is a simplified description of what <b>git</b> <b>rebase</b> <i>&lt;upstream&gt;</i> does:</p>

<p>1.Make a list of all commits on your current branch since it branched off from <i>&lt;upstream&gt;</i> that do not have an equivalent commit in <i>&lt;upstream&gt;</i>.</p>

<p>2.Check out <i>&lt;upstream&gt;</i> with the equivalent of <b>git</b> <b>checkout</b> <b>--detach</b> <i>&lt;upstream&gt;</i>.</p>

<p>3.Replay the commits, one by one, in order. This is similar to running <b>git</b> <b>cherry-pick</b> <i>&lt;commit&gt;</i> for each commit. See REBASING MERGES for how merges are handled.</p>

<p>4.Update your branch to point to the final commit with the equivalent of <b>git</b> <b>checkout</b> <b>-B</b> <i>&lt;branch&gt;</i>.</p>

<p><br/>
<b>Note</b></p><p>When starting the rebase, <b>ORIG_HEAD</b> is set to point to the commit at the tip of the to-be-rebased branch. However, <b>ORIG_HEAD</b> is not guaranteed to still point to that commit at the end of the rebase if other commands that change <b>ORIG_HEAD</b> (like <b>git</b> <b>reset</b>) are used during the rebase. The previous branch tip, however, is accessible using the reflog of the current branch (i.e. <b>@</b>{1}, see <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7)).</p>
 <h2>TRANSPLANTING A TOPIC BRANCH WITH --ONTO</h2>
<p>Here is how you would transplant a topic branch based on one branch to another, to pretend that you forked the topic branch from the latter branch, using <b>rebase</b> <b>--onto</b>.</p>
<p>First let’s assume your <i>topic</i> is based on branch <i>next</i>. For example, a feature developed in <i>topic</i> depends on some functionality which is found in <i>next</i>.</p>
 <pre>    o---o---o---o---o  master
         \
          o---o---o---o---o  next
                           \
                            o---o---o  topic</pre> 
<p>We want to make <i>topic</i> forked from branch <i>master</i>; for example, because the functionality on which <i>topic</i> depends was merged into the more stable <i>master</i> branch. We want our tree to look like this:</p>
 <pre>    o---o---o---o---o  master
        |            \
        |             o'--o'--o'  topic
         \
          o---o---o---o---o  next</pre> 
<p>We can get this using the following command:</p>
 <pre>git rebase --onto master next topic</pre> <p>Another example of --onto option is to rebase part of a branch. If we have the following situation:</p>
 <pre>                            H---I---J topicB
                           /
                  E---F---G  topicA
                 /
    A---B---C---D  master</pre> 
<p>then the command</p>
 <pre>git rebase --onto master topicA topicB</pre> <p>would result in:</p>
 <pre>                 H'--I'--J'  topicB
                /
                | E---F---G  topicA
                |/
    A---B---C---D  master</pre> 
<p>This is useful when topicB does not depend on topicA.</p>
<p>A range of commits could also be removed with rebase. If we have the following situation:</p>
 <pre>    E---F---G---H---I---J  topicA</pre> 
<p>then the command</p>
 <pre>git rebase --onto topicA~5 topicA~3 topicA</pre> <p>would result in the removal of commits F and G:</p>
 <pre>    E---H'---I'---J'  topicA</pre> 
<p>This is useful if F and G were flawed in some way, or should not be part of topicA. Note that the argument to <b>--onto</b> and the <i>&lt;upstream&gt;</i> parameter can be any valid commit-ish.</p> <h2>MODE OPTIONS</h2>
<p>The options in this section cannot be used with any other option, including not with each other:</p>
<p>--continue</p>
<p>Restart the rebasing process after having resolved a merge conflict.</p>
<p>--skip</p>
<p>Restart the rebasing process by skipping the current patch.</p>
<p>--abort</p>
<p>Abort the rebase operation and reset HEAD to the original branch. If <i>&lt;branch&gt;</i> was provided when the rebase operation was started, then <b>HEAD</b> will be reset to <i>&lt;branch&gt;</i>. Otherwise <b>HEAD</b> will be reset to where it was when the rebase operation was started.</p>
<p>--quit</p>
<p>Abort the rebase operation but <b>HEAD</b> is not reset back to the original branch. The index and working tree are also left unchanged as a result. If a temporary stash entry was created using <b>--autostash</b>, it will be saved to the stash list.</p>
<p>--edit-todo</p>
<p>Edit the todo list during an interactive rebase.</p>
<p>--show-current-patch</p>
<p>Show the current patch in an interactive rebase or when rebase is stopped because of conflicts. This is the equivalent of <b>git</b> <b>show</b> <b>REBASE_HEAD</b>.</p> <h2>OPTIONS</h2>
<p>--onto &lt;newbase&gt;</p>
<p>Starting point at which to create the new commits. If the <b>--onto</b> option is not specified, the starting point is <i>&lt;upstream&gt;</i>. May be any valid commit, and not just an existing branch name.</p><p>As a special case, you may use &quot;A...B&quot; as a shortcut for the merge base of A and B if there is exactly one merge base. You can leave out at most one of A and B, in which case it defaults to HEAD.</p> <p>See TRANSPLANTING A TOPIC BRANCH WITH --ONTO above for examples.</p>
<p>--keep-base</p>
<p>Set the starting point at which to create the new commits to the merge base of <i>&lt;upstream&gt;</i> and <i>&lt;branch&gt;</i>. Running <b>git</b> <b>rebase</b> <b>--keep-base</b> <i>&lt;upstream&gt;</i> <i>&lt;branch&gt;</i> is equivalent to running <b>git</b> <b>rebase</b> <b>--reapply-cherry-picks</b> <b>--no-fork-point</b> <b>--onto</b> <i>&lt;upstream&gt;</i><b>...</b><i>&lt;branch&gt;</i> <i>&lt;upstream&gt;</i> <i>&lt;branch&gt;</i>.</p><p>This option is useful in the case where one is developing a feature on top of an upstream branch. While the feature is being worked on, the upstream branch may advance and it may not be the best idea to keep rebasing on top of the upstream but to keep the base commit as-is. As the base commit is unchanged this option implies <b>--reapply-cherry-picks</b> to avoid losing commits.</p>
<p>Although both this option and <b>--fork-point</b> find the merge base between <i>&lt;upstream&gt;</i> and <i>&lt;branch&gt;</i>, this option uses the merge base as the <i>starting point</i> on which new commits will be created, whereas <b>--fork-point</b> uses the merge base to determine the <i>set of commits</i> which will be rebased.</p>
<p>See also INCOMPATIBLE OPTIONS below.</p> <p>&lt;upstream&gt;</p>
<p>Upstream branch to compare against. May be any valid commit, not just an existing branch name. Defaults to the configured upstream for the current branch.</p>
<p>&lt;branch&gt;</p>
<p>Working branch; defaults to <b>HEAD</b>.</p>
<p>--apply</p>
<p>Use applying strategies to rebase (calling <b>git-am</b> internally). This option may become a no-op in the future once the merge backend handles everything the apply one does.</p><p>See also INCOMPATIBLE OPTIONS below.</p> <p>--empty=(drop|keep|stop)</p>
<p>How to handle commits that are not empty to start and are not clean cherry-picks of any upstream commit, but which become empty after rebasing (because they contain a subset of already upstream changes):</p><p><b>drop</b></p>
<p>The commit will be dropped. This is the default behavior.</p>
<p><b>keep</b></p>
<p>The commit will be kept. This option is implied when <b>--exec</b> is specified unless <b>-i</b>/<b>--interactive</b> is also specified.</p>
<p><b>stop</b>, <b>ask</b></p>
<p>The rebase will halt when the commit is applied, allowing you to choose whether to drop it, edit files more, or just commit the empty changes. This option is implied when <b>-i</b>/<b>--interactive</b> is specified. <b>ask</b> is a deprecated synonym of <b>stop</b>.</p>
<p>Note that commits which start empty are kept (unless <b>--no-keep-empty</b> is specified), and commits which are clean cherry-picks (as determined by <b>git</b> <b>log</b> <b>--cherry-mark</b> ...) are detected and dropped as a preliminary step (unless <b>--reapply-cherry-picks</b> or <b>--keep-base</b> is passed).</p>
<p>See also INCOMPATIBLE OPTIONS below.</p> <p>--no-keep-empty, --keep-empty</p>
<p>Do not keep commits that start empty before the rebase (i.e. that do not change anything from its parent) in the result. The default is to keep commits which start empty, since creating such commits requires passing the <b>--allow-empty</b> override flag to <b>git</b> <b>commit</b>, signifying that a user is very intentionally creating such a commit and thus wants to keep it.</p><p>Usage of this flag will probably be rare, since you can get rid of commits that start empty by just firing up an interactive rebase and removing the lines corresponding to the commits you don’t want. This flag exists as a convenient shortcut, such as for cases where external tools generate many empty commits and you want them all removed.</p>
<p>For commits which do not start empty but become empty after rebasing, see the <b>--empty</b> flag.</p>
<p>See also INCOMPATIBLE OPTIONS below.</p> <p>--reapply-cherry-picks, --no-reapply-cherry-picks</p>
<p>Reapply all clean cherry-picks of any upstream commit instead of preemptively dropping them. (If these commits then become empty after rebasing, because they contain a subset of already upstream changes, the behavior towards them is controlled by the <b>--empty</b> flag.)</p><p>In the absence of <b>--keep-base</b> (or if <b>--no-reapply-cherry-picks</b> is given), these commits will be automatically dropped. Because this necessitates reading all upstream commits, this can be expensive in repositories with a large number of upstream commits that need to be read. When using the <i>merge</i> backend, warnings will be issued for each dropped commit (unless <b>--quiet</b> is given). Advice will also be issued unless <b>advice.skippedCherryPicks</b> is set to false (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>
<p><b>--reapply-cherry-picks</b> allows rebase to forgo reading all upstream commits, potentially improving performance.</p>
<p>See also INCOMPATIBLE OPTIONS below.</p> <p>--allow-empty-message</p>
<p>No-op. Rebasing commits with an empty message used to fail and this option would override that behavior, allowing commits with empty messages to be rebased. Now commits with an empty message do not cause rebasing to halt.</p><p>See also INCOMPATIBLE OPTIONS below.</p> <p>-m, --merge</p>
<p>Using merging strategies to rebase (default).</p><p>Note that a rebase merge works by replaying each commit from the working branch on top of the <i>&lt;upstream&gt;</i> branch. Because of this, when a merge conflict happens, the side reported as <i>ours</i> is the so-far rebased series, starting with <i>&lt;upstream&gt;</i>, and <i>theirs</i> is the working branch. In other words, the sides are swapped.</p>
<p>See also INCOMPATIBLE OPTIONS below.</p> <p>-s &lt;strategy&gt;, --strategy=&lt;strategy&gt;</p>
<p>Use the given merge strategy, instead of the default <b>ort</b>. This implies <b>--merge</b>.</p><p>Because <b>git</b> <b>rebase</b> replays each commit from the working branch on top of the <i>&lt;upstream&gt;</i> branch using the given strategy, using the <b>ours</b> strategy simply empties all patches from the <i>&lt;branch&gt;</i>, which makes little sense.</p>
<p>See also INCOMPATIBLE OPTIONS below.</p> <p>-X &lt;strategy-option&gt;, --strategy-option=&lt;strategy-option&gt;</p>
<p>Pass the &lt;strategy-option&gt; through to the merge strategy. This implies <b>--merge</b> and, if no strategy has been specified, <b>-s</b> <b>ort</b>. Note the reversal of <i>ours</i> and <i>theirs</i> as noted above for the <b>-m</b> option.</p><p>See also INCOMPATIBLE OPTIONS below.</p> <p><b>--rerere-autoupdate</b>, <b>--no-rerere-autoupdate</b></p>
<p>After the rerere mechanism reuses a recorded resolution on the current conflict to update the files in the working tree, allow it to also update the index with the result of resolution. <b>--no-rerere-autoupdate</b> is a good way to double-check what <b><a href="/docs/linux/man/1-git-rerere/">git-rerere</a></b>(1) did and catch potential mismerges, before committing the result to the index with a separate <b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1).</p>
<p>-S[&lt;keyid&gt;], --gpg-sign[=&lt;keyid&gt;], --no-gpg-sign</p>
<p>GPG-sign commits. The <b>keyid</b> argument is optional and defaults to the committer identity; if specified, it must be stuck to the option without a space. <b>--no-gpg-sign</b> is useful to countermand both <b>commit.gpgSign</b> configuration variable, and earlier <b>--gpg-sign</b>.</p>
<p>-q, --quiet</p>
<p>Be quiet. Implies <b>--no-stat</b>.</p>
<p>-v, --verbose</p>
<p>Be verbose. Implies <b>--stat</b>.</p>
<p>--stat</p>
<p>Show a diffstat of what changed upstream since the last rebase. The diffstat is also controlled by the configuration option rebase.stat.</p>
<p>-n, --no-stat</p>
<p>Do not show a diffstat as part of the rebase process.</p>
<p>--no-verify</p>
<p>This option bypasses the pre-rebase hook. See also <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5).</p>
<p>--verify</p>
<p>Allows the pre-rebase hook to run, which is the default. This option can be used to override <b>--no-verify</b>. See also <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5).</p>
<p>-C&lt;n&gt;</p>
<p>Ensure at least <i>&lt;n&gt;</i> lines of surrounding context match before and after each change. When fewer lines of surrounding context exist they all must match. By default no context is ever ignored. Implies <b>--apply</b>.</p><p>See also INCOMPATIBLE OPTIONS below.</p> <p>--no-ff, --force-rebase, -f</p>
<p>Individually replay all rebased commits instead of fast-forwarding over the unchanged ones. This ensures that the entire history of the rebased branch is composed of new commits.</p><p>You may find this helpful after reverting a topic branch merge, as this option recreates the topic branch with fresh commits so it can be remerged successfully without needing to &quot;revert the reversion&quot; (see the <b>revert-a-faulty-merge How-To</b>[1] for details).</p> <p>--fork-point, --no-fork-point</p>
<p>Use reflog to find a better common ancestor between <i>&lt;upstream&gt;</i> and <i>&lt;branch&gt;</i> when calculating which commits have been introduced by <i>&lt;branch&gt;</i>.</p><p>When <b>--fork-point</b> is active, <i>fork_point</i> will be used instead of <i>&lt;upstream&gt;</i> to calculate the set of commits to rebase, where <i>fork_point</i> is the result of <b>git</b> <b>merge-base</b> <b>--fork-point</b> <i>&lt;upstream&gt;</i> <i>&lt;branch&gt;</i> command (see <b><a href="/docs/linux/man/1-git-merge-base/">git-merge-base</a></b>(1)). If <i>fork_point</i> ends up being empty, the <i>&lt;upstream&gt;</i> will be used as a fallback.</p>
<p>If <i>&lt;upstream&gt;</i> or <b>--keep-base</b> is given on the command line, then the default is <b>--no-fork-point</b>, otherwise the default is <b>--fork-point</b>. See also <b>rebase.forkpoint</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p>If your branch was based on <i>&lt;upstream&gt;</i> but <i>&lt;upstream&gt;</i> was rewound and your branch contains commits which were dropped, this option can be used with <b>--keep-base</b> in order to drop those commits from your branch.</p>
<p>See also INCOMPATIBLE OPTIONS below.</p> <p>--ignore-whitespace</p>
<p>Ignore whitespace differences when trying to reconcile differences. Currently, each backend implements an approximation of this behavior:</p><p>apply backend</p>
<p>When applying a patch, ignore changes in whitespace in context lines. Unfortunately, this means that if the &quot;old&quot; lines being replaced by the patch differ only in whitespace from the existing file, you will get a merge conflict instead of a successful patch application.</p>
<p>merge backend</p>
<p>Treat lines with only whitespace changes as unchanged when merging. Unfortunately, this means that any patch hunks that were intended to modify whitespace and nothing else will be dropped, even if the other side had no changes that conflicted.</p> <p>--whitespace=&lt;option&gt;</p>
<p>This flag is passed to the <b>git</b> <b>apply</b> program (see <b><a href="/docs/linux/man/1-git-apply/">git-apply</a></b>(1)) that applies the patch. Implies <b>--apply</b>.</p><p>See also INCOMPATIBLE OPTIONS below.</p> <p>--committer-date-is-author-date</p>
<p>Instead of using the current time as the committer date, use the author date of the commit being rebased as the committer date. This option implies <b>--force-rebase</b>.</p>
<p><br/>
<b>Warning</b>
<br/>
The history walking machinery assumes that commits have non-decreasing commit timestamps. You should consider if you really need to use this option. Then you should only use this option to override the committer date when rebasing commits on top of a base which commit is older (in terms of the commit date) than the oldest commit you are applying (in terms of the author date).</p> <p>--ignore-date, --reset-author-date</p>
<p>Instead of using the author date of the original commit, use the current time as the author date of the rebased commit. This option implies <b>--force-rebase</b>.</p><p>See also INCOMPATIBLE OPTIONS below.</p> <p>--signoff</p>
<p>Add a <b>Signed-off-by</b> trailer to all the rebased commits. Note that if <b>--interactive</b> is given then only commits marked to be picked, edited or reworded will have the trailer added.</p><p>See also INCOMPATIBLE OPTIONS below.</p> <p>--trailer=&lt;trailer&gt;</p>
<p>Append the given trailer to every rebased commit message, processed via <b><a href="/docs/linux/man/1-git-interpret-trailers/">git-interpret-trailers</a></b>(1). This option implies <b>--force-rebase</b>.</p><p>See also INCOMPATIBLE OPTIONS below.</p> <p>-i, --interactive</p>
<p>Make a list of the commits which are about to be rebased. Let the user edit that list before rebasing. This mode can also be used to split commits (see SPLITTING COMMITS below).</p><p>The commit list format can be changed by setting the configuration option rebase.instructionFormat. A customized instruction format will automatically have the commit hash prepended to the format.</p>
<p>See also INCOMPATIBLE OPTIONS below.</p> <p>-r, --rebase-merges[=(rebase-cousins|no-rebase-cousins)], --no-rebase-merges</p>
<p>By default, a rebase will simply drop merge commits from the todo list, and put the rebased commits into a single, linear branch. With <b>--rebase-merges</b>, the rebase will instead try to preserve the branching structure within the commits that are to be rebased, by recreating the merge commits. Any resolved merge conflicts or manual amendments in these merge commits will have to be resolved/re-applied manually. <b>--no-rebase-merges</b> can be used to countermand both the <b>rebase.rebaseMerges</b> config option and a previous <b>--rebase-merges</b>.</p><p>When rebasing merges, there are two modes: <b>rebase-cousins</b> and <b>no-rebase-cousins</b>. If the mode is not specified, it defaults to <b>no-rebase-cousins</b>. In <b>no-rebase-cousins</b> mode, commits which do not have <i>&lt;upstream&gt;</i> as direct ancestor will keep their original branch point, i.e. commits that would be excluded by <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1)'s <b>--ancestry-path</b> option will keep their original ancestry by default. In <b>rebase-cousins</b> mode, such commits are instead rebased onto <i>&lt;upstream&gt;</i> (or <i>&lt;onto&gt;</i>, if specified).</p>
<p>It is currently only possible to recreate the merge commits using the <b>ort</b> merge strategy; different merge strategies can be used only via explicit <b>exec</b> <b>git</b> <b>merge</b> <b>-s</b> <i>&lt;strategy&gt;</i> [...] commands.</p>
<p>See also REBASING MERGES and INCOMPATIBLE OPTIONS below.</p> <p>-x &lt;cmd&gt;, --exec &lt;cmd&gt;</p>
<p>Append &quot;exec &lt;cmd&gt;&quot; after each line creating a commit in the final history. <i>&lt;cmd&gt;</i> will be interpreted as one or more shell commands. Any command that fails will interrupt the rebase, with exit code 1.</p><p>You may execute several commands by either using one instance of <b>--exec</b> with several commands:</p>
 <pre>git rebase -i --exec &quot;cmd1 &amp;&amp; cmd2 &amp;&amp; ...&quot;</pre> <p>or by giving more than one <b>--exec</b>:</p>
 <pre>git rebase -i --exec &quot;cmd1&quot; --exec &quot;cmd2&quot; --exec ...</pre> <p>If <b>--autosquash</b> is used, <b>exec</b> lines will not be appended for the intermediate commits, and will only appear at the end of each squash/fixup series.</p>
<p>This uses the <b>--interactive</b> machinery internally, but it can be run without an explicit <b>--interactive</b>.</p>
<p>See also INCOMPATIBLE OPTIONS below.</p> <p>--root</p>
<p>Rebase all commits reachable from <i>&lt;branch&gt;</i>, instead of limiting them with an <i>&lt;upstream&gt;</i>. This allows you to rebase the root commit(s) on a branch.</p><p>See also INCOMPATIBLE OPTIONS below.</p> <p>--autosquash, --no-autosquash</p>
<p>Automatically squash commits with specially formatted messages into previous commits being rebased. If a commit message starts with &quot;squash! &quot;, &quot;fixup! &quot; or &quot;amend! &quot;, the remainder of the title is taken as a commit specifier, which matches a previous commit if it matches the title or the hash of that commit. If no commit matches fully, matches of the specifier with the start of commit titles are considered.</p><p>In the rebase todo list, the actions of squash, fixup and amend commits are changed from <b>pick</b> to <b>squash</b>, <b>fixup</b> or <b>fixup</b> <b>-C</b>, respectively, and they are moved right after the commit they modify. The <b>--interactive</b> option can be used to review and edit the todo list before proceeding.</p>
<p>The recommended way to create commits with squash markers is by using the <b>--squash</b>, <b>--fixup</b>, <b>--fixup=amend:</b> or <b>--fixup=reword:</b> options of <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1), which take the target commit as an argument and automatically fill in the title of the new commit from that.</p>
<p>Setting configuration variable <b>rebase.autoSquash</b> to true enables auto-squashing by default for interactive rebase. The <b>--no-autosquash</b> option can be used to override that setting.</p>
<p>See also INCOMPATIBLE OPTIONS below.</p> <p>--autostash, --no-autostash</p>
<p>Automatically create a temporary stash entry before the operation begins, and apply it after the operation ends. This means that you can run rebase on a dirty worktree. However, use with care: the final stash application after a successful rebase might result in non-trivial conflicts.</p>
<p>--reschedule-failed-exec, --no-reschedule-failed-exec</p>
<p>Automatically reschedule <b>exec</b> commands that failed. This only makes sense in interactive mode (or when an <b>--exec</b> option was provided).</p><p>This option applies once a rebase is started. It is preserved for the whole rebase based on, in order, the command line option provided to the initial <b>git</b> <b>rebase</b>, the <b>rebase.rescheduleFailedExec</b> configuration (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) or &quot;CONFIGURATION&quot; below), or it defaults to false.</p>
<p>Recording this option for the whole rebase is a convenience feature. Otherwise an explicit <b>--no-reschedule-failed-exec</b> at the start would be overridden by the presence of a <b>rebase.rescheduleFailedExec=true</b> configuration when <b>git</b> <b>rebase</b> <b>--continue</b> is invoked. Currently, you cannot pass <b>--</b>[<b>no-</b>]<b>reschedule-failed-exec</b> to <b>git</b> <b>rebase</b> <b>--continue</b>.</p> <p>--update-refs, --no-update-refs</p>
<p>Automatically force-update any branches that point to commits that are being rebased. Any branches that are checked out in a worktree are not updated in this way.</p><p>If the configuration variable <b>rebase.updateRefs</b> is set, then this option can be used to override and disable this setting.</p>
<p>See also INCOMPATIBLE OPTIONS below.</p> <h2>INCOMPATIBLE OPTIONS</h2>
<p>The following options:</p>

<p>•--apply</p>

<p>•--whitespace</p>

<p>•-C</p>
<p>are incompatible with the following options:</p>

<p>•--merge</p>

<p>•--strategy</p>

<p>•--strategy-option</p>

<p>•--autosquash</p>

<p>•--rebase-merges</p>

<p>•--interactive</p>

<p>•--exec</p>

<p>•--no-keep-empty</p>

<p>•--empty=</p>

<p>•--[no-]reapply-cherry-picks when used without --keep-base</p>

<p>•--update-refs</p>

<p>•--root when used without --onto</p>

<p>•--trailer</p>
<p>In addition, the following pairs of options are incompatible:</p>

<p>•--keep-base and --onto</p>

<p>•--keep-base and --root</p>

<p>•--fork-point and --root</p> <h2>BEHAVIORAL DIFFERENCES</h2>
<p><b>git</b> <b>rebase</b> has two primary backends: <i>apply</i> and <i>merge</i>. (The <i>apply</i> backend used to be known as the <i>am</i> backend, but the name led to confusion as it looks like a verb instead of a noun. Also, the <i>merge</i> backend used to be known as the interactive backend, but it is now used for non-interactive cases as well. Both were renamed based on lower-level functionality that underpinned each.) There are some subtle differences in how these two backends behave:</p> <h3>Empty commits</h3>
<p>The <i>apply</i> backend unfortunately drops intentionally empty commits, i.e. commits that started empty, though these are rare in practice. It also drops commits that become empty and has no option for controlling this behavior.</p>
<p>The <i>merge</i> backend keeps intentionally empty commits by default (though with <b>-i</b> they are marked as empty in the todo list editor, or they can be dropped automatically with <b>--no-keep-empty</b>).</p>
<p>Similar to the apply backend, by default the merge backend drops commits that become empty unless <b>-i</b>/<b>--interactive</b> is specified (in which case it stops and asks the user what to do). The merge backend also has an <b>--empty=</b>(<b>drop</b>|<b>keep</b>|<b>stop</b>) option for changing the behavior of handling commits that become empty.</p> <h3>Directory rename detection</h3>
<p>Due to the lack of accurate tree information (arising from constructing fake ancestors with the limited information available in patches), directory rename detection is disabled in the <i>apply</i> backend. Disabled directory rename detection means that if one side of history renames a directory and the other adds new files to the old directory, then the new files will be left behind in the old directory without any warning at the time of rebasing that you may want to move these files into the new directory.</p>
<p>Directory rename detection works with the <i>merge</i> backend to provide you warnings in such cases.</p> <h3>Context</h3>
<p>The <i>apply</i> backend works by creating a sequence of patches (by calling <b>format-patch</b> internally), and then applying the patches in sequence (calling <b>am</b> internally). Patches are composed of multiple hunks, each with line numbers, a context region, and the actual changes. The line numbers have to be taken with some offset, since the other side will likely have inserted or deleted lines earlier in the file. The context region is meant to help find how to adjust the line numbers in order to apply the changes to the right lines. However, if multiple areas of the code have the same surrounding lines of context, the wrong one can be picked. There are real-world cases where this has caused commits to be reapplied incorrectly with no conflicts reported. Setting <b>diff.context</b> to a larger value may prevent such types of problems, but increases the chance of spurious conflicts (since it will require more lines of matching context to apply).</p>
<p>The <i>merge</i> backend works with a full copy of each relevant file, insulating it from these types of problems.</p> <h3>Labelling of conflicts markers</h3>
<p>When there are content conflicts, the merge machinery tries to annotate each side’s conflict markers with the commits where the content came from. Since the <i>apply</i> backend drops the original information about the rebased commits and their parents (and instead generates new fake commits based off limited information in the generated patches), those commits cannot be identified; instead it has to fall back to a commit summary. Also, when <b>merge.conflictStyle</b> is set to <b>diff3</b> or <b>zdiff3</b>, the <i>apply</i> backend will use &quot;constructed merge base&quot; to label the content from the merge base, and thus provide no information about the merge base commit whatsoever.</p>
<p>The <i>merge</i> backend works with the full commits on both sides of history and thus has no such limitations.</p> <h3>Hooks</h3>
<p>The <i>apply</i> backend has not traditionally called the post-commit hook, while the <i>merge</i> backend has. Both have called the post-checkout hook, though the <i>merge</i> backend has squelched its output. Further, both backends only call the post-checkout hook with the starting point commit of the rebase, not the intermediate commits nor the final commit. In each case, the calling of these hooks was by accident of implementation rather than by design (both backends were originally implemented as shell scripts and happened to invoke other commands like <b>git</b> <b>checkout</b> or <b>git</b> <b>commit</b> that would call the hooks). Both backends should have the same behavior, though it is not entirely clear which, if any, is correct. We will likely make rebase stop calling either of these hooks in the future.</p> <h3>Interruptability</h3>
<p>The <i>apply</i> backend has safety problems with an ill-timed interrupt; if the user presses Ctrl-C at the wrong time to try to abort the rebase, the rebase can enter a state where it cannot be aborted with a subsequent <b>git</b> <b>rebase</b> <b>--abort</b>. The <i>merge</i> backend does not appear to suffer from the same shortcoming. (See <b>https://lore.kernel.org/git/20200207132152.GC2868@szeder.dev/</b> for details.)</p> <h3>Commit Rewording</h3>
<p>When a conflict occurs while rebasing, rebase stops and asks the user to resolve. Since the user may need to make notable changes while resolving conflicts, after conflicts are resolved and the user has run <b>git</b> <b>rebase</b> <b>--continue</b>, the rebase should open an editor and ask the user to update the commit message. The <i>merge</i> backend does this, while the <i>apply</i> backend blindly applies the original commit message.</p> <h3>Miscellaneous differences</h3>
<p>There are a few more behavioral differences that most folks would probably consider inconsequential but which are mentioned for completeness:</p>

<p>•Reflog: The two backends will use different wording when describing the changes made in the reflog, though both will make use of the word &quot;rebase&quot;.</p>

<p>•Progress, informational, and error messages: The two backends provide slightly different progress and informational messages. Also, the apply backend writes error messages (such as &quot;Your files would be overwritten...&quot;) to stdout, while the merge backend writes them to stderr.</p>

<p>•State directories: The two backends keep their state in different directories under <b>.git/</b></p> <h2>MERGE STRATEGIES</h2>
<p>The merge mechanism (<b>git</b> <b>merge</b> and <b>git</b> <b>pull</b> commands) allows the backend <i>merge strategies</i> to be chosen with <b>-s</b> option. Some strategies can also take their own options, which can be passed by giving <b>-X</b><i>&lt;option&gt;</i> arguments to <b>git</b> <b>merge</b> and/or <b>git</b> <b>pull</b>.</p>
<p><b>ort</b></p>
<p>This is the default merge strategy when pulling or merging one branch. This strategy can only resolve two heads using a 3-way merge algorithm. When there is more than one common ancestor that can be used for 3-way merge, it creates a merged tree of the common ancestors and uses that as the reference tree for the 3-way merge. This has been reported to result in fewer merge conflicts without causing mismerges by tests done on actual merge commits taken from Linux 2.6 kernel development history. Additionally this strategy can detect and handle merges involving renames. It does not make use of detected copies. The name for this algorithm is an acronym (&quot;Ostensibly Recursive’s Twin&quot;) and came from the fact that it was written as a replacement for the previous default algorithm, <b>recursive</b>.</p><p>In the case where the path is a submodule, if the submodule commit used on one side of the merge is a descendant of the submodule commit used on the other side of the merge, Git attempts to fast-forward to the descendant. Otherwise, Git will treat this case as a conflict, suggesting as a resolution a submodule commit that is descendant of the conflicting ones, if one exists.</p>
<p>The <b>ort</b> strategy can take the following options:</p>
<p><b>ours</b></p>
<p>This option forces conflicting hunks to be auto-resolved cleanly by favoring <i>our</i> version. Changes from the other tree that do not conflict with our side are reflected in the merge result. For a binary file, the entire contents are taken from our side.</p><p>This should not be confused with the <b>ours</b> merge strategy, which does not even look at what the other tree contains at all. It discards everything the other tree did, declaring <i>our</i> history contains all that happened in it.</p> <p><b>theirs</b></p>
<p>This is the opposite of <b>ours</b>; note that, unlike <b>ours</b>, there is no <b>theirs</b> merge strategy to confuse this merge option with.</p>
<p><b>ignore-space-change</b>, <b>ignore-all-space</b>, <b>ignore-space-at-eol</b>, <b>ignore-cr-at-eol</b></p>
<p>Treats lines with the indicated type of whitespace change as unchanged for the sake of a three-way merge. Whitespace changes mixed with other changes to a line are not ignored. See also <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) <b>-b</b>, <b>-w</b>, <b>--ignore-space-at-eol</b>, and <b>--ignore-cr-at-eol</b>.</p>
<p>•If <i>their</i> version only introduces whitespace changes to a line, <i>our</i> version is used;</p>

<p>•If <i>our</i> version introduces whitespace changes but <i>their</i> version includes a substantial change, <i>their</i> version is used;</p>

<p>•Otherwise, the merge proceeds in the usual way.</p> <p><b>renormalize</b></p>
<p>This runs a virtual check-out and check-in of all three stages of any file which needs a three-way merge. This option is meant to be used when merging branches with different clean filters or end-of-line normalization rules. See &quot;Merging branches with differing checkin/checkout attributes&quot; in <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) for details.</p>
<p><b>no-renormalize</b></p>
<p>Disables the <b>renormalize</b> option. This overrides the <b>merge.renormalize</b> configuration variable.</p>
<p><b>find-renames</b>[<b>=</b><i>&lt;n&gt;</i>]</p>
<p>Turn on rename detection, optionally setting the similarity threshold. This is the default. This overrides the <b>merge.renames</b> configuration variable. See also <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) <b>--find-renames</b>.</p>
<p><b>rename-threshold=</b><i>&lt;n&gt;</i></p>
<p>Deprecated synonym for <b>find-renames=</b><i>&lt;n&gt;</i>.</p>
<p><b>no-renames</b></p>
<p>Turn off rename detection. This overrides the <b>merge.renames</b> configuration variable. See also <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) <b>--no-renames</b>.</p>
<p><b>histogram</b></p>
<p>Deprecated synonym for <b>diff-algorithm=histogram</b>.</p>
<p><b>patience</b></p>
<p>Deprecated synonym for <b>diff-algorithm=patience</b>.</p>
<p><b>diff-algorithm=</b>(<b>histogram</b>|<b>minimal</b>|<b>myers</b>|<b>patience</b>)</p>
<p>Use a different diff algorithm while merging, which can help avoid mismerges that occur due to unimportant matching lines (such as braces from distinct functions). See also <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) <b>--diff-algorithm</b>. Note that <b>ort</b> defaults to <b>diff-algorithm=histogram</b>, while regular diffs currently default to the <b>diff.algorithm</b> config setting.</p>
<p><b>subtree</b>[<b>=</b><i>&lt;path&gt;</i>]</p>
<p>This option is a more advanced form of <i>subtree</i> strategy, where the strategy makes a guess on how two trees must be shifted to match with each other when merging. Instead, the specified path is prefixed (or stripped from the beginning) to make the shape of two trees to match.</p> <p><b>recursive</b></p>
<p>This is now a synonym for <b>ort</b>. It was an alternative implementation until v2.49.0, but was redirected to mean <b>ort</b> in v2.50.0. The previous recursive strategy was the default strategy for resolving two heads from Git v0.99.9k until v2.33.0.</p>
<p><b>resolve</b></p>
<p>This can only resolve two heads (i.e. the current branch and another branch you pulled from) using a 3-way merge algorithm. It tries to carefully detect criss-cross merge ambiguities. It does not handle renames.</p>
<p><b>octopus</b></p>
<p>This resolves cases with more than two heads, but refuses to do a complex merge that needs manual resolution. It is primarily meant to be used for bundling topic branch heads together. This is the default merge strategy when pulling or merging more than one branch.</p>
<p><b>ours</b></p>
<p>This resolves any number of heads, but the resulting tree of the merge is always that of the current branch head, effectively ignoring all changes from all other branches. It is meant to be used to supersede old development history of side branches. Note that this is different from the <b>-Xours</b> option to the <b>ort</b> merge strategy.</p>
<p><b>subtree</b></p>
<p>This is a modified <b>ort</b> strategy. When merging trees A and B, if B corresponds to a subtree of A, B is first adjusted to match the tree structure of A, instead of reading the trees at the same level. This adjustment is also done to the common ancestor tree.</p>
<p>With the strategies that use 3-way merge (including the default, <b>ort</b>), if a change is made on both branches, but later reverted on one of the branches, that change will be present in the merged result; some people find this behavior confusing. It occurs because only the heads and the merge base are considered when performing a merge, not the individual commits. The merge algorithm therefore considers the reverted change as no change at all, and substitutes the changed version instead.</p> <h2>NOTES</h2>
<p>You should understand the implications of using <b>git</b> <b>rebase</b> on a repository that you share. See also RECOVERING FROM UPSTREAM REBASE below.</p>
<p>When the rebase is run, it will first execute a <b>pre-rebase</b> hook if one exists. You can use this hook to do sanity checks and reject the rebase if it isn’t appropriate. Please see the template <b>pre-rebase</b> hook script for an example.</p>
<p>Upon completion, <i>&lt;branch&gt;</i> will be the current branch.</p> <h2>INTERACTIVE MODE</h2>
<p>Rebasing interactively means that you have a chance to edit the commits which are rebased. You can reorder the commits, and you can remove them (weeding out bad or otherwise unwanted patches).</p>
<p>The interactive mode is meant for this type of workflow:</p>

<p>1.have a wonderful idea</p>

<p>2.hack on the code</p>

<p>3.prepare a series for submission</p>

<p>4.submit</p>
<p>where point 2. consists of several instances of</p>
<p>a) regular use</p>

<p>1.finish something worthy of a commit</p>

<p>2.commit</p>
<p>b) independent fixup</p>

<p>1.realize that something does not work</p>

<p>2.fix that</p>

<p>3.commit it</p>
<p>Sometimes the thing fixed in b.2. cannot be amended to the not-quite perfect commit it fixes, because that commit is buried deeply in a patch series. That is exactly what interactive rebase is for: use it after plenty of &quot;a&quot;s and &quot;b&quot;s, by rearranging and editing commits, and squashing multiple commits into one.</p>
<p>Start it with the last commit you want to retain as-is:</p>
 <pre>git rebase -i &lt;after-this-commit&gt;</pre> <p>An editor will be fired up with all the commits in your current branch (ignoring merge commits), which come after the given commit. You can reorder the commits in this list to your heart’s content, and you can remove them. The list looks more or less like this:</p>
 <pre>pick deadbee The oneline of this commit
pick fa1afe1 The oneline of the next commit
...</pre> 
<p>The oneline descriptions are purely for your pleasure; <i>git rebase</i> will not look at them but at the commit names (&quot;deadbee&quot; and &quot;fa1afe1&quot; in this example), so do not delete or edit the names.</p>
<p>By replacing the command &quot;pick&quot; with the command &quot;edit&quot;, you can tell <b>git</b> <b>rebase</b> to stop after applying that commit, so that you can edit the files and/or the commit message, amend the commit, and continue rebasing.</p>
<p>To interrupt the rebase (just like an &quot;edit&quot; command would do, but without cherry-picking any commit first), use the &quot;break&quot; command.</p>
<p>If you just want to edit the commit message for a commit, replace the command &quot;pick&quot; with the command &quot;reword&quot;.</p>
<p>To drop a commit, replace the command &quot;pick&quot; with &quot;drop&quot;, or just delete the matching line.</p>
<p>If you want to fold two or more commits into one, replace the command &quot;pick&quot; for the second and subsequent commits with &quot;squash&quot; or &quot;fixup&quot;. If the commits had different authors, the folded commit will be attributed to the author of the first commit. The suggested commit message for the folded commit is the concatenation of the first commit’s message with those identified by &quot;squash&quot; commands, omitting the messages of commits identified by &quot;fixup&quot; commands, unless &quot;fixup -c&quot; is used. In that case the suggested commit message is only the message of the &quot;fixup -c&quot; commit, and an editor is opened allowing you to edit the message. The contents (patch) of the &quot;fixup -c&quot; commit are still incorporated into the folded commit. If there is more than one &quot;fixup -c&quot; commit, the message from the final one is used. You can also use &quot;fixup -C&quot; to get the same behavior as &quot;fixup -c&quot; except without opening an editor.</p>
<p><b>git</b> <b>rebase</b> will stop when &quot;pick&quot; has been replaced with &quot;edit&quot; or when a command fails due to merge errors. When you are done editing and/or resolving conflicts you can continue with <b>git</b> <b>rebase</b> <b>--continue</b>.</p>
<p>For example, if you want to reorder the last 5 commits, such that what was <b>HEAD~4</b> becomes the new <b>HEAD</b>. To achieve that, you would call <b>git</b> <b>rebase</b> like this:</p>
 <pre>$ git rebase -i HEAD~5</pre> 
<p>And move the first patch to the end of the list.</p>
<p>You might want to recreate merge commits, e.g. if you have a history like this:</p>
 <pre>           X
            \
         A---M---B
        /
---o---O---P---Q</pre> 
<p>Suppose you want to rebase the side branch starting at &quot;A&quot; to &quot;Q&quot;. Make sure that the current <b>HEAD</b> is &quot;B&quot;, and call</p>
 <pre>$ git rebase -i -r --onto Q O</pre> 
<p>Reordering and editing commits usually creates untested intermediate steps. You may want to check that your history editing did not break anything by running a test, or at least recompiling at intermediate points in history by using the &quot;exec&quot; command (shortcut &quot;x&quot;). You may do so by creating a todo list like this one:</p>
 <pre>pick deadbee Implement feature XXX
fixup f1a5c00 Fix to feature XXX
exec make
pick c0ffeee The oneline of the next commit
edit deadbab The oneline of the commit after
exec cd subdir; make test
...</pre> 
<p>The interactive rebase will stop when a command fails (i.e. exits with non-0 status) to give you an opportunity to fix the problem. You can continue with <b>git</b> <b>rebase</b> <b>--continue</b>.</p>
<p>The &quot;exec&quot; command launches the command in a shell (the default one, usually /bin/sh), so you can use shell features (like &quot;cd&quot;, &quot;&gt;&quot;, &quot;;&quot; ...). The command is run from the root of the working tree.</p>
 <pre>$ git rebase -i --exec &quot;make test&quot;</pre> 
<p>This command lets you check that intermediate commits are compilable. The todo list becomes like that:</p>
 <pre>pick 5928aea one
exec make test
pick 04d0fda two
exec make test
pick ba46169 three
exec make test
pick f4593f9 four
exec make test</pre>  <h2>SPLITTING COMMITS</h2>
<p>In interactive mode, you can mark commits with the action &quot;edit&quot;. However, this does not necessarily mean that <b>git</b> <b>rebase</b> expects the result of this edit to be exactly one commit. Indeed, you can undo the commit, or you can add other commits. This can be used to split a commit into two:</p>

<p>•Start an interactive rebase with <b>git</b> <b>rebase</b> <b>-i</b> <i>&lt;commit&gt;</i><b>^</b>, where <i>&lt;commit&gt;</i> is the commit you want to split. In fact, any commit range will do, as long as it contains that commit.</p>

<p>•Mark the commit you want to split with the action &quot;edit&quot;.</p>

<p>•When it comes to editing that commit, execute <b>git</b> <b>reset</b> <b>HEAD^</b>. The effect is that the <b>HEAD</b> is rewound by one, and the index follows suit. However, the working tree stays the same.</p>

<p>•Now add the changes to the index that you want to have in the first commit. You can use <b>git</b> <b>add</b> (possibly interactively) or <b>git</b> <b>gui</b> (or both) to do that.</p>

<p>•Commit the now-current index with whatever commit message is appropriate now.</p>

<p>•Repeat the last two steps until your working tree is clean.</p>

<p>•Continue the rebase with <b>git</b> <b>rebase</b> <b>--continue</b>.</p>
<p>If you are not absolutely sure that the intermediate revisions are consistent (they compile, pass the testsuite, etc.) you should use <b>git</b> <b>stash</b> to stash away the not-yet-committed changes after each commit, test, and amend the commit if fixes are necessary.</p> <h2>RECOVERING FROM UPSTREAM REBASE</h2>
<p>Rebasing (or any other form of rewriting) a branch that others have based work on is a bad idea: anyone downstream of it is forced to manually fix their history. This section explains how to do the fix from the downstream’s point of view. The real fix, however, would be to avoid rebasing the upstream in the first place.</p>
<p>To illustrate, suppose you are in a situation where someone develops a <i>subsystem</i> branch, and you are working on a <i>topic</i> that is dependent on this <i>subsystem</i>. You might end up with a history like the following:</p>
 <pre>    o---o---o---o---o---o---o---o  master
         \
          o---o---o---o---o  subsystem
                           \
                            *---*---*  topic</pre> 
<p>If <i>subsystem</i> is rebased against <i>master</i>, the following happens:</p>
 <pre>    o---o---o---o---o---o---o---o  master
         \                       \
          o---o---o---o---o       o'--o'--o'--o'--o'  subsystem
                           \
                            *---*---*  topic</pre> 
<p>If you now continue development as usual, and eventually merge <i>topic</i> to <i>subsystem</i>, the commits from <i>subsystem</i> will remain duplicated forever:</p>
 <pre>    o---o---o---o---o---o---o---o  master
         \                       \
          o---o---o---o---o       o'--o'--o'--o'--o'--M  subsystem
                           \                         /
                            *---*---*-..........-*--*  topic</pre> 
<p>Such duplicates are generally frowned upon because they clutter up history, making it harder to follow. To clean things up, you need to transplant the commits on <i>topic</i> to the new <i>subsystem</i> tip, i.e., rebase <i>topic</i>. This becomes a ripple effect: anyone downstream from <i>topic</i> is forced to rebase too, and so on!</p>
<p>There are two kinds of fixes, discussed in the following subsections:</p>
<p>Easy case: The changes are literally the same.</p>
<p>This happens if the <i>subsystem</i> rebase was a simple rebase and had no conflicts.</p>
<p>Hard case: The changes are not the same.</p>
<p>This happens if the <i>subsystem</i> rebase had conflicts, or used <b>--interactive</b> to omit, edit, squash, or fixup commits; or if the upstream used one of <b>commit</b> <b>--amend</b>, <b>reset</b>, or a full history rewriting command like <b></b><b>filter-repo</b>[2].</p> <h3>The easy case</h3>
<p>Only works if the changes (patch IDs based on the diff contents) on <i>subsystem</i> are literally the same before and after the rebase <i>subsystem</i> did.</p>
<p>In that case, the fix is easy because <i>git rebase</i> knows to skip changes that are already present in the new upstream (unless <b>--reapply-cherry-picks</b> is given). So if you say (assuming you’re on <i>topic</i>)</p>
 <pre>    $ git rebase subsystem</pre> 
<p>you will end up with the fixed history</p>
 <pre>    o---o---o---o---o---o---o---o  master
                                 \
                                  o'--o'--o'--o'--o'  subsystem
                                                   \
                                                    *---*---*  topic</pre>  <h3>The hard case</h3>
<p>Things get more complicated if the <i>subsystem</i> changes do not exactly correspond to the ones before the rebase.</p>

<p><br/>
<b>Note</b></p><p>While an &quot;easy case recovery&quot; sometimes appears to be successful even in the hard case, it may have unintended consequences. For example, a commit that was removed via <b>git</b> <b>rebase</b> <b>--interactive</b> will be <b>resurrected</b>!</p>
 <p>The idea is to manually tell <b>git</b> <b>rebase</b> &quot;where the old <i>subsystem</i> ended and your <i>topic</i> began&quot;, that is, what the old merge base between them was. You will have to find a way to name the last commit of the old <i>subsystem</i>, for example:</p>

<p>•With the <i>subsystem</i> reflog: after <b>git</b> <b>fetch</b>, the old tip of <i>subsystem</i> is at <b>subsystem@</b>{1}. Subsequent fetches will increase the number. (See <b><a href="/docs/linux/man/1-git-reflog/">git-reflog</a></b>(1).)</p>

<p>•Relative to the tip of <i>topic</i>: knowing that your <i>topic</i> has three commits, the old tip of <i>subsystem</i> must be <b>topic~3</b>.</p>
<p>You can then transplant the old <b>subsystem</b><b>..</b><b>topic</b> to the new tip by saying (for the reflog case, and assuming you are on <i>topic</i> already):</p>
 <pre>    $ git rebase --onto subsystem subsystem@{1}</pre> 
<p>The ripple effect of a &quot;hard case&quot; recovery is especially bad: <i>everyone</i> downstream from <i>topic</i> will now have to perform a &quot;hard case&quot; recovery too!</p> <h2>REBASING MERGES</h2>
<p>The interactive rebase command was originally designed to handle individual patch series. As such, it makes sense to exclude merge commits from the todo list, as the developer may have merged the then-current <b>master</b> while working on the branch, only to rebase all the commits onto <b>master</b> eventually (skipping the merge commits).</p>
<p>However, there are legitimate reasons why a developer may want to recreate merge commits: to keep the branch structure (or &quot;commit topology&quot;) when working on multiple, inter-related branches.</p>
<p>In the following example, the developer works on a topic branch that refactors the way buttons are defined, and on another topic branch that uses that refactoring to implement a &quot;Report a bug&quot; button. The output of <b>git</b> <b>log</b> <b>--graph</b> <b>--format=%s</b> <b>-5</b> may look like this:</p>
 <pre>*   Merge branch 'report-a-bug'
|\
| * Add the feedback button
* | Merge branch 'refactor-button'
|\ \
| |/
| * Use the Button class for all buttons
| * Extract a generic Button class from the DownloadButton one</pre> 
<p>The developer might want to rebase those commits to a newer <b>master</b> while keeping the branch topology, for example when the first topic branch is expected to be integrated into <b>master</b> much earlier than the second one, say, to resolve merge conflicts with changes to the DownloadButton class that made it into <b>master</b>.</p>
<p>This rebase can be performed using the <b>--rebase-merges</b> option. It will generate a todo list looking like this:</p>
 <pre>label onto
# Branch: refactor-button
reset onto
pick 123456 Extract a generic Button class from the DownloadButton one
pick 654321 Use the Button class for all buttons
label refactor-button
# Branch: report-a-bug
reset refactor-button # Use the Button class for all buttons
pick abcdef Add the feedback button
label report-a-bug
reset onto
merge -C a1b2c3 refactor-button # Merge 'refactor-button'
merge -C 6f5e4d report-a-bug # Merge 'report-a-bug'</pre> 
<p>In contrast to a regular interactive rebase, there are <b>label</b>, <b>reset</b> and <b>merge</b> commands in addition to <b>pick</b> ones.</p>
<p>The <b>label</b> command associates a label with the current HEAD when that command is executed. These labels are created as worktree-local refs (<b>refs/rewritten/</b><i>&lt;label&gt;</i>) that will be deleted when the rebase finishes. That way, rebase operations in multiple worktrees linked to the same repository do not interfere with one another. If the <b>label</b> command fails, it is rescheduled immediately, with a helpful message how to proceed.</p>
<p>The <b>reset</b> command resets the HEAD, index and worktree to the specified revision. It is similar to an <b>exec</b> <b>git</b> <b>reset</b> <b>--hard</b> <i>&lt;label&gt;</i>, but refuses to overwrite untracked files. If the <b>reset</b> command fails, it is rescheduled immediately, with a helpful message how to edit the todo list (this typically happens when a <b>reset</b> command was inserted into the todo list manually and contains a typo).</p>
<p>The <b>merge</b> command will merge the specified revision(s) into whatever is HEAD at that time. With <b>-C</b> <i>&lt;original-commit&gt;</i>, the commit message of the specified merge commit will be used. When the <b>-C</b> is changed to a lower-case <b>-c</b>, the message will be opened in an editor after a successful merge so that the user can edit the message.</p>
<p>If a <b>merge</b> command fails for any reason other than merge conflicts (i.e. when the merge operation did not even start), it is rescheduled immediately.</p>
<p>By default, the <b>merge</b> command will use the <b>ort</b> merge strategy for regular merges, and <b>octopus</b> for octopus merges. One can specify a default strategy for all merges using the <b>--strategy</b> argument when invoking rebase, or can override specific merges in the interactive list of commands by using an <b>exec</b> command to call <b>git</b> <b>merge</b> explicitly with a <b>--strategy</b> argument. Note that when calling <b>git</b> <b>merge</b> explicitly like this, you can make use of the fact that the labels are worktree-local refs (the ref <b>refs/rewritten/onto</b> would correspond to the label <b>onto</b>, for example) in order to refer to the branches you want to merge.</p>
<p>Note: the first command (<b>label</b> <b>onto</b>) labels the revision onto which the commits are rebased; The name <b>onto</b> is just a convention, as a nod to the <b>--onto</b> option.</p>
<p>It is also possible to introduce completely new merge commits from scratch by adding a command of the form <b>merge</b> <i>&lt;merge-head&gt;</i>. This form will generate a tentative commit message and always open an editor to let the user edit it. This can be useful e.g. when a topic branch turns out to address more than a single concern and wants to be split into two or even more topic branches. Consider this todo list:</p>
 <pre>pick 192837 Switch from GNU Makefiles to CMake
pick 5a6c7e Document the switch to CMake
pick 918273 Fix detection of OpenSSL in CMake
pick afbecd http: add support for TLS v1.3
pick fdbaec Fix detection of cURL in CMake on Windows</pre> 
<p>The one commit in this list that is not related to CMake may very well have been motivated by working on fixing all those bugs introduced by switching to CMake, but it addresses a different concern. To split this branch into two topic branches, the todo list could be edited like this:</p>
 <pre>label onto
pick afbecd http: add support for TLS v1.3
label tlsv1.3
reset onto
pick 192837 Switch from GNU Makefiles to CMake
pick 918273 Fix detection of OpenSSL in CMake
pick fdbaec Fix detection of cURL in CMake on Windows
pick 5a6c7e Document the switch to CMake
label cmake
reset onto
merge tlsv1.3
merge cmake</pre>  <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p>rebase.backend</p>
<p>Default backend to use for rebasing. Possible choices are <i>apply</i> or <i>merge</i>. In the future, if the merge backend gains all remaining capabilities of the apply backend, this setting may become unused.</p>
<p>rebase.stat</p>
<p>Whether to show a diffstat of what changed upstream since the last rebase. False by default.</p>
<p>rebase.autoSquash</p>
<p>If set to true, enable the <b>--autosquash</b> option of <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) by default for interactive mode. This can be overridden with the <b>--no-autosquash</b> option.</p>
<p>rebase.autoStash</p>
<p>When set to true, automatically create a temporary stash entry before the operation begins, and apply it after the operation ends. This means that you can run rebase on a dirty worktree. However, use with care: the final stash application after a successful rebase might result in non-trivial conflicts. This option can be overridden by the <b>--no-autostash</b> and <b>--autostash</b> options of <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1). Defaults to false.</p>
<p>rebase.updateRefs</p>
<p>If set to true enable <b>--update-refs</b> option by default.</p>
<p>rebase.missingCommitsCheck</p>
<p>If set to &quot;warn&quot;, git rebase -i will print a warning if some commits are removed (e.g. a line was deleted), however the rebase will still proceed. If set to &quot;error&quot;, it will print the previous warning and stop the rebase, <i>git rebase --edit-todo</i> can then be used to correct the error. If set to &quot;ignore&quot;, no checking is done. To drop a commit without warning or error, use the <b>drop</b> command in the todo list. Defaults to &quot;ignore&quot;.</p>
<p>rebase.instructionFormat</p>
<p>A format string, as specified in <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1), to be used for the todo list during an interactive rebase. The format will automatically have the commit hash prepended to the format.</p>
<p>rebase.abbreviateCommands</p>
<p>If set to true, <b>git</b> <b>rebase</b> will use abbreviated command names in the todo list resulting in something like this:</p> <pre>        p deadbee The oneline of the commit
        p fa1afe1 The oneline of the next commit
        ...</pre> <p>instead of:</p>
 <pre>        pick deadbee The oneline of the commit
        pick fa1afe1 The oneline of the next commit
        ...</pre> <p>Defaults to false.</p> <p>rebase.rescheduleFailedExec</p>
<p>Automatically reschedule <b>exec</b> commands that failed. This only makes sense in interactive mode (or when an <b>--exec</b> option was provided). This is the same as specifying the <b>--reschedule-failed-exec</b> option.</p>
<p>rebase.forkPoint</p>
<p>If set to false set <b>--no-fork-point</b> option by default.</p>
<p>rebase.rebaseMerges</p>
<p>Whether and how to set the <b>--rebase-merges</b> option by default. Can be <b>rebase-cousins</b>, <b>no-rebase-cousins</b>, or a boolean. Setting to true or to <b>no-rebase-cousins</b> is equivalent to <b>--rebase-merges=no-rebase-cousins</b>, setting to <b>rebase-cousins</b> is equivalent to <b>--rebase-merges=rebase-cousins</b>, and setting to false is equivalent to <b>--no-rebase-merges</b>. Passing <b>--rebase-merges</b> on the command line, with or without an argument, overrides any <b>rebase.rebaseMerges</b> configuration.</p>
<p>rebase.maxLabelLength</p>
<p>When generating label names from commit subjects, truncate the names to this length. By default, the names are truncated to a little less than <b>NAME_MAX</b> (to allow e.g. <b>.lock</b> files to be written for the corresponding loose refs).</p>
<p>sequence.editor</p>
<p>Text editor used by <b>git</b> <b>rebase</b> <b>-i</b> for editing the rebase instruction file. The value is meant to be interpreted by the shell when it is used. It can be overridden by the <b>GIT_SEQUENCE_EDITOR</b> environment variable. When not configured, the default commit message editor is used instead.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>revert-a-faulty-merge How-To</dd>
</dl>
<p>file:///usr/share/doc/git/html/howto/revert-a-faulty-merge.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>filter-repo</b></dd>
</dl>
<p>https://github.com/newren/git-filter-repo</p>
