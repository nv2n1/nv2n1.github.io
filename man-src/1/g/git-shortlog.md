---

title: "git-shortlog(1)"
name: "git-shortlog"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-shortlog/"
description: "git-shortlog – Summarize `git log` output"
---

<p>git-shortlog – Summarize `git log` output</p> <h2>SYNOPSIS</h2>
<pre><code>git shortlog [&lt;options&gt;] [&lt;revision-range&gt;] [[--] &lt;path&gt;...]
git log --pretty=short | git shortlog [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Summarizes <b>git</b> <b>log</b> output in a format suitable for inclusion in release announcements. Each commit will be grouped by author and title.</p>
<p>Additionally, &quot;[PATCH]&quot; will be stripped from the commit description.</p>
<p>If no revisions are passed on the command line and either standard input is not a terminal or there is no current branch, <b>git</b> <b>shortlog</b> will output a summary of the log read from standard input, without reference to the current repository.</p> <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--numbered</b></p>
<p>Sort output according to the number of commits per author instead of author alphabetic order.</p>
<p><b>-s</b>, <b>--summary</b></p>
<p>Suppress commit description and provide a commit count summary only.</p>
<p><b>-e</b>, <b>--email</b></p>
<p>Show the email address of each author.</p>
<p><b>--format</b>[<b>=</b><i>&lt;format&gt;</i>]</p>
<p>Instead of the commit subject, use some other information to describe each commit. <i>&lt;format&gt;</i> can be any string accepted by the <b>--format</b> option of <b>git</b> <b>log</b>, such as <i>* [%h] %s</i>. (See the <i>PRETTY FORMATS</i> section of <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1).)</p><p>Each pretty-printed commit will be rewrapped before it is shown.</p> <p><b>--date=</b><i>&lt;format&gt;</i></p>
<p>Show dates formatted according to the given date string. (See the <b>--date</b> option in the <i>Commit Formatting</i> section of <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1)). Useful with <b>--group=format:</b><i>&lt;format&gt;</i>.</p>
<p><b>--group=</b><i>&lt;type&gt;</i></p>
<p>Group commits based on <i>&lt;type&gt;</i>. If no <b>--group</b> option is specified, the default is <b>author</b>. <i>&lt;type&gt;</i> is one of:</p>
<p>•<b>author</b>, commits are grouped by author</p>

<p>•<b>committer</b>, commits are grouped by committer (the same as <b>-c</b>)</p>

<p>•<b>trailer:</b><i>&lt;field&gt;</i>, the <i>&lt;field&gt;</i> is interpreted as a case-insensitive commit message trailer (see <b><a href="/docs/linux/man/1-git-interpret-trailers/">git-interpret-trailers</a></b>(1)). For example, if your project uses <b>Reviewed-by</b> trailers, you might want to see who has been reviewing with <b>git</b> <b>shortlog</b> <b>-ns</b> <b>--group=trailer:reviewed-by</b>.</p><p>Note that commits that do not include the trailer will not be counted. Likewise, commits with multiple trailers (e.g., multiple signoffs) may be counted more than once (but only once per unique trailer value in that commit).</p>
<p>Shortlog will attempt to parse each trailer value as a <b>name</b> <i>&lt;email&gt;</i> identity. If successful, the mailmap is applied and the email is omitted unless the <b>--email</b> option is specified. If the value cannot be parsed as an identity, it will be taken literally and completely.</p> 
<p>•<b>format:</b><i>&lt;format&gt;</i>, any string accepted by the <b>--format</b> option of <b>git</b> <b>log</b>. (See the <i>PRETTY FORMATS</i> section of <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1).)</p>
<p>If <b>--group</b> is specified multiple times, commits are counted under each value (but again, only once per unique value in that commit). For example, <b>git</b> <b>shortlog</b> <b>--group=author</b> <b>--group=trailer:co-authored-by</b> counts both authors and co-authors.</p> <p><b>-c</b>, <b>--committer</b></p>
<p>This is an alias for <b>--group=committer</b>.</p>
<p><b>-w</b>[<i>&lt;width&gt;</i>[<b>,</b><i>&lt;indent1&gt;</i>[<b>,</b><i>&lt;indent2&gt;</i>]]]</p>
<p>Linewrap the output by wrapping each line at <b>width</b>. The first line of each entry is indented by <b>indent1</b> spaces, and the second and subsequent lines are indented by <b>indent2</b> spaces. <b>width</b>, <b>indent1</b>, and <b>indent2</b> default to 76, 6 and 9 respectively.</p><p>If width is <b>0</b> (zero) then indent the lines of the output without wrapping them.</p> <p><i>&lt;revision-range&gt;</i></p>
<p>Show only commits in the specified revision range. When no <i>&lt;revision-range&gt;</i> is specified, it defaults to <b>HEAD</b> (i.e. the whole history leading to the current commit). <b>origin</b><b>..</b><b>HEAD</b> specifies all the commits reachable from the current commit (i.e. <b>HEAD</b>), but not from <b>origin</b>. For a complete list of ways to spell <i>&lt;revision-range&gt;</i>, see the <i>Specifying Ranges</i> section of <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7).</p>
<p>[<b>--</b>] <i>&lt;path&gt;</i>...</p>
<p>Consider only commits that are enough to explain how the files that match the specified paths came to be.</p><p>Paths may need to be prefixed with <b>--</b> to separate them from options or the revision range, when confusion arises.</p> <h3>Commit Limiting</h3>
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
<p><b>--author=</b><i>&lt;pattern&gt;</i>, <b>--committer=</b><i>&lt;pattern&gt;</i></p>
<p>Limit the commits output to ones with author/committer header lines that match the <i>&lt;pattern&gt;</i> regular expression. With more than one <b>--author=</b><i>&lt;pattern&gt;</i>, commits whose author matches any of the <i>&lt;pattern&gt;</i> are chosen (similarly for multiple <b>--committer=</b><i>&lt;pattern&gt;</i>).</p>
<p><b>--grep-reflog=</b><i>&lt;pattern&gt;</i></p>
<p>Limit the commits output to ones with reflog entries that match the <i>&lt;pattern&gt;</i> regular expression. With more than one <b>--grep-reflog</b>, commits whose reflog message matches any of the given patterns are chosen. It is an error to use this option unless <b>--walk-reflogs</b> is in use.</p>
<p><b>--grep=</b><i>&lt;pattern&gt;</i></p>
<p>Limit the commits output to ones with a log message that matches the <i>&lt;pattern&gt;</i> regular expression. With more than one <b>--grep=</b><i>&lt;pattern&gt;</i>, commits whose message matches any of the <i>&lt;pattern&gt;</i> are chosen (but see <b>--all-match</b>).</p><p>When <b>--notes</b> is in effect, the message from the notes is matched as if it were part of the log message.</p> <p><b>--all-match</b></p>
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
<p><b>--bisect</b></p>
<p>Pretend as if the bad bisection ref <b>refs/bisect/bad</b> was listed and as if it was followed by <b>--not</b> and the good bisection refs <b>refs/bisect/good-*</b> on the command line.</p>
<p><b>--stdin</b></p>
<p>In addition to getting arguments from the command line, read them from standard input as well. This accepts commits and pseudo-options like <b>--all</b> and <b>--glob=</b>. When a <b>--</b> separator is seen, the following input is treated as paths and used to limit the result. Flags like <b>--not</b> which are read via standard input are only respected for arguments passed in the same way and will not influence any subsequent command line arguments.</p>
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
<p>Output excluded boundary commits. Boundary commits are prefixed with <b>-</b>.</p> <h3>History Simplification</h3>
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
           `---X--'</pre> <p>Notice that since <b>M</b> is reachable from <b>R</b>, the edge from <b>N</b> to <b>M</b> was simplified away. However, <b>N</b> still appears in the history as an important commit because it &quot;pulled&quot; the change <b>R</b> into the main branch.</p> <p>The <b>--simplify-by-decoration</b> option allows you to view only the big picture of the topology of the history, by omitting commits that are not referenced by tags. Commits are marked as !TREESAME (in other words, kept after history simplification rules described above) if (1) they are referenced by tags, or (2) they change the contents of the paths given on the command line. All other commits are marked as TREESAME (subject to be simplified away).</p> <h2>MAPPING AUTHORS</h2>
<p>See <b><a href="/docs/linux/man/5-gitmailmap/">gitmailmap</a></b>(5).</p>
<p>Note that if <b>git</b> <b>shortlog</b> is run outside of a repository (to process log contents on standard input), it will look for a <b>.mailmap</b> file in the current directory.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
