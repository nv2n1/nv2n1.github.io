---

title: "git-revert(1)"
name: "git-revert"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-revert/"
description: "git-revert – Revert some existing commits"
---

<p>git-revert – Revert some existing commits</p> <h2>SYNOPSIS</h2>
<pre><code>git revert [--[no-]edit] [-n] [-m &lt;parent-number&gt;] [-s] [-S[&lt;keyid&gt;]] &lt;commit&gt;...
git revert (--continue | --skip | --abort | --quit)</code></pre><h2>DESCRIPTION</h2>
<p>Given one or more existing commits, revert the changes that the related patches introduce, and record some new commits that record them. This requires your working tree to be clean (no modifications from the HEAD commit).</p>
<p>Note: <i>git revert</i> is used to record some new commits to reverse the effect of some earlier commits (often only a faulty one). If you want to throw away all uncommitted changes in your working directory, you should see <b><a href="/docs/linux/man/1-git-reset/">git-reset</a></b>(1), particularly the <b>--hard</b> option. If you want to extract specific files as they were in another commit, you should see <b><a href="/docs/linux/man/1-git-restore/">git-restore</a></b>(1), specifically the <b>--source</b> option. Take care with these alternatives as both will discard uncommitted changes in your working directory.</p>
<p>See &quot;Reset, restore and revert&quot; in <b><a href="/docs/linux/man/1-git/">git</a></b>(1) for the differences between the three commands.</p> <h2>OPTIONS</h2>
<p>&lt;commit&gt;...</p>
<p>Commits to revert. For a more complete list of ways to spell commit names, see <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7). Sets of commits can also be given but no traversal is done by default, see <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1) and its <b>--no-walk</b> option.</p>
<p>-e, --edit</p>
<p>With this option, <i>git revert</i> will let you edit the commit message prior to committing the revert. This is the default if you run the command from a terminal.</p>
<p>-m parent-number, --mainline parent-number</p>
<p>Usually you cannot revert a merge because you do not know which side of the merge should be considered the mainline. This option specifies the parent number (starting from 1) of the mainline and allows revert to reverse the change relative to the specified parent.</p><p>Reverting a merge commit declares that you will never want the tree changes brought in by the merge. As a result, later merges will only bring in tree changes introduced by commits that are not ancestors of the previously reverted merge. This may or may not be what you want.</p>
<p>See the <b>revert-a-faulty-merge How-To</b>[1] for more details.</p> <p>--no-edit</p>
<p>With this option, <i>git revert</i> will not start the commit message editor.</p>
<p>--cleanup=&lt;mode&gt;</p>
<p>This option determines how the commit message will be cleaned up before being passed on to the commit machinery. See <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1) for more details. In particular, if the <i>&lt;mode&gt;</i> is given a value of <b>scissors</b>, scissors will be appended to <b>MERGE_MSG</b> before being passed on in the case of a conflict.</p>
<p>-n, --no-commit</p>
<p>Usually the command automatically creates some commits with commit log messages stating which commits were reverted. This flag applies the changes necessary to revert the named commits to your working tree and the index, but does not make the commits. In addition, when this option is used, your index does not have to match the HEAD commit. The revert is done against the beginning state of your index.</p><p>This is useful when reverting more than one commits' effect to your index in a row.</p> <p>-S[&lt;keyid&gt;], --gpg-sign[=&lt;keyid&gt;], --no-gpg-sign</p>
<p>GPG-sign commits. The <b>keyid</b> argument is optional and defaults to the committer identity; if specified, it must be stuck to the option without a space. <b>--no-gpg-sign</b> is useful to countermand both <b>commit.gpgSign</b> configuration variable, and earlier <b>--gpg-sign</b>.</p>
<p>-s, --signoff</p>
<p>Add a <b>Signed-off-by</b> trailer at the end of the commit message. See the signoff option in <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1) for more information.</p>
<p>--strategy=&lt;strategy&gt;</p>
<p>Use the given merge strategy. Should only be used once. See the MERGE STRATEGIES section in <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1) for details.</p>
<p>-X&lt;option&gt;, --strategy-option=&lt;option&gt;</p>
<p>Pass the merge strategy-specific option through to the merge strategy. See <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1) for details.</p>
<p><b>--rerere-autoupdate</b>, <b>--no-rerere-autoupdate</b></p>
<p>After the rerere mechanism reuses a recorded resolution on the current conflict to update the files in the working tree, allow it to also update the index with the result of resolution. <b>--no-rerere-autoupdate</b> is a good way to double-check what <b><a href="/docs/linux/man/1-git-rerere/">git-rerere</a></b>(1) did and catch potential mismerges, before committing the result to the index with a separate <b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1).</p>
<p>--reference</p>
<p>Instead of starting the body of the log message with &quot;This reverts &lt;full-object-name-of-the-commit-being-reverted&gt;.&quot;, refer to the commit using &quot;--pretty=reference&quot; format (cf. <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1)). The <b>revert.reference</b> configuration variable can be used to enable this option by default.</p> <h2>SEQUENCER SUBCOMMANDS</h2>
<p>--continue</p>
<p>Continue the operation in progress using the information in <b>.git/sequencer</b>. Can be used to continue after resolving conflicts in a failed cherry-pick or revert.</p>
<p>--skip</p>
<p>Skip the current commit and continue with the rest of the sequence.</p>
<p>--quit</p>
<p>Forget about the current operation in progress. Can be used to clear the sequencer state after a failed cherry-pick or revert.</p>
<p>--abort</p>
<p>Cancel the operation and return to the pre-sequence state.</p> <h2>EXAMPLES</h2>
<p><b>git</b> <b>revert</b> <b>HEAD~3</b></p>
<p>Revert the changes specified by the fourth last commit in HEAD and create a new commit with the reverted changes.</p>
<p><b>git</b> <b>revert</b> <b>-n</b> <b>master~5</b><b>..</b><b>master~2</b></p>
<p>Revert the changes done by commits from the fifth last commit in master (included) to the third last commit in master (included), but do not create any commit with the reverted changes. The revert only modifies the working tree and the index.</p> <h2>DISCUSSION</h2>
<p>While git creates a basic commit message automatically, it is <i>strongly</i> recommended to explain why the original commit is being reverted. In addition, repeatedly reverting reverts will result in increasingly unwieldy subject lines, for example <i>Reapply &quot;Reapply &quot;&lt;original-subject&gt;&quot;&quot;</i>. Please consider rewording these to be shorter and more unique.</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p>revert.reference</p>
<p>Setting this variable to true makes <b>git</b> <b>revert</b> behave as if the <b>--reference</b> option is given.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-cherry-pick/">git-cherry-pick</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>revert-a-faulty-merge How-To</dd>
</dl>
<p>file:///usr/share/doc/git/html/howto/revert-a-faulty-merge.html</p>
