---

title: "git-rev-list(1)"
name: "git-rev-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-rev-list/"
description: "git-rev-list – Lists commit objects in reverse chronological order"
---

<p>git-rev-list – Lists commit objects in reverse chronological order</p> <h2>SYNOPSIS</h2>
<pre><code>git rev-list [&lt;options&gt;] &lt;commit&gt;... [--] [&lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>List commits that are reachable by following the <b>parent</b> links from the given commit(s), but exclude commits that are reachable from the one(s) given with a <i>^</i> in front of them. The output is given in reverse chronological order by default.</p>
<p>You can think of this as a set operation. Commits reachable from any of the commits given on the command line form a set, and then commits reachable from any of the ones given with <i>^</i> in front are subtracted from that set. The remaining commits are what comes out in the command’s output. Various other options and paths parameters can be used to further limit the result.</p>
<p>Thus, the following command:</p>
 <pre>$ git rev-list foo bar ^baz</pre> 
<p>means &quot;list all the commits which are reachable from <i>foo</i> or <i>bar</i>, but not from <i>baz</i>&quot;.</p>
<p>A special notation &quot;<i>&lt;commit1&gt;</i><b>..</b><i>&lt;commit2&gt;</i>&quot; can be used as a short-hand for &quot;<b>^</b><i>&lt;commit1&gt;</i> <i>&lt;commit2&gt;</i>&quot;. For example, either of the following may be used interchangeably:</p>
 <pre>$ git rev-list origin..HEAD
$ git rev-list HEAD ^origin</pre> 
<p>Another special notation is &quot;<i>&lt;commit1&gt;</i><b>...</b><i>&lt;commit2&gt;</i>&quot; which is useful for merges. The resulting set of commits is the symmetric difference between the two operands. The following two commands are equivalent:</p>
 <pre>$ git rev-list A B --not $(git merge-base --all A B)
$ git rev-list A...B</pre> 
<p><i>rev-list</i> is an essential Git command, since it provides the ability to build and traverse commit ancestry graphs. For this reason, it has a lot of different options that enable it to be used by commands as different as <i>git bisect</i> and <i>git repack</i>.</p> <h2>OPTIONS</h2> <h3>Commit Limiting</h3>
<p>Besides specifying a range of commits that should be listed using the special notations explained in the description, additional commit limiting may be applied.</p>
<p>Using more options generally further limits the output (e.g. <b>--since=</b><i>&lt;date1&gt;</i> limits to commits newer than <i>&lt;date1&gt;</i>, and using it with <b>--grep=</b><i>&lt;pattern&gt;</i> further limits to commits whose log message has a line that matches <i>&lt;pattern&gt;</i>), unless otherwise noted.</p>
<p>Note that these are applied before commit ordering and formatting options, such as <b>--reverse</b>.</p>
<p><b>-</b><i>&lt;number&gt;</i>, <b>-n</b> <i>&lt;number&gt;</i>, <b>--max-count=</b><i>&lt;number&gt;</i></p>
<p>Limit the output to the first <i>&lt;number&gt;</i> commits that would be shown.</p>
<p><b>--max-count-oldest=</b><i>&lt;number&gt;</i></p>
<p>Limit the output to the last <i>&lt;number&gt;</i> commits that would be shown.</p>
<p><b>--skip=</b><i>&lt;number&gt;</i></p>
<p>Skip <i>&lt;number&gt;</i> commits before starting to show the commit output.</p>
<p><b>--since=</b><i>&lt;date&gt;</i>, <b>--after=</b><i>&lt;date&gt;</i></p>
<p>Show commits more recent than <i>&lt;date&gt;</i>. As a special case, <i>today</i> means the last midnight.</p>
<p><b>--since-as-filter=</b><i>&lt;date&gt;</i></p>
<p>Show all commits more recent than <i>&lt;date&gt;</i>. This visits all commits in the range, rather than stopping at the first commit which is older than <i>&lt;date&gt;</i>.</p>
<p><b>--until=</b><i>&lt;date&gt;</i>, <b>--before=</b><i>&lt;date&gt;</i></p>
<p>Show commits older than <i>&lt;date&gt;</i>.</p>
<p><b>--max-age=</b><i>&lt;timestamp&gt;</i>, <b>--min-age=</b><i>&lt;timestamp&gt;</i></p>
<p>Limit the commits output to specified time range.</p>
<p><b>--author=</b><i>&lt;pattern&gt;</i>, <b>--committer=</b><i>&lt;pattern&gt;</i></p>
<p>Limit the commits output to ones with author/committer header lines that match the <i>&lt;pattern&gt;</i> regular expression. With more than one <b>--author=</b><i>&lt;pattern&gt;</i>, commits whose author matches any of the <i>&lt;pattern&gt;</i> are chosen (similarly for multiple <b>--committer=</b><i>&lt;pattern&gt;</i>).</p>
<p><b>--grep-reflog=</b><i>&lt;pattern&gt;</i></p>
<p>Limit the commits output to ones with reflog entries that match the <i>&lt;pattern&gt;</i> regular expression. With more than one <b>--grep-reflog</b>, commits whose reflog message matches any of the given patterns are chosen. It is an error to use this option unless <b>--walk-reflogs</b> is in use.</p>
<p><b>--grep=</b><i>&lt;pattern&gt;</i></p>
<p>Limit the commits output to ones with a log message that matches the <i>&lt;pattern&gt;</i> regular expression. With more than one <b>--grep=</b><i>&lt;pattern&gt;</i>, commits whose message matches any of the <i>&lt;pattern&gt;</i> are chosen (but see <b>--all-match</b>).</p>
<p><b>--all-match</b></p>
<p>Limit the commits output to ones that match all given <b>--grep</b>, instead of ones that match at least one.</p>
<p><b>--invert-grep</b></p>
<p>Limit the commits output to ones with a log message that do not match the <i>&lt;pattern&gt;</i> specified with <b>--grep=</b><i>&lt;pattern&gt;</i>.</p>
<p><b>-i</b>, <b>--regexp-ignore-case</b></p>
<p>Match the regular expression limiting patterns without regard to letter case.</p>
<p><b>--basic-regexp</b></p>
<p>Consider the limiting patterns to be basic regular expressions; this is the default.</p>
<p><b>-E</b>, <b>--extended-regexp</b></p>
<p>Consider the limiting patterns to be extended regular expressions instead of the default basic regular expressions.</p>
<p><b>-F</b>, <b>--fixed-strings</b></p>
<p>Consider the limiting patterns to be fixed strings (don’t interpret pattern as a regular expression).</p>
<p><b>-P</b>, <b>--perl-regexp</b></p>
<p>Consider the limiting patterns to be Perl-compatible regular expressions.</p><p>Support for these types of regular expressions is an optional compile-time dependency. If Git wasn’t compiled with support for them providing this option will cause it to die.</p> <p><b>--remove-empty</b></p>
<p>Stop when a given path disappears from the tree.</p>
<p><b>--merges</b></p>
<p>Print only merge commits. This is exactly the same as <b>--min-parents=2</b>.</p>
<p><b>--no-merges</b></p>
<p>Do not print commits with more than one parent. This is exactly the same as <b>--max-parents=1</b>.</p>
<p><b>--min-parents=</b><i>&lt;number&gt;</i>, <b>--max-parents=</b><i>&lt;number&gt;</i>, <b>--no-min-parents</b>, <b>--no-max-parents</b></p>
<p>Show only commits which have at least (or at most) that many parent commits. In particular, <b>--max-parents=1</b> is the same as <b>--no-merges</b>, <b>--min-parents=2</b> is the same as <b>--merges</b>. <b>--max-parents=0</b> gives all root commits and <b>--min-parents=3</b> all octopus merges.</p><p><b>--no-min-parents</b> and <b>--no-max-parents</b> reset these limits (to no limit) again. Equivalent forms are <b>--min-parents=0</b> (any commit has 0 or more parents) and <b>--max-parents=-1</b> (negative numbers denote no upper limit).</p> <p><b>--first-parent</b></p>
<p>When finding commits to include, follow only the first parent commit upon seeing a merge commit. This option can give a better overview when viewing the evolution of a particular topic branch, because merges into a topic branch tend to be only about adjusting to updated upstream from time to time, and this option allows you to ignore the individual commits brought in to your history by such a merge.</p>
<p><b>--exclude-first-parent-only</b></p>
<p>When finding commits to exclude (with a <i>^</i>), follow only the first parent commit upon seeing a merge commit. This can be used to find the set of changes in a topic branch from the point where it diverged from the remote branch, given that arbitrary merges can be valid topic branch changes.</p>
<p><b>--maximal-only</b></p>
<p>Restrict the output commits to be those that are not reachable from any other commits in the revision range.</p>
<p><b>--not</b></p>
<p>Reverses the meaning of the <i>^</i> prefix (or lack thereof) for all following revision specifiers, up to the next <b>--not</b>. When used on the command line before --stdin, the revisions passed through stdin will not be affected by it. Conversely, when passed via standard input, the revisions passed on the command line will not be affected by it.</p>
<p><b>--all</b></p>
<p>Pretend as if all the refs in <b>refs/</b>, along with <b>HEAD</b>, are listed on the command line as <i>&lt;commit&gt;</i>.</p>
<p><b>--branches</b>[<b>=</b><i>&lt;pattern&gt;</i>]</p>
<p>Pretend as if all the refs in <b>refs/heads</b> are listed on the command line as <i>&lt;commit&gt;</i>. If <i>&lt;pattern&gt;</i> is given, limit branches to ones matching given shell glob. If <i>&lt;pattern&gt;</i> lacks <i>?</i>, <i>*</i>, or <i>[</i>, <i>/*</i> at the end is implied.</p>
<p><b>--tags</b>[<b>=</b><i>&lt;pattern&gt;</i>]</p>
<p>Pretend as if all the refs in <b>refs/tags</b> are listed on the command line as <i>&lt;commit&gt;</i>. If <i>&lt;pattern&gt;</i> is given, limit tags to ones matching given shell glob. If pattern lacks <i>?</i>, <i>*</i>, or <i>[</i>, <i>/*</i> at the end is implied.</p>
<p><b>--remotes</b>[<b>=</b><i>&lt;pattern&gt;</i>]</p>
<p>Pretend as if all the refs in <b>refs/remotes</b> are listed on the command line as <i>&lt;commit&gt;</i>. If <i>&lt;pattern&gt;</i> is given, limit remote-tracking branches to ones matching given shell glob. If pattern lacks <i>?</i>, <i>*</i>, or <i>[</i>, <i>/*</i> at the end is implied.</p>
<p><b>--glob=</b><i>&lt;glob-pattern&gt;</i></p>
<p>Pretend as if all the refs matching shell glob <i>&lt;glob-pattern&gt;</i> are listed on the command line as <i>&lt;commit&gt;</i>. Leading <i>refs/</i>, is automatically prepended if missing. If pattern lacks <i>?</i>, <i>*</i>, or <i>[</i>, <i>/*</i> at the end is implied.</p>
<p><b>--exclude=</b><i>&lt;glob-pattern&gt;</i></p>
<p>Do not include refs matching <i>&lt;glob-pattern&gt;</i> that the next <b>--all</b>, <b>--branches</b>, <b>--tags</b>, <b>--remotes</b>, or <b>--glob</b> would otherwise consider. Repetitions of this option accumulate exclusion patterns up to the next <b>--all</b>, <b>--branches</b>, <b>--tags</b>, <b>--remotes</b>, or <b>--glob</b> option (other options or arguments do not clear accumulated patterns).</p><p>The patterns given should not begin with <b>refs/heads</b>, <b>refs/tags</b>, or <b>refs/remotes</b> when applied to <b>--branches</b>, <b>--tags</b>, or <b>--remotes</b>, respectively, and they must begin with <b>refs/</b> when applied to <b>--glob</b> or <b>--all</b>. If a trailing <i>/*</i> is intended, it must be given explicitly.</p> <p><b>--exclude-hidden=</b>(<b>fetch</b>|<b>receive</b>|<b>uploadpack</b>)</p>
<p>Do not include refs that would be hidden by <b>git-fetch</b>, <b>git-receive-pack</b> or <b>git-upload-pack</b> by consulting the appropriate <b>fetch.hideRefs</b>, <b>receive.hideRefs</b> or <b>uploadpack.hideRefs</b> configuration along with <b>transfer.hideRefs</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). This option affects the next pseudo-ref option <b>--all</b> or <b>--glob</b> and is cleared after processing them.</p>
<p><b>--reflog</b></p>
<p>Pretend as if all objects mentioned by reflogs are listed on the command line as <i>&lt;commit&gt;</i>.</p>
<p><b>--alternate-refs</b></p>
<p>Pretend as if all objects mentioned as ref tips of alternate repositories were listed on the command line. An alternate repository is any repository whose object directory is specified in <b>objects/info/alternates</b>. The set of included objects may be modified by <b>core.alternateRefsCommand</b>, etc. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--single-worktree</b></p>
<p>By default, all working trees will be examined by the following options when there are more than one (see <b><a href="/docs/linux/man/1-git-worktree/">git-worktree</a></b>(1)): <b>--all</b>, <b>--reflog</b> and <b>--indexed-objects</b>. This option forces them to examine the current working tree only.</p>
<p><b>--ignore-missing</b></p>
<p>Upon seeing an invalid object name in the input, pretend as if the bad input was not given.</p>
<p><b>--stdin</b></p>
<p>In addition to getting arguments from the command line, read them from standard input as well. This accepts commits and pseudo-options like <b>--all</b> and <b>--glob=</b>. When a <b>--</b> separator is seen, the following input is treated as paths and used to limit the result. Flags like <b>--not</b> which are read via standard input are only respected for arguments passed in the same way and will not influence any subsequent command line arguments.</p>
<p><b>--quiet</b></p>
<p>Don’t print anything to standard output. This form is primarily meant to allow the caller to test the exit status to see if a range of objects is fully connected (or not). It is faster than redirecting stdout to <b>/dev/null</b> as the output does not have to be formatted.</p>
<p><b>--disk-usage</b>, <b>--disk-usage=human</b></p>
<p>Suppress normal output; instead, print the sum of the bytes used for on-disk storage by the selected commits or objects. This is equivalent to piping the output into <b>git</b> <b>cat-file</b> <b>--batch-check=</b>'%(<b>objectsize:disk</b>)', except that it runs much faster (especially with <b>--use-bitmap-index</b>). See the <b>CAVEATS</b> section in <b><a href="/docs/linux/man/1-git-cat-file/">git-cat-file</a></b>(1) for the limitations of what &quot;on-disk storage&quot; means. With the optional value <b>human</b>, on-disk storage size is shown in human-readable string(e.g. 12.24 Kib, 3.50 Mib).</p>
<p><b>--cherry-mark</b></p>
<p>Like <b>--cherry-pick</b> (see below) but mark equivalent commits with <b>=</b> rather than omitting them, and inequivalent ones with <b>+</b>.</p>
<p><b>--cherry-pick</b></p>
<p>Omit any commit that introduces the same change as another commit on the “other side” when the set of commits are limited with symmetric difference.</p><p>For example, if you have two branches, <b>A</b> and <b>B</b>, a usual way to list all commits on only one side of them is with <b>--left-right</b> (see the example below in the description of the <b>--left-right</b> option). However, it shows the commits that were cherry-picked from the other branch (for example, “3rd on b” may be cherry-picked from branch A). With this option, such pairs of commits are excluded from the output.</p> <p><b>--left-only</b>, <b>--right-only</b></p>
<p>List only commits on the respective side of a symmetric difference, i.e. only those which would be marked &lt; resp. &gt; by <b>--left-right</b>.</p><p>For example, <b>--cherry-pick</b> <b>--right-only</b> <b>A</b><b>...</b><b>B</b> omits those commits from <b>B</b> which are in <b>A</b> or are patch-equivalent to a commit in <b>A</b>. In other words, this lists the <b>+</b> commits from <b>git</b> <b>cherry</b> <b>A</b> <b>B</b>. More precisely, <b>--cherry-pick</b> <b>--right-only</b> <b>--no-merges</b> gives the exact list.</p> <p><b>--cherry</b></p>
<p>A synonym for <b>--right-only</b> <b>--cherry-mark</b> <b>--no-merges</b>; useful to limit the output to the commits on our side and mark those that have been applied to the other side of a forked history with <b>git</b> <b>log</b> <b>--cherry</b> <b>upstream</b><b>...</b><b>mybranch</b>, similar to <b>git</b> <b>cherry</b> <b>upstream</b> <b>mybranch</b>.</p>
<p><b>-g</b>, <b>--walk-reflogs</b></p>
<p>Instead of walking the commit ancestry chain, walk reflog entries from the most recent one to older ones. When this option is used you cannot specify commits to exclude (that is, <b>^</b><i>&lt;commit&gt;</i>, <i>&lt;commit1&gt;</i><b>..</b><i>&lt;commit2&gt;</i>, and <i>&lt;commit1&gt;</i><b>...</b><i>&lt;commit2&gt;</i> notations cannot be used).</p><p>With <b>--pretty</b> format other than <b>oneline</b> and <b>reference</b> (for obvious reasons), this causes the output to have two extra lines of information taken from the reflog. The reflog designator in the output may be shown as <b>ref@</b>{<i>&lt;Nth&gt;</i>} (where <i>&lt;Nth&gt;</i> is the reverse-chronological index in the reflog) or as <b>ref@</b>{<i>&lt;timestamp&gt;</i>} (with the <i>&lt;timestamp&gt;</i> for that entry), depending on a few rules:</p>

<p>1.If the starting point is specified as <b>ref@</b>{<i>&lt;Nth&gt;</i>}, show the index format.</p>

<p>2.If the starting point was specified as <b>ref@</b>{now}, show the timestamp format.</p>

<p>3.If neither was used, but <b>--date</b> was given on the command line, show the timestamp in the format requested by <b>--date</b>.</p>

<p>4.Otherwise, show the index format.</p>
<p>Under <b>--pretty=oneline</b>, the commit message is prefixed with this information on the same line. This option cannot be combined with <b>--reverse</b>. See also <b><a href="/docs/linux/man/1-git-reflog/">git-reflog</a></b>(1).</p>
<p>Under <b>--pretty=reference</b>, this information will not be shown at all.</p> <p><b>--merge</b></p>
<p>Show commits touching conflicted paths in the range <b>HEAD</b><b>...</b><i>&lt;other&gt;</i>, where <i>&lt;other&gt;</i> is the first existing pseudoref in <b>MERGE_HEAD</b>, <b>CHERRY_PICK_HEAD</b>, <b>REVERT_HEAD</b> or <b>REBASE_HEAD</b>. Only works when the index has unmerged entries. This option can be used to show relevant commits when resolving conflicts from a 3-way merge.</p>
<p><b>--boundary</b></p>
<p>Output excluded boundary commits. Boundary commits are prefixed with <b>-</b>.</p>
<p><b>--use-bitmap-index</b></p>
<p>Try to speed up the traversal using the pack bitmap index (if one is available). Note that when traversing with <b>--objects</b>, trees and blobs will not have their associated path printed.</p>
<p><b>--progress=</b><i>&lt;header&gt;</i></p>
<p>Show progress reports on stderr as objects are considered. The <i>&lt;header&gt;</i> text will be printed with each progress update.</p>
<p><b>-z</b></p>
<p>Instead of being newline-delimited, each outputted object and its accompanying metadata is delimited using NUL bytes. Output is printed in the following form:</p> <pre>&lt;OID&gt; NUL [&lt;token&gt;=&lt;value&gt; NUL]...</pre> <p>Additional object metadata, such as object paths or boundary objects, is printed using the <i>&lt;token&gt;</i><b>=</b><i>&lt;value&gt;</i> form. Token values are printed as-is without any encoding/truncation. An OID entry never contains a <i>=</i> character and thus is used to signal the start of a new object record. Examples:</p>
 <pre>&lt;OID&gt; NUL
&lt;OID&gt; NUL path=&lt;path&gt; NUL
&lt;OID&gt; NUL boundary=yes NUL
&lt;OID&gt; NUL missing=yes NUL [&lt;token&gt;=&lt;value&gt; NUL]...</pre> <p>This mode is only compatible with the <b>--objects</b>, <b>--boundary</b>, and <b>--missing</b> output options.</p> <h3>History Simplification</h3>
<p>Sometimes you are only interested in parts of the history, for example the commits modifying a particular &lt;path&gt;. But there are two parts of <i>History Simplification</i>, one part is selecting the commits and the other is how to do it, as there are various strategies to simplify the history.</p>
<p>The following options select the commits to be shown:</p>
<p><i>&lt;paths&gt;</i></p>
<p>Commits modifying the given &lt;paths&gt; are selected.</p>
<p><b>--simplify-by-decoration</b></p>
<p>Commits that are referred by some branch or tag are selected.</p>
<p>Note that extra commits can be shown to give a meaningful history.</p>
<p>The following options affect the way the simplification is performed:</p>
<p><b>Default</b> <b>mode</b></p>
<p>Simplifies the history to the simplest history explaining the final state of the tree. Simplest because it prunes some side branches if the end result is the same (i.e. merging branches with the same content)</p>
<p><b>--show-pulls</b></p>
<p>Include all commits from the default mode, but also any merge commits that are not TREESAME to the first parent but are TREESAME to a later parent. This mode is helpful for showing the merge commits that &quot;first introduced&quot; a change to a branch.</p>
<p><b>--full-history</b></p>
<p>Same as the default mode, but does not prune some history.</p>
<p><b>--dense</b></p>
<p>Only the selected commits are shown, plus some to have a meaningful history.</p>
<p><b>--sparse</b></p>
<p>All commits in the simplified history are shown.</p>
<p><b>--simplify-merges</b></p>
<p>Additional option to <b>--full-history</b> to remove some needless merges from the resulting history, as there are no selected commits contributing to this merge.</p>
<p><b>--ancestry-path</b>[<b>=</b><i>&lt;commit&gt;</i>]</p>
<p>When given a range of commits to display (e.g. <i>&lt;commit1&gt;</i><b>..</b><i>&lt;commit2&gt;</i> or <i>&lt;commit2&gt;</i> <b>^</b><i>&lt;commit1&gt;</i>), and a commit <i>&lt;commit&gt;</i> in that range, only display commits in that range that are ancestors of <i>&lt;commit&gt;</i>, descendants of <i>&lt;commit&gt;</i>, or <i>&lt;commit&gt;</i> itself. If no commit is specified, use <i>&lt;commit1&gt;</i> (the excluded part of the range) as <i>&lt;commit&gt;</i>. Can be passed multiple times; if so, a commit is included if it is any of the commits given or if it is an ancestor or descendant of one of them.</p>
<p>A more detailed explanation follows.</p>
<p>Suppose you specified <b>foo</b> as the <i>&lt;paths&gt;</i>. We shall call commits that modify <b>foo</b> !TREESAME, and the rest TREESAME. (In a diff filtered for <b>foo</b>, they look different and equal, respectively.)</p>
<p>In the following, we will always refer to the same example history to illustrate the differences between simplification settings. We assume that you are filtering for a file <b>foo</b> in this commit graph:</p>
 <pre>          .-A---M---N---O---P---Q
         /     /   /   /   /   /
        I     B   C   D   E   Y
         \   /   /   /   /   /
          `-------------'   X</pre> 
<p>The horizontal line of history A---Q is taken to be the first parent of each merge. The commits are:</p>

<p>•<b>I</b> is the initial commit, in which <b>foo</b> exists with contents <b>asdf</b>, and a file <b>quux</b> exists with contents <b>quux</b>. Initial commits are compared to an empty tree, so <b>I</b> is !TREESAME.</p>

<p>•In <b>A</b>, <b>foo</b> contains just <b>foo</b>.</p>

<p>•<b>B</b> contains the same change as <b>A</b>. Its merge <b>M</b> is trivial and hence TREESAME to all parents.</p>

<p>•<b>C</b> does not change <b>foo</b>, but its merge <b>N</b> changes it to <b>foobar</b>, so it is not TREESAME to any parent.</p>

<p>•<b>D</b> sets <b>foo</b> to <b>baz</b>. Its merge <b>O</b> combines the strings from <b>N</b> and <b>D</b> to <b>foobarbaz</b>; i.e., it is not TREESAME to any parent.</p>

<p>•<b>E</b> changes <b>quux</b> to <b>xyzzy</b>, and its merge <b>P</b> combines the strings to <b>quux</b> <b>xyzzy</b>. <b>P</b> is TREESAME to <b>O</b>, but not to <b>E</b>.</p>

<p>•<b>X</b> is an independent root commit that added a new file <b>side</b>, and <b>Y</b> modified it. <b>Y</b> is TREESAME to <b>X</b>. Its merge <b>Q</b> added <b>side</b> to <b>P</b>, and <b>Q</b> is TREESAME to <b>P</b>, but not to <b>Y</b>.</p>
<p><b>rev-list</b> walks backwards through history, including or excluding commits based on whether <b>--full-history</b> and/or parent rewriting (via <b>--parents</b> or <b>--children</b>) are used. The following settings are available.</p>
<p>Default mode</p>
<p>Commits are included if they are not TREESAME to any parent (though this can be changed, see <b>--sparse</b> below). If the commit was a merge, and it was TREESAME to one parent, follow only that parent. (Even if there are several TREESAME parents, follow only one of them.) Otherwise, follow all parents.</p><p>This results in:</p>
 <pre>          .-A---N---O
         /     /   /
        I---------D</pre> <p>Note how the rule to only follow the TREESAME parent, if one is available, removed <b>B</b> from consideration entirely. <b>C</b> was considered via <b>N</b>, but is TREESAME. Root commits are compared to an empty tree, so <b>I</b> is !TREESAME.</p>
<p>Parent/child relations are only visible with <b>--parents</b>, but that does not affect the commits selected in default mode, so we have shown the parent lines.</p> <p><b>--full-history</b> without parent rewriting</p>
<p>This mode differs from the default in one point: always follow all parents of a merge, even if it is TREESAME to one of them. Even if more than one side of the merge has commits that are included, this does not imply that the merge itself is! In the example, we get</p> <pre>        I  A  B  N  D  O  P  Q</pre> <p><b>M</b> was excluded because it is TREESAME to both parents. <b>E</b>, <b>C</b> and <b>B</b> were all walked, but only <b>B</b> was !TREESAME, so the others do not appear.</p>
<p>Note that without parent rewriting, it is not really possible to talk about the parent/child relationships between the commits, so we show them disconnected.</p> <p><b>--full-history</b> with parent rewriting</p>
<p>Ordinary commits are only included if they are !TREESAME (though this can be changed, see <b>--sparse</b> below).</p><p>Merges are always included. However, their parent list is rewritten: Along each parent, prune away commits that are not included themselves. This results in</p>
 <pre>          .-A---M---N---O---P---Q
         /     /   /   /   /
        I     B   /   D   /
         \   /   /   /   /
          `-------------'</pre> <p>Compare to <b>--full-history</b> without rewriting above. Note that <b>E</b> was pruned away because it is TREESAME, but the parent list of P was rewritten to contain <b>E</b>'s parent <b>I</b>. The same happened for <b>C</b> and <b>N</b>, and <b>X</b>, <b>Y</b> and <b>Q</b>.</p> <p>In addition to the above settings, you can change whether TREESAME affects inclusion:</p>
<p><b>--dense</b></p>
<p>Commits that are walked are included if they are not TREESAME to any parent.</p>
<p><b>--sparse</b></p>
<p>All commits that are walked are included.</p><p>Note that without <b>--full-history</b>, this still simplifies merges: if one of the parents is TREESAME, we follow only that one, so the other sides of the merge are never walked.</p> <p><b>--simplify-merges</b></p>
<p>First, build a history graph in the same way that <b>--full-history</b> with parent rewriting does (see above).</p><p>Then simplify each commit <b>C</b> to its replacement <b>C</b>' in the final history according to the following rules:</p>

<p>•Set <b>C</b>' to <b>C</b>.</p>

<p>•Replace each parent <b>P</b> of <b>C</b>' with its simplification <b>P</b>'. In the process, drop parents that are ancestors of other parents or that are root commits TREESAME to an empty tree, and remove duplicates, but take care to never drop all parents that we are TREESAME to.</p>

<p>•If after this parent rewriting, <b>C</b>' is a root or merge commit (has zero or &gt;1 parents), a boundary commit, or !TREESAME, it remains. Otherwise, it is replaced with its only parent.</p>
<p>The effect of this is best shown by way of comparing to <b>--full-history</b> with parent rewriting. The example turns into:</p>
 <pre>          .-A---M---N---O
         /     /       /
        I     B       D
         \   /       /
          `---------'</pre> <p>Note the major differences in <b>N</b>, <b>P</b>, and <b>Q</b> over <b>--full-history</b>:</p>

<p>•<b>N</b>'s parent list had <b>I</b> removed, because it is an ancestor of the other parent <b>M</b>. Still, <b>N</b> remained because it is !TREESAME.</p>

<p>•<b>P</b>'s parent list similarly had <b>I</b> removed. <b>P</b> was then removed completely, because it had one parent and is TREESAME.</p>

<p>•<b>Q</b>'s parent list had <b>Y</b> simplified to <b>X</b>. <b>X</b> was then removed, because it was a TREESAME root. <b>Q</b> was then removed completely, because it had one parent and is TREESAME.</p> <p>There is another simplification mode available:</p>
<p><b>--ancestry-path</b>[<b>=</b><i>&lt;commit&gt;</i>]</p>
<p>Limit the displayed commits to those which are an ancestor of <i>&lt;commit&gt;</i>, or which are a descendant of <i>&lt;commit&gt;</i>, or are <i>&lt;commit&gt;</i> itself.</p><p>As an example use case, consider the following commit history:</p>
 <pre>            D---E-------F
           /     \       \
          B---C---G---H---I---J
         /                     \
        A-------K---------------L--M</pre> <p>A regular <i>D..M</i> computes the set of commits that are ancestors of <b>M</b>, but excludes the ones that are ancestors of <b>D</b>. This is useful to see what happened to the history leading to <b>M</b> since <b>D</b>, in the sense that &quot;what does <b>M</b> have that did not exist in <b>D</b>&quot;. The result in this example would be all the commits, except <b>A</b> and <b>B</b> (and <b>D</b> itself, of course).</p>
<p>When we want to find out what commits in <b>M</b> are contaminated with the bug introduced by <b>D</b> and need fixing, however, we might want to view only the subset of <b>D</b><b>..</b><b>M</b> that are actually descendants of <b>D</b>, i.e. excluding <b>C</b> and <b>K</b>. This is exactly what the <b>--ancestry-path</b> option does. Applied to the <b>D</b><b>..</b><b>M</b> range, it results in:</p>
 <pre>                E-------F
                 \       \
                  G---H---I---J
                               \
                                L--M</pre> <p>We can also use <b>--ancestry-path=D</b> instead of <b>--ancestry-path</b> which means the same thing when applied to the <b>D</b><b>..</b><b>M</b> range but is just more explicit.</p>
<p>If we instead are interested in a given topic within this range, and all commits affected by that topic, we may only want to view the subset of <b>D</b><b>..</b><b>M</b> which contain that topic in their ancestry path. So, using <b>--ancestry-path=H</b> <b>D</b><b>..</b><b>M</b> for example would result in:</p>
 <pre>                E
                 \
              C---G---H---I---J
                               \
                                L--M</pre> <p>Whereas <b>--ancestry-path=K</b> <b>D</b><b>..</b><b>M</b> would result in</p>
 <pre>                K---------------L--M</pre>  <p>Before discussing another option, <b>--show-pulls</b>, we need to create a new example history.</p>
<p>A common problem users face when looking at simplified history is that a commit they know changed a file somehow does not appear in the file’s simplified history. Let’s demonstrate a new example and show how options such as <b>--full-history</b> and <b>--simplify-merges</b> works in that case:</p>
 <pre>          .-A---M-----C--N---O---P
         /     / \  \  \/   /   /
        I     B   \  R-'`-Z'   /
         \   /     \/         /
          \ /      /\        /
           `---X--'  `---Y--'</pre> 
<p>For this example, suppose <b>I</b> created <b>file.txt</b> which was modified by <b>A</b>, <b>B</b>, and <b>X</b> in different ways. The single-parent commits <b>C</b>, <b>Z</b>, and <b>Y</b> do not change <b>file.txt</b>. The merge commit <b>M</b> was created by resolving the merge conflict to include both changes from <b>A</b> and <b>B</b> and hence is not TREESAME to either. The merge commit <b>R</b>, however, was created by ignoring the contents of <b>file.txt</b> at <b>M</b> and taking only the contents of <b>file.txt</b> at <b>X</b>. Hence, <b>R</b> is TREESAME to <b>X</b> but not <b>M</b>. Finally, the natural merge resolution to create <b>N</b> is to take the contents of <b>file.txt</b> at <b>R</b>, so <b>N</b> is TREESAME to <b>R</b> but not <b>C</b>. The merge commits <b>O</b> and <b>P</b> are TREESAME to their first parents, but not to their second parents, <b>Z</b> and <b>Y</b> respectively.</p>
<p>When using the default mode, <b>N</b> and <b>R</b> both have a TREESAME parent, so those edges are walked and the others are ignored. The resulting history graph is:</p>
 <pre>        I---X</pre> 
<p>When using <b>--full-history</b>, Git walks every edge. This will discover the commits <b>A</b> and <b>B</b> and the merge <b>M</b>, but also will reveal the merge commits <b>O</b> and <b>P</b>. With parent rewriting, the resulting graph is:</p>
 <pre>          .-A---M--------N---O---P
         /     / \  \  \/   /   /
        I     B   \  R-'`--'   /
         \   /     \/         /
          \ /      /\        /
           `---X--'  `------'</pre> 
<p>Here, the merge commits <b>O</b> and <b>P</b> contribute extra noise, as they did not actually contribute a change to <b>file.txt</b>. They only merged a topic that was based on an older version of <b>file.txt</b>. This is a common issue in repositories using a workflow where many contributors work in parallel and merge their topic branches along a single trunk: many unrelated merges appear in the <b>--full-history</b> results.</p>
<p>When using the <b>--simplify-merges</b> option, the commits <b>O</b> and <b>P</b> disappear from the results. This is because the rewritten second parents of <b>O</b> and <b>P</b> are reachable from their first parents. Those edges are removed and then the commits look like single-parent commits that are TREESAME to their parent. This also happens to the commit <b>N</b>, resulting in a history view as follows:</p>
 <pre>          .-A---M--.
         /     /    \
        I     B      R
         \   /      /
          \ /      /
           `---X--'</pre> 
<p>In this view, we see all of the important single-parent changes from <b>A</b>, <b>B</b>, and <b>X</b>. We also see the carefully-resolved merge <b>M</b> and the not-so-carefully-resolved merge <b>R</b>. This is usually enough information to determine why the commits <b>A</b> and <b>B</b> &quot;disappeared&quot; from history in the default view. However, there are a few issues with this approach.</p>
<p>The first issue is performance. Unlike any previous option, the <b>--simplify-merges</b> option requires walking the entire commit history before returning a single result. This can make the option difficult to use for very large repositories.</p>
<p>The second issue is one of auditing. When many contributors are working on the same repository, it is important which merge commits introduced a change into an important branch. The problematic merge <b>R</b> above is not likely to be the merge commit that was used to merge into an important branch. Instead, the merge <b>N</b> was used to merge <b>R</b> and <b>X</b> into the important branch. This commit may have information about why the change <b>X</b> came to override the changes from <b>A</b> and <b>B</b> in its commit message.</p>
<p><b>--show-pulls</b></p>
<p>In addition to the commits shown in the default history, show each merge commit that is not TREESAME to its first parent but is TREESAME to a later parent.</p><p>When a merge commit is included by <b>--show-pulls</b>, the merge is treated as if it &quot;pulled&quot; the change from another branch. When using <b>--show-pulls</b> on this example (and no other options) the resulting graph is:</p>
 <pre>        I---X---R---N</pre> <p>Here, the merge commits <b>R</b> and <b>N</b> are included because they pulled the commits <b>X</b> and <b>R</b> into the base branch, respectively. These merges are the reason the commits <b>A</b> and <b>B</b> do not appear in the default history.</p>
<p>When <b>--show-pulls</b> is paired with <b>--simplify-merges</b>, the graph includes all of the necessary information:</p>
 <pre>          .-A---M--.   N
         /     /    \ /
        I     B      R
         \   /      /
          \ /      /
           `---X--'</pre> <p>Notice that since <b>M</b> is reachable from <b>R</b>, the edge from <b>N</b> to <b>M</b> was simplified away. However, <b>N</b> still appears in the history as an important commit because it &quot;pulled&quot; the change <b>R</b> into the main branch.</p> <p>The <b>--simplify-by-decoration</b> option allows you to view only the big picture of the topology of the history, by omitting commits that are not referenced by tags. Commits are marked as !TREESAME (in other words, kept after history simplification rules described above) if (1) they are referenced by tags, or (2) they change the contents of the paths given on the command line. All other commits are marked as TREESAME (subject to be simplified away).</p> <h3>Bisection Helpers</h3>
<p><b>--bisect</b></p>
<p>Limit output to the one commit object which is roughly halfway between included and excluded commits. Note that the bad bisection ref <b>refs/bisect/bad</b> is added to the included commits (if it exists) and the good bisection refs <b>refs/bisect/good-*</b> are added to the excluded commits (if they exist). Thus, supposing there are no refs in <b>refs/bisect/</b>, if</p> <pre>        $ git rev-list --bisect foo ^bar ^baz</pre> <p>outputs <i>midpoint</i>, the output of the two commands</p>
 <pre>        $ git rev-list foo ^midpoint
        $ git rev-list midpoint ^bar ^baz</pre> <p>would be of roughly the same length. Finding the change which introduces a regression is thus reduced to a binary search: repeatedly generate and test new 'midpoint’s until the commit chain is of length one.</p> <p><b>--bisect-vars</b></p>
<p>This calculates the same as <b>--bisect</b>, except that refs in <b>refs/bisect/</b> are not used, and except that this outputs text ready to be eval’ed by the shell. These lines will assign the name of the midpoint revision to the variable <b>bisect_rev</b>, and the expected number of commits to be tested after <b>bisect_rev</b> is tested to <b>bisect_nr</b>, the expected number of commits to be tested if <b>bisect_rev</b> turns out to be good to <b>bisect_good</b>, the expected number of commits to be tested if <b>bisect_rev</b> turns out to be bad to <b>bisect_bad</b>, and the number of commits we are bisecting right now to <b>bisect_all</b>.</p>
<p><b>--bisect-all</b></p>
<p>This outputs all the commit objects between the included and excluded commits, ordered by their distance to the included and excluded commits. Refs in <b>refs/bisect/</b> are not used. The farthest from them is displayed first. (This is the only one displayed by <b>--bisect</b>.)</p><p>This is useful because it makes it easy to choose a good commit to test when you want to avoid to test some of them for some reason (they may not compile for example).</p>
<p>This option can be used along with <b>--bisect-vars</b>, in this case, after all the sorted commit objects, there will be the same text as if <b>--bisect-vars</b> had been used alone.</p> <h3>Commit Ordering</h3>
<p>By default, the commits are shown in reverse chronological order.</p>
<p><b>--date-order</b></p>
<p>Show no parents before all of its children are shown, but otherwise show commits in the commit timestamp order.</p>
<p><b>--author-date-order</b></p>
<p>Show no parents before all of its children are shown, but otherwise show commits in the author timestamp order.</p>
<p><b>--topo-order</b></p>
<p>Show no parents before all of its children are shown, and avoid showing commits on multiple lines of history intermixed.</p><p>For example, in a commit history like this:</p>
 <pre>    ---1----2----4----7
        \              \
         3----5----6----8---</pre> <p>where the numbers denote the order of commit timestamps, <b>git</b> <b>rev-list</b> and friends with <b>--date-order</b> show the commits in the timestamp order: 8 7 6 5 4 3 2 1.</p>
<p>With <b>--topo-order</b>, they would show 8 6 5 3 7 4 2 1 (or 8 7 4 2 6 5 3 1); some older commits are shown before newer ones in order to avoid showing the commits from two parallel development track mixed together.</p> <p><b>--reverse</b></p>
<p>Output the commits chosen to be shown (see <i>Commit Limiting</i> section above) in reverse order. Cannot be combined with <b>--walk-reflogs</b>.</p> <h3>Object Traversal</h3>
<p>These options are mostly targeted for packing of Git repositories.</p>
<p><b>--objects</b></p>
<p>Print the object IDs of any object referenced by the listed commits. <b>--objects</b> <b>foo</b> <b>^bar</b> thus means &quot;send me all object IDs which I need to download if I have the commit object <b>bar</b> but not <b>foo</b>&quot;. See also <b>--object-names</b> below.</p>
<p><b>--in-commit-order</b></p>
<p>Print tree and blob ids in order of the commits. The tree and blob ids are printed after they are first referenced by a commit.</p>
<p><b>--objects-edge</b></p>
<p>Similar to <b>--objects</b>, but also print the IDs of excluded commits prefixed with a &quot;<b>-</b>&quot; character. This is used by <b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1) to build a “thin” pack, which records objects in deltified form based on objects contained in these excluded commits to reduce network traffic.</p>
<p><b>--objects-edge-aggressive</b></p>
<p>Similar to <b>--objects-edge</b>, but it tries harder to find excluded commits at the cost of increased time. This is used instead of <b>--objects-edge</b> to build “thin” packs for shallow repositories.</p>
<p><b>--indexed-objects</b></p>
<p>Pretend as if all trees and blobs used by the index are listed on the command line. Note that you probably want to use <b>--objects</b>, too.</p>
<p><b>--unpacked</b></p>
<p>Only useful with <b>--objects</b>; print the object IDs that are not in packs.</p>
<p><b>--object-names</b></p>
<p>Only useful with <b>--objects</b>; print the names of the object IDs that are found. This is the default behavior. Note that the &quot;name&quot; of each object is ambiguous, and mostly intended as a hint for packing objects. In particular: no distinction is made between the names of tags, trees, and blobs; path names may be modified to remove newlines; and if an object would appear multiple times with different names, only one name is shown.</p>
<p><b>--no-object-names</b></p>
<p>Only useful with <b>--objects</b>; does not print the names of the object IDs that are found. This inverts <b>--object-names</b>. This flag allows the output to be more easily parsed by commands such as <b><a href="/docs/linux/man/1-git-cat-file/">git-cat-file</a></b>(1).</p>
<p><b>--filter=</b><i>&lt;filter-spec&gt;</i></p>
<p>Only useful with one of the <b>--objects*</b>; omits objects (usually blobs) from the list of printed objects. The <i>&lt;filter-spec&gt;</i> may be one of the following:</p><p>The form <b>--filter=blob:none</b> omits all blobs.</p>
<p>The form <b>--filter=blob:limit=</b><i>&lt;n&gt;</i>[<b>kmg</b>] omits blobs of size at least <i>&lt;n&gt;</i> bytes or units. <i>&lt;n&gt;</i> may be zero. The suffixes <b>k</b>, <b>m</b>, and <b>g</b> can be used to name units in KiB, MiB, or GiB. For example, <b>blob:limit=1k</b> is the same as <i>blob:limit=1024</i>.</p>
<p>The form <b>--filter=object:type=</b>(<b>tag</b>|<b>commit</b>|<b>tree</b>|<b>blob</b>) omits all objects which are not of the requested type. Note that explicitly provided objects ignore filters and are always printed unless <b>--filter-provided-objects</b> is also specified.</p>
<p>The form <b>--filter=sparse:oid=</b><i>&lt;blob-ish&gt;</i> uses a sparse-checkout specification contained in the blob (or blob-expression) <i>&lt;blob-ish&gt;</i> to omit blobs that would not be required for a sparse checkout on the requested refs.</p>
<p>The form <b>--filter=tree:</b><i>&lt;depth&gt;</i> omits all blobs and trees whose depth from the root tree is &gt;= <i>&lt;depth&gt;</i> (minimum depth if an object is located at multiple depths in the commits traversed). <i>&lt;depth&gt;</i>=0 will not include any trees or blobs unless included explicitly in the command-line (or standard input when <b>--stdin</b> is used). <i>&lt;depth&gt;</i>=1 will include only the tree and blobs which are referenced directly by a commit reachable from <i>&lt;commit&gt;</i> or an explicitly-given object. <i>&lt;depth&gt;</i>=2 is like &lt;depth&gt;=1 while also including trees and blobs one more level removed from an explicitly-given commit or tree.</p>
<p>Note that the form <b>--filter=sparse:path=</b><i>&lt;path&gt;</i> that wants to read from an arbitrary path on the filesystem has been dropped for security reasons.</p>
<p>Multiple <b>--filter=</b> flags can be specified to combine filters. Only objects which are accepted by every filter are included.</p>
<p>The form <b>--filter=combine:</b><i>&lt;filter1&gt;</i><b>+</b><i>&lt;filter2&gt;</i><b>+</b><b>...</b><i>&lt;filterN&gt;</i> can also be used to combined several filters, but this is harder than just repeating the <b>--filter</b> flag and is usually not necessary. Filters are joined by <i>+</i> and individual filters are %-encoded (i.e. URL-encoded). Besides the <i>+</i> and <i>%</i> characters, the following characters are reserved and also must be encoded: <b>~</b>!@#$^&amp;*()[]{};&quot;,&lt;&gt;?<b>'`</b> as well as all characters with ASCII code &lt;= <b>0x20</b>, which includes space and newline.</p>
<p>Other arbitrary characters can also be encoded. For instance, <b>combine:tree:3+blob:none</b> and <b>combine:tree%3A3+blob%3Anone</b> are equivalent.</p> <p><b>--no-filter</b></p>
<p>Turn off any previous <b>--filter=</b> argument.</p>
<p><b>--filter-provided-objects</b></p>
<p>Filter the list of explicitly provided objects, which would otherwise always be printed even if they did not match any of the filters. Only useful with <b>--filter=</b>.</p>
<p><b>--filter-print-omitted</b></p>
<p>Only useful with <b>--filter=</b>; prints a list of the objects omitted by the filter. Object IDs are prefixed with a “~” character.</p>
<p><b>--missing=</b><i>&lt;missing-action&gt;</i></p>
<p>A debug option to help with future &quot;partial clone&quot; development. This option specifies how missing objects are handled.</p><p>The form <b>--missing=error</b> requests that rev-list stop with an error if a missing object is encountered. This is the default action.</p>
<p>The form <b>--missing=allow-any</b> will allow object traversal to continue if a missing object is encountered. Missing objects will silently be omitted from the results.</p>
<p>The form <b>--missing=allow-promisor</b> is like <b>allow-any</b>, but will only allow object traversal to continue for EXPECTED promisor missing objects. Unexpected missing objects will raise an error.</p>
<p>The form <b>--missing=print</b> is like <b>allow-any</b>, but will also print a list of the missing objects. Object IDs are prefixed with a “?” character.</p>
<p>The form <b>--missing=print-info</b> is like <b>print</b>, but will also print additional information about the missing object inferred from its containing object. The information is all printed on the same line with the missing object ID in the form: ?<i>&lt;oid&gt;</i> [<i>&lt;token&gt;</i><b>=</b><i>&lt;value&gt;</i>].... The <i>&lt;token&gt;</i><b>=</b><i>&lt;value&gt;</i> pairs containing additional information are separated from each other by a <i>SP</i>. The value is encoded in a token specific fashion, but <i>SP</i> or <i>LF</i> contained in value are always expected to be represented in such a way that the resulting encoded value does not have either of these two problematic bytes. Each <i>&lt;token&gt;</i><b>=</b><i>&lt;value&gt;</i> may be one of the following:</p>

<p>•The <b>path=</b><i>&lt;path&gt;</i> shows the path of the missing object inferred from a containing object. A path containing <i>SP</i> or special characters is enclosed in double-quotes in the C style as needed.</p>

<p>•The <b>type=</b><i>&lt;type&gt;</i> shows the type of the missing object inferred from a containing object.</p>
<p>If some tips passed to the traversal are missing, they will be considered as missing too, and the traversal will ignore them. In case we cannot get their Object ID though, an error will be raised.</p> <p><b>--exclude-promisor-objects</b></p>
<p>(For internal use only.) Prefilter object traversal at promisor boundary. This is used with partial clone. This is stronger than <b>--missing=allow-promisor</b> because it limits the traversal, rather than just silencing errors about missing objects.</p>
<p><b>--no-walk</b>[<b>=</b>(<b>sorted</b>|<b>unsorted</b>)]</p>
<p>Only show the given commits, but do not traverse their ancestors. This has no effect if a range is specified. If the argument <b>unsorted</b> is given, the commits are shown in the order they were given on the command line. Otherwise (if <b>sorted</b> or no argument was given), the commits are shown in reverse chronological order by commit time. Cannot be combined with <b>--graph</b>.</p>
<p><b>--do-walk</b></p>
<p>Overrides a previous <b>--no-walk</b>.</p> <h3>Commit Formatting</h3>
<p>Using these options, <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1) will act similar to the more specialized family of commit log tools: <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1), <b><a href="/docs/linux/man/1-git-show/">git-show</a></b>(1), and <b><a href="/docs/linux/man/1-git-whatchanged/">git-whatchanged</a></b>(1).</p>
<p><b>--pretty</b>[<b>=</b><i>&lt;format&gt;</i>], <b>--format=</b><i>&lt;format&gt;</i></p>
<p>Pretty-print the contents of the commit logs in a given format, where <i>&lt;format&gt;</i> can be one of <b>oneline</b>, <b>short</b>, <b>medium</b>, <b>full</b>, <b>fuller</b>, <b>reference</b>, <b>email</b>, <b>raw</b>, <b>format:</b><i>&lt;string&gt;</i> and <b>tformat:</b><i>&lt;string&gt;</i>. When <i>&lt;format&gt;</i> is none of the above, and has <b>%</b><i>&lt;placeholder&gt;</i> in it, it acts as if <b>--pretty=tformat:</b><i>&lt;format&gt;</i> were given.</p><p>See the &quot;PRETTY FORMATS&quot; section for some additional details for each format. When <b>=</b><i>&lt;format&gt;</i> part is omitted, it defaults to <b>medium</b>.</p>

<p><br/>
<b>Note</b>
<br/>
you can specify the default pretty format in the repository configuration (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p> <p><b>--abbrev-commit</b></p>
<p>Instead of showing the full 40-byte hexadecimal commit object name, show a prefix that names the object uniquely. <b>--abbrev=</b><i>&lt;n&gt;</i> (which also modifies diff output, if it is displayed) option can be used to specify the minimum length of the prefix.</p><p>This should make <b>--pretty=oneline</b> a whole lot more readable for people using 80-column terminals.</p> <p><b>--no-abbrev-commit</b></p>
<p>Show the full 40-byte hexadecimal commit object name. This negates <b>--abbrev-commit</b>, either explicit or implied by other options such as <b>--oneline</b>. It also overrides the <b>log.abbrevCommit</b> variable.</p>
<p><b>--oneline</b></p>
<p>This is a shorthand for <b>--pretty=oneline</b> <b>--abbrev-commit</b> used together.</p>
<p><b>--encoding=</b><i>&lt;encoding&gt;</i></p>
<p>Commit objects record the character encoding used for the log message in their encoding header; this option can be used to tell the command to re-code the commit log message in the encoding preferred by the user. For non plumbing commands this defaults to UTF-8. Note that if an object claims to be encoded in <b>X</b> and we are outputting in <b>X</b>, we will output the object verbatim; this means that invalid sequences in the original commit may be copied to the output. Likewise, if <a href="/docs/linux/man/3-iconv/">iconv</a>(3) fails to convert the commit, we will quietly output the original object verbatim.</p>
<p><b>--expand-tabs=</b><i>&lt;n&gt;</i>, <b>--expand-tabs</b>, <b>--no-expand-tabs</b></p>
<p>Perform a tab expansion (replace each tab with enough spaces to fill to the next display column that is a multiple of <i>&lt;n&gt;</i>) in the log message before showing it in the output. <b>--expand-tabs</b> is a short-hand for <b>--expand-tabs=8</b>, and <b>--no-expand-tabs</b> is a short-hand for <b>--expand-tabs=0</b>, which disables tab expansion.</p><p>By default, tabs are expanded in pretty formats that indent the log message by 4 spaces (i.e. <b>medium</b>, which is the default, <b>full</b>, and <b>fuller</b>).</p> <p><b>--show-signature</b></p>
<p>Check the validity of a signed commit object by passing the signature to <b>gpg</b> <b>--verify</b> and show the output.</p>
<p><b>--relative-date</b></p>
<p>Synonym for <b>--date=relative</b>.</p>
<p><b>--date=</b><i>&lt;format&gt;</i></p>
<p>Only takes effect for dates shown in human-readable format, such as when using <b>--pretty</b>. <b>log.date</b> config variable sets a default value for the log command’s <b>--date</b> option. By default, dates are shown in the original time zone (either committer’s or author’s). If <b>-local</b> is appended to the format (e.g., <b>iso-local</b>), the user’s local time zone is used instead.</p><p><b>--date=relative</b> shows dates relative to the current time, e.g. “2 hours ago”. The <b>-local</b> option has no effect for <b>--date=relative</b>.</p>
<p><b>--date=local</b> is an alias for <b>--date=default-local</b>.</p>
<p><b>--date=iso</b> (or <b>--date=iso8601</b>) shows timestamps in a ISO 8601-like format. The differences to the strict ISO 8601 format are:</p>

<p>•a space instead of the <b>T</b> date/time delimiter</p>

<p>•a space between time and time zone</p>

<p>•no colon between hours and minutes of the time zone</p>
<p><b>--date=iso-strict</b> (or <b>--date=iso8601-strict</b>) shows timestamps in strict ISO 8601 format.</p>
<p><b>--date=rfc</b> (or <b>--date=rfc2822</b>) shows timestamps in RFC 2822 format, often found in email messages.</p>
<p><b>--date=short</b> shows only the date, but not the time, in <b>YYYY-MM-DD</b> format.</p>
<p><b>--date=raw</b> shows the date as seconds since the epoch (1970-01-01 00:00:00 UTC), followed by a space, and then the timezone as an offset from UTC (a <b>+</b> or <b>-</b> with four digits; the first two are hours, and the second two are minutes). I.e., as if the timestamp were formatted with <b>strftime</b>(&quot;%s <b>%z</b>&quot;)). Note that the <b>-local</b> option does not affect the seconds-since-epoch value (which is always measured in UTC), but does switch the accompanying timezone value.</p>
<p><b>--date=human</b> shows the timezone if the timezone does not match the current time-zone, and doesn’t print the whole date if that matches (ie skip printing year for dates that are &quot;this year&quot;, but also skip the whole date itself if it’s in the last few days and we can just say what weekday it was). For older dates the hour and minute is also omitted.</p>
<p><b>--date=unix</b> shows the date as a Unix epoch timestamp (seconds since 1970). As with <b>--raw</b>, this is always in UTC and therefore <b>-local</b> has no effect.</p>
<p><b>--date=format:</b><i>&lt;format&gt;</i> feeds the <i>&lt;format&gt;</i> to your system <b>strftime</b>, except for <b>%s</b>, <b>%z</b>, and <b>%Z</b>, which are handled internally. Use <b>--date=format:%c</b> to show the date in your system locale’s preferred format. See the <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) manual for a complete list of format placeholders. When using <b>-local</b>, the correct syntax is <b>--date=format-local:</b><i>&lt;format&gt;</i>.</p>
<p><b>--date=default</b> is the default format, and is based on <a href="/docs/linux/man/3-ctime/">ctime</a>(3) output. It shows a single line with three-letter day of the week, three-letter month, day-of-month, hour-minute-seconds in &quot;HH:MM:SS&quot; format, followed by 4-digit year, plus timezone information, unless the local time zone is used, e.g. <b>Thu</b> <b>Jan</b> <b>1</b> <b>00:00:00</b> <b>1970</b> <b>+0000</b>.</p> <p><b>--header</b></p>
<p>Print the contents of the commit in raw-format; each record is separated with a NUL character.</p>
<p><b>--no-commit-header</b></p>
<p>Suppress the header line containing &quot;commit&quot; and the object ID printed before the specified format. This has no effect on the built-in formats; only custom formats are affected.</p>
<p><b>--commit-header</b></p>
<p>Overrides a previous <b>--no-commit-header</b>.</p>
<p><b>--parents</b></p>
<p>Print also the parents of the commit (in the form &quot;commit parent...&quot;). Also enables parent rewriting, see <i>History Simplification</i> above.</p>
<p><b>--children</b></p>
<p>Print also the children of the commit (in the form &quot;commit child...&quot;). Also enables parent rewriting, see <i>History Simplification</i> above.</p>
<p><b>--timestamp</b></p>
<p>Print the raw commit timestamp.</p>
<p><b>--left-right</b></p>
<p>Mark which side of a symmetric difference a commit is reachable from. Commits from the left side are prefixed with &lt; and those from the right with &gt;. If combined with <b>--boundary</b>, those commits are prefixed with <b>-</b>.</p><p>For example, if you have this topology:</p>
 <pre>             y---b---b  branch B
            / \ /
           /   .
          /   / \
         o---x---a---a  branch A</pre> <p>you would get an output like this:</p>
 <pre>        $ git rev-list --left-right --boundary --pretty=oneline A...B
        &gt;bbbbbbb... 3rd on b
        &gt;bbbbbbb... 2nd on b
        &lt;aaaaaaa... 3rd on a
        &lt;aaaaaaa... 2nd on a
        -yyyyyyy... 1st on b
        -xxxxxxx... 1st on a</pre>  <p><b>--graph</b></p>
<p>Draw a text-based graphical representation of the commit history on the left hand side of the output. This may cause extra lines to be printed in between commits, in order for the graph history to be drawn properly. Cannot be combined with <b>--no-walk</b>.</p><p>This enables parent rewriting, see <i>History Simplification</i> above.</p>
<p>This implies the <b>--topo-order</b> option by default, but the <b>--date-order</b> option may also be specified.</p> <p><b>--show-linear-break</b>[<b>=</b><i>&lt;barrier&gt;</i>]</p>
<p>When <b>--graph</b> is not used, all history branches are flattened which can make it hard to see that the two consecutive commits do not belong to a linear branch. This option puts a barrier in between them in that case. If <i>&lt;barrier&gt;</i> is specified, it is the string that will be shown instead of the default one.</p>
<p><b>--graph-lane-limit=</b><i>&lt;n&gt;</i></p>
<p>When <b>--graph</b> is used, limit the number of graph lanes to be shown. Lanes over the limit are replaced with a truncation mark <i>~</i>. By default it is set to 0 (no limit), zero and negative values are ignored and treated as no limit.</p>
<p><b>--count</b></p>
<p>Print a number stating how many commits would have been listed, and suppress all other output. When used together with <b>--left-right</b>, instead print the counts for left and right commits, separated by a tab. When used together with <b>--cherry-mark</b>, omit patch equivalent commits from these counts and print the count for equivalent commits separated by a tab.</p> <h2>PRETTY FORMATS</h2>
<p>If the commit is a merge, and if the pretty-format is not <b>oneline</b>, <b>email</b> or <b>raw</b>, an additional line is inserted before the <b>Author:</b> line. This line begins with &quot;Merge: &quot; and the hashes of ancestral commits are printed, separated by spaces. Note that the listed commits may not necessarily be the list of the <i>direct</i> parent commits if you have limited your view of history: for example, if you are only interested in changes related to a certain directory or file.</p>
<p>There are several built-in formats, and you can define additional formats by setting a pretty.&lt;name&gt; config option to either another format name, or a <b>format:</b> string, as described below (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). Here are the details of the built-in formats:</p>
<p><b>oneline</b></p>  <pre><i>&lt;hash&gt;</i> <i>&lt;title-line&gt;</i></pre> <p>This is designed to be as compact as possible.</p> <p><b>short</b></p>  <pre><b>commit</b> <i>&lt;hash&gt;</i>
<b>Author:</b> <i>&lt;author&gt;</i>
    <i>&lt;title-line&gt;</i></pre>  <p><b>medium</b></p>  <pre><b>commit</b> <i>&lt;hash&gt;</i>
<b>Author:</b> <i>&lt;author&gt;</i>
<b>Date:</b>   <i>&lt;author-date&gt;</i>
    <i>&lt;title-line&gt;</i>
    <i>&lt;full-commit-message&gt;</i></pre>  <p><b>full</b></p>  <pre><b>commit</b> <i>&lt;hash&gt;</i>
<b>Author:</b> <i>&lt;author&gt;</i>
<b>Commit:</b> <i>&lt;committer&gt;</i>
    <i>&lt;title-line&gt;</i>
    <i>&lt;full-commit-message&gt;</i></pre>  <p><b>fuller</b></p>  <pre><b>commit</b> <i>&lt;hash&gt;</i>
<b>Author:</b>     <i>&lt;author&gt;</i>
<b>AuthorDate:</b> <i>&lt;author-date&gt;</i>
<b>Commit:</b>     <i>&lt;committer&gt;</i>
<b>CommitDate:</b> <i>&lt;committer-date&gt;</i>
     <i>&lt;title-line&gt;</i>
     <i>&lt;full-commit-message&gt;</i></pre>  <p><b>reference</b></p>  <pre><i>&lt;abbrev-hash&gt;</i> (<i>&lt;title-line&gt;</i><b>,</b> <i>&lt;short-author-date&gt;</i>)</pre> <p>This format is used to refer to another commit in a commit message and is the same as <b>--pretty='format:%C(auto)%h (%s, %ad)'</b>. By default, the date is formatted with <b>--date=short</b> unless another <b>--date</b> option is explicitly specified. As with any <b>format:</b> with format placeholders, its output is not affected by other options like <b>--decorate</b> and <b>--walk-reflogs</b>.</p> <p><b>email</b></p>  <pre><b>From</b> <i>&lt;hash&gt;</i> <i>&lt;date&gt;</i>
<b>From:</b> <i>&lt;author&gt;</i>
<b>Date:</b> <i>&lt;author-date&gt;</i>
<b>Subject:</b> [<b>PATCH</b>] <i>&lt;title-line&gt;</i>
<i>&lt;full-commit-message&gt;</i></pre>  <p><b>mboxrd</b></p>
<p>Like <b>email</b>, but lines in the commit message starting with &quot;From &quot; (preceded by zero or more &quot;&gt;&quot;) are quoted with &quot;&gt;&quot; so they aren’t confused as starting a new commit.</p>
<p><b>raw</b></p>
<p>The <b>raw</b> format shows the entire commit exactly as stored in the commit object. Notably, the hashes are displayed in full, regardless of whether <b>--abbrev</b> or <b>--no-abbrev</b> are used, and <i>parents</i> information show the true parent commits, without taking grafts or history simplification into account. Note that this format affects the way commits are displayed, but not the way the diff is shown e.g. with <b>git</b> <b>log</b> <b>--raw</b>. To get full object names in a raw diff format, use <b>--no-abbrev</b>.</p>
<p><b>format:</b><i>&lt;format-string&gt;</i></p>
<p>The <b>format:</b><i>&lt;format-string&gt;</i> format allows you to specify which information you want to show. It works a little bit like printf format, with the notable exception that you get a newline with <b>%n</b> instead of <b>\n</b>.</p><p>E.g, <i>format:&quot;The author of %h was %an, %ar%nThe title was &gt;&gt;%s&lt;&lt;%n&quot;</i> would show something like this:</p>
 <pre>The author of fe6e0ee was Junio C Hamano, 23 hours ago
The title was &gt;&gt;t4119: test autocomputing -p&lt;n&gt; for traditional diff input.&lt;&lt;</pre> <p>The placeholders are:</p>

<p>•Placeholders that expand to a single literal character:</p><p><b>%n</b></p>
<p>newline</p>
<p><b>%%</b></p>
<p>a raw <b>%</b></p>
<p><b>%x00</b></p>
<p><b>%x</b> followed by two hexadecimal digits is replaced with a byte with the hexadecimal digits' value (we will call this &quot;literal formatting code&quot; in the rest of this document).</p> 
<p>•Placeholders that affect formatting of later placeholders:</p><p><b>%Cred</b></p>
<p>switch color to red</p>
<p><b>%Cgreen</b></p>
<p>switch color to green</p>
<p><b>%Cblue</b></p>
<p>switch color to blue</p>
<p><b>%Creset</b></p>
<p>reset color</p>
<p><b>%C(</b><i>&lt;spec&gt;</i><b>)</b></p>
<p>color specification, as described under Values in the &quot;CONFIGURATION FILE&quot; section of <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1). By default, colors are shown only when enabled for log output (by <b>color.diff</b>, <b>color.ui</b>, or <b>--color</b>, and respecting the <b>auto</b> settings of the former if we are going to a terminal). <b>%C(auto,</b><i>&lt;spec&gt;</i><b>)</b> is accepted as a historical synonym for the default (e.g., <b>%C(auto,red)</b>). Specifying <b>%C(always,</b><i>&lt;spec&gt;</i><b>)</b> will show the colors even when color is not otherwise enabled (though consider just using <b>--color=always</b> to enable color for the whole output, including this format and anything else git might color). <b>auto</b> alone (i.e. <b>%C(auto)</b>) will turn on auto coloring on the next placeholders until the color is switched again.</p>
<p><b>%m</b></p>
<p>left (&lt;), right (&gt;) or boundary (<b>-</b>) mark</p>
<p><b>%w(</b>[<i>&lt;w&gt;</i>[<b>,</b><i>&lt;i1&gt;</i>[<b>,</b><i>&lt;i2&gt;</i>]]]<b>)</b></p>
<p>switch line wrapping, like the <b>-w</b> option of <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1).</p>
<p><b>%&lt;(</b><i>&lt;n&gt;</i>[<b>,</b>(<b>trunc</b>|<b>ltrunc</b>|<b>mtrunc</b>)]<b>)</b></p>
<p>make the next placeholder take at least N column widths, padding spaces on the right if necessary. Optionally truncate (with ellipsis ..) at the left (ltrunc) <b>..</b><b>ft</b>, the middle (mtrunc) <b>mi</b><b>..</b><b>le</b>, or the end (trunc) <b>rig.</b>., if the output is longer than <i>&lt;n&gt;</i> columns. Note 1: that truncating only works correctly with <i>&lt;n&gt;</i> &gt;= 2. Note 2: spaces around the <i>&lt;n&gt;</i> and <i>&lt;m&gt;</i> (see below) values are optional. Note 3: Emojis and other wide characters will take two display columns, which may over-run column boundaries. Note 4: decomposed character combining marks may be misplaced at padding boundaries.</p>
<p><b>%&lt;|(</b><i>&lt;m&gt;</i> <b>)</b></p>
<p>make the next placeholder take at least until <i>&lt;m&gt;</i> th display column, padding spaces on the right if necessary. Use negative <i>&lt;m&gt;</i> values for column positions measured from the right hand edge of the terminal window.</p>
<p><b>%&gt;(</b><i>&lt;n&gt;</i><b>)</b>, <b>%&gt;|(</b><i>&lt;m&gt;</i><b>)</b></p>
<p>similar to <b>%&lt;(</b><i>&lt;n&gt;</i><b>)</b>, <b>%&lt;|(</b><i>&lt;m&gt;</i><b>)</b> respectively, but padding spaces on the left</p>
<p><b>%&gt;&gt;(</b><i>&lt;n&gt;</i><b>)</b>, <b>%&gt;&gt;|(</b><i>&lt;m&gt;</i><b>)</b></p>
<p>similar to <b>%&gt;(</b><i>&lt;n&gt;</i><b>)</b>, <b>%&gt;|(</b><i>&lt;m&gt;</i><b>)</b> respectively, except that if the next placeholder takes more spaces than given and there are spaces on its left, use those spaces</p>
<p><b>%&gt;&lt;(</b><i>&lt;n&gt;</i><b>)</b>, <b>%&gt;&lt;|(</b><i>&lt;m&gt;</i><b>)</b></p>
<p>similar to <b>%&lt;(</b><i>&lt;n&gt;</i><b>)</b>, <b>%&lt;|(</b><i>&lt;m&gt;</i><b>)</b> respectively, but padding both sides (i.e. the text is centered)</p> 
<p>•Placeholders that expand to information extracted from the commit:</p><p><b>%H</b></p>
<p>commit hash</p>
<p><b>%h</b></p>
<p>abbreviated commit hash</p>
<p><b>%T</b></p>
<p>tree hash</p>
<p><b>%t</b></p>
<p>abbreviated tree hash</p>
<p><b>%P</b></p>
<p>parent hashes</p>
<p><b>%p</b></p>
<p>abbreviated parent hashes</p>
<p><b>%an</b></p>
<p>author name</p>
<p><b>%aN</b></p>
<p>author name (respecting .mailmap, see <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) or <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1))</p>
<p><b>%ae</b></p>
<p>author email</p>
<p><b>%aE</b></p>
<p>author email (respecting .mailmap, see <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) or <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1))</p>
<p><b>%al</b></p>
<p>author email local-part (the part before the <b>@</b> sign)</p>
<p><b>%aL</b></p>
<p>author local-part (see <b>%al</b>) respecting .mailmap, see <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) or <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1))</p>
<p><b>%ad</b></p>
<p>author date (format respects --date= option)</p>
<p><b>%aD</b></p>
<p>author date, RFC2822 style</p>
<p><b>%ar</b></p>
<p>author date, relative</p>
<p><b>%at</b></p>
<p>author date, UNIX timestamp</p>
<p><b>%ai</b></p>
<p>author date, ISO 8601-like format</p>
<p><b>%aI</b></p>
<p>author date, strict ISO 8601 format</p>
<p><b>%as</b></p>
<p>author date, short format (<b>YYYY-MM-DD</b>)</p>
<p><b>%ah</b></p>
<p>author date, human style (like the <b>--date=human</b> option of <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1))</p>
<p><b>%cn</b></p>
<p>committer name</p>
<p><b>%cN</b></p>
<p>committer name (respecting .mailmap, see <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) or <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1))</p>
<p><b>%ce</b></p>
<p>committer email</p>
<p><b>%cE</b></p>
<p>committer email (respecting .mailmap, see <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) or <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1))</p>
<p><b>%cl</b></p>
<p>committer email local-part (the part before the <b>@</b> sign)</p>
<p><b>%cL</b></p>
<p>committer local-part (see <b>%cl</b>) respecting .mailmap, see <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) or <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1))</p>
<p><b>%cd</b></p>
<p>committer date (format respects --date= option)</p>
<p><b>%cD</b></p>
<p>committer date, RFC2822 style</p>
<p><b>%cr</b></p>
<p>committer date, relative</p>
<p><b>%ct</b></p>
<p>committer date, UNIX timestamp</p>
<p><b>%ci</b></p>
<p>committer date, ISO 8601-like format</p>
<p><b>%cI</b></p>
<p>committer date, strict ISO 8601 format</p>
<p><b>%cs</b></p>
<p>committer date, short format (<b>YYYY-MM-DD</b>)</p>
<p><b>%ch</b></p>
<p>committer date, human style (like the <b>--date=human</b> option of <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1))</p>
<p><b>%d</b></p>
<p>ref names, like the --decorate option of <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1)</p>
<p><b>%D</b></p>
<p>ref names without the &quot; (&quot;, &quot;)&quot; wrapping.</p>
<p><b>%(count)</b></p>
<p>the number of a patch within a patch series. Used only in <b>--commit-list-format</b> in <b>format-patch</b></p>
<p><b>%(total)</b></p>
<p>the total number of patches in a patch series. Used only in <b>--commit-list-format</b> in <b>format-patch</b></p>
<p><b>%(decorate</b>[<b>:</b><i>&lt;option&gt;</i><b>,</b>...]<b>)</b></p>
<p>ref names with custom decorations. The <b>decorate</b> string may be followed by a colon and zero or more comma-separated options. Option values may contain literal formatting codes. These must be used for commas (<b>%x2C</b>) and closing parentheses (<b>%x29</b>), due to their role in the option syntax.</p><p><b>prefix=</b><i>&lt;value&gt;</i></p>
<p>Shown before the list of ref names. Defaults to &quot; <b>(</b>&quot;.</p>
<p><b>suffix=</b><i>&lt;value&gt;</i></p>
<p>Shown after the list of ref names. Defaults to &quot;<b>)</b>&quot;.</p>
<p><b>separator=</b><i>&lt;value&gt;</i></p>
<p>Shown between ref names. Defaults to &quot;<b>,</b> &quot;.</p>
<p><b>pointer=</b><i>&lt;value&gt;</i></p>
<p>Shown between HEAD and the branch it points to, if any. Defaults to &quot; → &quot;.</p>
<p><b>tag=</b><i>&lt;value&gt;</i></p>
<p>Shown before tag names. Defaults to &quot;<b>tag:</b> &quot;.</p>
<p>For example, to produce decorations with no wrapping or tag annotations, and spaces as separators:</p>  <pre>    %(decorate:prefix=,suffix=,tag=,separator= )</pre> <p><b>%(describe</b>[<b>:</b><i>&lt;option&gt;</i><b>,</b>...]<b>)</b></p>
<p>human-readable name, like <b><a href="/docs/linux/man/1-git-describe/">git-describe</a></b>(1); empty string for undescribable commits. The <b>describe</b> string may be followed by a colon and zero or more comma-separated options. Descriptions can be inconsistent when tags are added or removed at the same time.</p><p><b>tags</b>[<b>=</b><i>&lt;bool-value&gt;</i>]</p>
<p>Instead of only considering annotated tags, consider lightweight tags as well.</p>
<p><b>abbrev=</b><i>&lt;number&gt;</i></p>
<p>Instead of using the default number of hexadecimal digits (which will vary according to the number of objects in the repository with a default of 7) of the abbreviated object name, use <i>&lt;number&gt;</i> digits, or as many digits as needed to form a unique object name.</p>
<p><b>match=</b><i>&lt;pattern&gt;</i></p>
<p>Only consider tags matching the given <b>glob</b>(<b>7</b>) <i>&lt;pattern&gt;</i>, excluding the <b>refs/tags/</b> prefix.</p>
<p><b>exclude=</b><i>&lt;pattern&gt;</i></p>
<p>Do not consider tags matching the given <b>glob</b>(<b>7</b>) <i>&lt;pattern&gt;</i>, excluding the <b>refs/tags/</b> prefix.</p> <p><b>%S</b></p>
<p>ref name given on the command line by which the commit was reached (like <b>git</b> <b>log</b> <b>--source</b>), only works with <b>git</b> <b>log</b></p>
<p><b>%e</b></p>
<p>encoding</p>
<p><b>%s</b></p>
<p>subject</p>
<p><b>%f</b></p>
<p>sanitized subject line, suitable for a filename</p>
<p><b>%b</b></p>
<p>body</p>
<p><b>%B</b></p>
<p>raw body (unwrapped subject and body)</p>
<p><b>%GG</b></p>
<p>raw verification message from GPG for a signed commit</p>
<p><b>%G?</b></p>
<p>show &quot;G&quot; for a good (valid) signature, &quot;B&quot; for a bad signature, &quot;U&quot; for a good signature with unknown validity, &quot;X&quot; for a good signature that has expired, &quot;Y&quot; for a good signature made by an expired key, &quot;R&quot; for a good signature made by a revoked key, &quot;E&quot; if the signature cannot be checked (e.g. missing key) and &quot;N&quot; for no signature</p>
<p><b>%GS</b></p>
<p>show the name of the signer for a signed commit</p>
<p><b>%GK</b></p>
<p>show the key used to sign a signed commit</p>
<p><b>%GF</b></p>
<p>show the fingerprint of the key used to sign a signed commit</p>
<p><b>%GP</b></p>
<p>show the fingerprint of the primary key whose subkey was used to sign a signed commit</p>
<p><b>%GT</b></p>
<p>show the trust level for the key used to sign a signed commit</p>
<p><b>%gD</b></p>
<p>reflog selector, e.g., <b>refs/stash@</b>{1} or <b>refs/stash@</b>{2 <b>minutes</b> <b>ago</b>}; the format follows the rules described for the <b>-g</b> option. The portion before the <b>@</b> is the refname as given on the command line (so <b>git</b> <b>log</b> <b>-g</b> <b>refs/heads/master</b> would yield <b>refs/heads/master@</b>{0}).</p>
<p><b>%gd</b></p>
<p>shortened reflog selector; same as <b>%gD</b>, but the refname portion is shortened for human readability (so <b>refs/heads/master</b> becomes just <b>master</b>).</p>
<p><b>%gn</b></p>
<p>reflog identity name</p>
<p><b>%gN</b></p>
<p>reflog identity name (respecting .mailmap, see <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) or <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1))</p>
<p><b>%ge</b></p>
<p>reflog identity email</p>
<p><b>%gE</b></p>
<p>reflog identity email (respecting .mailmap, see <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) or <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1))</p>
<p><b>%gs</b></p>
<p>reflog subject</p>
<p><b>%(trailers</b>[<b>:</b><i>&lt;option&gt;</i><b>,</b>...]<b>)</b></p>
<p>display the trailers of the body as interpreted by <b><a href="/docs/linux/man/1-git-interpret-trailers/">git-interpret-trailers</a></b>(1). The <b>trailers</b> string may be followed by a colon and zero or more comma-separated options. If any option is provided multiple times, the last occurrence wins.</p><p><b>key=</b><i>&lt;key&gt;</i></p>
<p>only show trailers with specified &lt;key&gt;. Matching is done case-insensitively and trailing colon is optional. If option is given multiple times trailer lines matching any of the keys are shown. This option automatically enables the <b>only</b> option so that non-trailer lines in the trailer block are hidden. If that is not desired it can be disabled with <b>only=false</b>. E.g., <b>%(trailers:key=Reviewed-by)</b> shows trailer lines with key <b>Reviewed-by</b>.</p>
<p><b>only</b>[<b>=</b><i>&lt;bool&gt;</i>]</p>
<p>select whether non-trailer lines from the trailer block should be included.</p>
<p><b>separator=</b><i>&lt;sep&gt;</i></p>
<p>specify the separator inserted between trailer lines. Defaults to a line feed character. The string &lt;sep&gt; may contain the literal formatting codes described above. To use comma as separator one must use <b>%x2C</b> as it would otherwise be parsed as next option. E.g., <b>%(trailers:key=Ticket,separator=%x2C )</b> shows all trailer lines whose key is <b>Ticket</b> separated by a comma and a space.</p>
<p><b>unfold</b>[<b>=</b><i>&lt;bool&gt;</i>]</p>
<p>make it behave as if interpret-trailer’s <b>--unfold</b> option was given. E.g., <b>%(trailers:only,unfold=true)</b> unfolds and shows all trailer lines.</p>
<p><b>keyonly</b>[<b>=</b><i>&lt;bool&gt;</i>]</p>
<p>only show the key part of the trailer.</p>
<p><b>valueonly</b>[<b>=</b><i>&lt;bool&gt;</i>]</p>
<p>only show the value part of the trailer.</p>
<p><b>key_value_separator=</b><i>&lt;sep&gt;</i></p>
<p>specify the separator inserted between the key and value of each trailer. Defaults to &quot;: &quot;. Otherwise it shares the same semantics as <b>separator=</b><i>&lt;sep&gt;</i> above.</p> 

<p><br/>
<b>Note</b>
<br/>
Some placeholders may depend on other options given to the revision traversal engine. For example, the <b>%g*</b> reflog options will insert an empty string unless we are traversing reflog entries (e.g., by <b>git</b> <b>log</b> <b>-g</b>). The <b>%d</b> and <b>%D</b> placeholders will use the &quot;short&quot; decoration format if <b>--decorate</b> was not already provided on the command line.</p>
<p>The boolean options accept an optional value [<b>=</b><i>&lt;bool-value&gt;</i>]. The values taken by <b>--type=bool</b> <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1), like <b>yes</b> and <b>off</b>, are all accepted. Giving a boolean option without <b>=</b><i>&lt;value&gt;</i> is equivalent to giving it with <b>=true</b>.</p><p>If you add a <b>+</b> (plus sign) after <b>%</b> of a placeholder, a line-feed is inserted immediately before the expansion if and only if the placeholder expands to a non-empty string.</p>
<p>If you add a <b>-</b> (minus sign) after <b>%</b> of a placeholder, all consecutive line-feeds immediately preceding the expansion are deleted if and only if the placeholder expands to an empty string.</p>
<p>If you add a ' ' (space) after <b>%</b> of a placeholder, a space is inserted immediately before the expansion if and only if the placeholder expands to a non-empty string.</p> <p><b>tformat:</b></p>
<p>The <b>tformat:</b> format works exactly like <b>format:</b>, except that it provides &quot;terminator&quot; semantics instead of &quot;separator&quot; semantics. In other words, each commit has the message terminator character (usually a newline) appended, rather than a separator placed between entries. This means that the final entry of a single-line format will be properly terminated with a new line, just as the &quot;oneline&quot; format does. For example:</p> <pre>$ git log -2 --pretty=format:%h 4da45bef \
  | perl -pe '$_ .= &quot; -- NO NEWLINE\n&quot; unless /\n/'
4da45be
7134973 -- NO NEWLINE
$ git log -2 --pretty=tformat:%h 4da45bef \
  | perl -pe '$_ .= &quot; -- NO NEWLINE\n&quot; unless /\n/'
4da45be
7134973</pre> <p>In addition, any unrecognized string that has a <b>%</b> in it is interpreted as if it has <b>tformat:</b> in front of it. For example, these two are equivalent:</p>
 <pre>$ git log -2 --pretty=tformat:%h 4da45bef
$ git log -2 --pretty=%h 4da45bef</pre>  <h2>EXAMPLES</h2>
<p>•Print the list of commits reachable from the current branch.</p> <pre>git rev-list HEAD</pre>  
<p>•Print the list of commits on this branch, but not present in the upstream branch.</p> <pre>git rev-list @{upstream}..HEAD</pre>  
<p>•Format commits with their author and commit message (see also the porcelain <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1)).</p> <pre>git rev-list --format=medium HEAD</pre>  
<p>•Format commits along with their diffs (see also the porcelain <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1), which can do this in a single process).</p> <pre>git rev-list HEAD |
git diff-tree --stdin --format=medium -p</pre>  
<p>•Print the list of commits on the current branch that touched any file in the <b>Documentation</b> directory.</p> <pre>git rev-list HEAD -- Documentation/</pre>  
<p>•Print the list of commits authored by you in the past year, on any branch, tag, or other ref.</p> <pre>git rev-list --author=you@example.com --since=1.year.ago --all</pre>  
<p>•Print the list of objects reachable from the current branch (i.e., all commits and the blobs and trees they contain).</p> <pre>git rev-list --objects HEAD</pre>  
<p>•Compare the disk size of all reachable objects, versus those reachable from reflogs, versus the total packed size. This can tell you whether running <b>git</b> <b>repack</b> <b>-ad</b> might reduce the repository size (by dropping unreachable objects), and whether expiring reflogs might help.</p> <pre># reachable objects
git rev-list --disk-usage --objects --all
# plus reflogs
git rev-list --disk-usage --objects --all --reflog
# total disk size used
du -c .git/objects/pack/*.pack .git/objects/??/*
# alternative to du: add up &quot;size&quot; and &quot;size-pack&quot; fields
git count-objects -v</pre>  
<p>•Report the disk size of each branch, not including objects used by the current branch. This can find outliers that are contributing to a bloated repository size (e.g., because somebody accidentally committed large build artifacts).</p> <pre>git for-each-ref --format='%(refname)' |
while read branch
do
        size=$(git rev-list --disk-usage --objects HEAD..$branch)
        echo &quot;$size $branch&quot;
done |
sort -n</pre>  
<p>•Compare the on-disk size of branches in one group of refs, excluding another. If you co-mingle objects from multiple remotes in a single repository, this can show which remotes are contributing to the repository size (taking the size of <b>origin</b> as a baseline).</p> <pre>git rev-list --disk-usage --objects --remotes=$suspect --not --remotes=origin</pre>  <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
