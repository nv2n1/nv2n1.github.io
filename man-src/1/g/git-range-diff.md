---

title: "git-range-diff(1)"
name: "git-range-diff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-range-diff/"
description: "git-range-diff – Compare two commit ranges (e.g. two versions of a branch)"
---

<p>git-range-diff – Compare two commit ranges (e.g. two versions of a branch)</p> <h2>SYNOPSIS</h2>
<pre><code>git range-diff [--color=[&lt;when&gt;]] [--no-color] [&lt;diff-options&gt;]
        [--no-dual-color] [--creation-factor=&lt;factor&gt;]
        [--left-only | --right-only] [--diff-merges=&lt;format&gt;]
        [--remerge-diff] [--no-notes | --notes[=&lt;ref&gt;]]
        ( &lt;range1&gt; &lt;range2&gt; | &lt;rev1&gt;...&lt;rev2&gt; | &lt;base&gt; &lt;rev1&gt; &lt;rev2&gt; )
        [[--] &lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This command shows the differences between two versions of a patch series, or more generally, two commit ranges (ignoring merge commits).</p>
<p>In the presence of <i>&lt;path&gt;</i> arguments, these commit ranges are limited accordingly.</p>
<p>To that end, it first finds pairs of commits from both commit ranges that correspond with each other. Two commits are said to correspond when the diff between their patches (i.e. the author information, the commit message and the commit diff) is reasonably small compared to the patches' size. See <i>Algorithm</i> below for details.</p>
<p>Finally, the list of matching commits is shown in the order of the second commit range, with unmatched commits being inserted just after all of their ancestors have been shown.</p>
<p>There are three ways to specify the commit ranges:</p>

<p>•<i>&lt;range1&gt;</i> <i>&lt;range2&gt;</i>: Either commit range can be of the form <i>&lt;base&gt;</i><b>..</b><i>&lt;rev&gt;</i>, <i>&lt;rev&gt;</i><b>^</b>! or <i>&lt;rev&gt;</i><b>^-</b><i>&lt;n&gt;</i>. See <i>SPECIFYING RANGES</i> in <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7) for more details.</p>

<p>•<i>&lt;rev1&gt;</i><b>...</b><i>&lt;rev2&gt;</i>. This is equivalent to <i>&lt;rev2&gt;</i><b>..</b><i>&lt;rev1&gt;</i> <i>&lt;rev1&gt;</i><b>..</b><i>&lt;rev2&gt;</i>.</p>

<p>•<i>&lt;base&gt;</i> <i>&lt;rev1&gt;</i> <i>&lt;rev2&gt;</i>: This is equivalent to <i>&lt;base&gt;</i><b>..</b><i>&lt;rev1&gt;</i> <i>&lt;base&gt;</i><b>..</b><i>&lt;rev2&gt;</i>.</p> <h2>OPTIONS</h2>
<p><b>--no-dual-color</b></p>
<p>When the commit diffs differ, ‘git range-diff` recreates the original diffs’ coloring, and adds outer -/+ diff markers with the <b>background</b> being red/green to make it easier to see e.g. when there was a change in what exact lines were added.</p><p>Additionally, the commit diff lines that are only present in the first commit range are shown &quot;dimmed&quot; (this can be overridden using the <b>color.diff.</b><i>&lt;slot&gt;</i> config setting where <i>&lt;slot&gt;</i> is one of <b>contextDimmed</b>, <b>oldDimmed</b> and <b>newDimmed</b>), and the commit diff lines that are only present in the second commit range are shown in bold (which can be overridden using the config settings <b>color.diff.</b><i>&lt;slot&gt;</i> with <i>&lt;slot&gt;</i> being one of <b>contextBold</b>, <b>oldBold</b> or <b>newBold</b>).</p>
<p>This is known to <b>range-diff</b> as &quot;dual coloring&quot;. Use <b>--no-dual-color</b> to revert to color all lines according to the outer diff markers (and completely ignore the inner diff when it comes to color).</p> <p><b>--creation-factor=</b><i>&lt;percent&gt;</i></p>
<p>Set the creation/deletion cost fudge factor to <i>&lt;percent&gt;</i>. Defaults to 60. Try a larger value if <b>git</b> <b>range-diff</b> erroneously considers a large change a total rewrite (deletion of one commit and addition of another), and a smaller one in the reverse case. See the <i>Algorithm</i> section below for an explanation of why this is needed.</p>
<p><b>--left-only</b></p>
<p>Suppress commits that are missing from the first specified range (or the &quot;left range&quot; when using the <i>&lt;rev1&gt;</i><b>...</b><i>&lt;rev2&gt;</i> form).</p>
<p><b>--right-only</b></p>
<p>Suppress commits that are missing from the second specified range (or the &quot;right range&quot; when using the <i>&lt;rev1&gt;</i><b>...</b><i>&lt;rev2&gt;</i> form).</p>
<p><b>--diff-merges=</b><i>&lt;format&gt;</i></p>
<p>Instead of ignoring merge commits, generate diffs for them using the corresponding <b>--diff-merges=</b><i>&lt;format&gt;</i> option of <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1), and include them in the comparison.</p><p>Note: In the common case, the <b>remerge</b> mode will be the most natural one to use, as it shows only the diff on top of what Git’s merge machinery would have produced. In other words, if a merge commit is the result of a non-conflicting <b>git</b> <b>merge</b>, the <b>remerge</b> mode will represent it with an empty diff.</p> <p><b>--remerge-diff</b></p>
<p>Convenience option, equivalent to <b>--diff-merges=remerge</b>.</p>
<p><b>--notes</b>[<b>=</b><i>&lt;ref&gt;</i>], <b>--no-notes</b></p>
<p>This flag is passed to the <b>git</b> <b>log</b> program (see <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1)) that generates the patches.</p>
<p><i>&lt;range1&gt;</i> <i>&lt;range2&gt;</i></p>
<p>Compare the commits specified by the two ranges, where <i>&lt;range1&gt;</i> is considered an older version of <i>&lt;range2&gt;</i>.</p>
<p><i>&lt;rev1&gt;</i><b>...</b><i>&lt;rev2&gt;</i></p>
<p>Equivalent to passing <i>&lt;rev2&gt;</i><b>..</b><i>&lt;rev1&gt;</i> and <i>&lt;rev1&gt;</i><b>..</b><i>&lt;rev2&gt;</i>.</p>
<p><i>&lt;base&gt;</i> <i>&lt;rev1&gt;</i> <i>&lt;rev2&gt;</i></p>
<p>Equivalent to passing <i>&lt;base&gt;</i><b>..</b><i>&lt;rev1&gt;</i> and <i>&lt;base&gt;</i><b>..</b><i>&lt;rev2&gt;</i>. Note that <i>&lt;base&gt;</i> does not need to be the exact branch point of the branches. Example: after rebasing a branch <b>my-topic</b>, <b>git</b> <b>range-diff</b> <b>my-topic@</b>{u} <b>my-topic@</b>{1} <b>my-topic</b> would show the differences introduced by the rebase.</p>
<p><b>git</b> <b>range-diff</b> also accepts the regular diff options (see <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1)), most notably the <b>--color</b>[<b>=</b><i>&lt;when&gt;</i>] and <b>--no-color</b> options. These options are used when generating the &quot;diff between patches&quot;, i.e. to compare the author, commit message and diff of corresponding old/new commits. There is currently no means to tweak most of the diff options passed to <b>git</b> <b>log</b> when generating those patches.</p> <h2>OUTPUT STABILITY</h2>
<p>The output of the <b>range-diff</b> command is subject to change. It is intended to be human-readable porcelain output, not something that can be used across versions of Git to get a textually stable <b>range-diff</b> (as opposed to something like the <b>--stable</b> option to <b><a href="/docs/linux/man/1-git-patch-id/">git-patch-id</a></b>(1)). There’s also no equivalent of <b><a href="/docs/linux/man/1-git-apply/">git-apply</a></b>(1) for <b>range-diff</b>, the output is not intended to be machine-readable.</p>
<p>This is particularly true when passing in diff options. Currently some options like <b>--stat</b> can, as an emergent effect, produce output that’s quite useless in the context of <b>range-diff</b>. Future versions of <b>range-diff</b> may learn to interpret such options in a manner specific to <b>range-diff</b> (e.g. for <b>--stat</b> producing human-readable output which summarizes how the diffstat changed).</p> <h2>CONFIGURATION</h2>
<p>This command uses the <b>diff.color.*</b> and <b>pager.range-diff</b> settings (the latter is on by default). See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p> <h2>EXAMPLES</h2>
<p>When a rebase required merge conflicts to be resolved, compare the changes introduced by the rebase directly afterwards using:</p>
 <pre>$ git range-diff @{u} @{1} @</pre> 
<p>A typical output of <b>git</b> <b>range-diff</b> would look like this:</p>
 <pre>-:  ------- &gt; 1:  0ddba11 Prepare for the inevitable!
1:  c0debee = 2:  cab005e Add a helpful message at the start
2:  f00dbal ! 3:  decafe1 Describe a bug
    @@ -1,3 +1,3 @@
     Author: A U Thor &lt;author@example.com&gt;
    -TODO: Describe a bug
    +Describe a bug
    @@ -324,5 +324,6
      This is expected.
    -+What is unexpected is that it will also crash.
    ++Unexpectedly, it also crashes. This is a bug, and the jury is
    ++still out there how to fix it best. See ticket #314 for details.
      Contact
3:  bedead &lt; -:  ------- TO-UNDO</pre> 
<p>In this example, there are 3 old and 3 new commits, where the developer removed the 3rd, added a new one before the first two, and modified the commit message of the 2nd commit as well as its diff.</p>
<p>When the output goes to a terminal, it is color-coded by default, just like regular <b>git</b> <b>diff</b>'s output. In addition, the first line (adding a commit) is green, the last line (deleting a commit) is red, the second line (with a perfect match) is yellow like the commit header of <b>git</b> <b>show</b>'s output, and the third line colors the old commit red, the new one green and the rest like <b>git</b> <b>show</b>'s commit header.</p>
<p>A naive color-coded diff of diffs is actually a bit hard to read, though, as it colors the entire lines red or green. The line that added &quot;What is unexpected&quot; in the old commit, for example, is completely red, even if the intent of the old commit was to add something.</p>
<p>To help with that, <b>range</b> uses the <b>--dual-color</b> mode by default. In this mode, the diff of diffs will retain the original diff colors, and prefix the lines with -/+ markers that have their <b>background</b> red or green, to make it more obvious that they describe how the diff itself changed.</p> <h2>ALGORITHM</h2>
<p>The general idea is this: we generate a cost matrix between the commits in both commit ranges, then solve the least-cost assignment.</p>
<p>The cost matrix is populated thusly: for each pair of commits, both diffs are generated and the &quot;diff of diffs&quot; is generated, with 3 context lines, then the number of lines in that diff is used as cost.</p>
<p>To avoid false positives (e.g. when a patch has been removed, and an unrelated patch has been added between two iterations of the same patch series), the cost matrix is extended to allow for that, by adding fixed-cost entries for wholesale deletes/adds.</p>
<p>Example: Let commits <b>1--2</b> be the first iteration of a patch series and <b>A--C</b> the second iteration. Let’s assume that <b>A</b> is a cherry-pick of <b>2</b>, and <b>C</b> is a cherry-pick of <b>1</b> but with a small modification (say, a fixed typo). Visualize the commits as a bipartite graph:</p>
 <pre>    1            A
    2            B
                 C</pre> 
<p>We are looking for a &quot;best&quot; explanation of the new series in terms of the old one. We can represent an &quot;explanation&quot; as an edge in the graph:</p>
 <pre>    1            A
               /
    2 --------'  B
                 C</pre> 
<p>This explanation comes for &quot;free&quot; because there was no change. Similarly <b>C</b> could be explained using <b>1</b>, but that comes at some cost c&gt;0 because of the modification:</p>
 <pre>    1 ----.      A
          |    /
    2 ----+---'  B
          |
          `----- C
          c&gt;0</pre> 
<p>In mathematical terms, what we are looking for is some sort of a minimum cost bipartite matching; ‘1` is matched to <b>C</b> at some cost, etc. The underlying graph is in fact a complete bipartite graph; the cost we associate with every edge is the size of the diff between the two commits’ patches. To explain also new commits, we introduce dummy nodes on both sides:</p>
 <pre>    1 ----.      A
          |    /
    2 ----+---'  B
          |
    o     `----- C
          c&gt;0
    o            o
    o            o</pre> 
<p>The cost of an edge <b>o--C</b> is the size of <b>C</b>'s diff, modified by a fudge factor that should be smaller than 100%. The cost of an edge <b>o--o</b> is free. The fudge factor is necessary because even if <b>1</b> and <b>C</b> have nothing in common, they may still share a few empty lines and such, possibly making the assignment <b>1--C</b>, <b>o--o</b> slightly cheaper than <b>1--o</b>, <b>o--C</b> even if <b>1</b> and <b>C</b> have nothing in common. With the fudge factor we require a much larger common part to consider patches as corresponding.</p>
<p>The overall time needed to compute this algorithm is the time needed to compute n+m commit diffs and then n*m diffs of patches, plus the time needed to compute the least-cost assignment between n and m diffs. Git uses an implementation of the Jonker-Volgenant algorithm to solve the assignment problem, which has cubic runtime complexity. The matching found in this case will look like this:</p>
 <pre>    1 ----.      A
          |    /
    2 ----+---'  B
       .--+-----'
    o -'  `----- C
          c&gt;0
    o ---------- o
    o ---------- o</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
