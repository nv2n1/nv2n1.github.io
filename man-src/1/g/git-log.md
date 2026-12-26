---

title: "git-log(1)"
name: "git-log"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-log/"
description: "git-log – Show commit logs"
---

<p>git-log – Show commit logs</p> <h2>SYNOPSIS</h2>
<pre><code>git log [&lt;options&gt;] [&lt;revision-range&gt;] [[--] &lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Shows the commit logs.</p>
<p>List commits that are reachable by following the <b>parent</b> links from the given commit(s), but exclude commits that are reachable from the one(s) given with a <i>^</i> in front of them. The output is given in reverse chronological order by default.</p>
<p>You can think of this as a set operation. Commits reachable from any of the commits given on the command line form a set, and then commits reachable from any of the ones given with <i>^</i> in front are subtracted from that set. The remaining commits are what comes out in the command’s output. Various other options and paths parameters can be used to further limit the result.</p>
<p>Thus, the following command:</p>
 <pre>$ git log foo bar ^baz</pre> 
<p>means &quot;list all the commits which are reachable from <i>foo</i> or <i>bar</i>, but not from <i>baz</i>&quot;.</p>
<p>A special notation &quot;<i>&lt;commit1&gt;</i><b>..</b><i>&lt;commit2&gt;</i>&quot; can be used as a short-hand for &quot;<b>^</b><i>&lt;commit1&gt;</i> <i>&lt;commit2&gt;</i>&quot;. For example, either of the following may be used interchangeably:</p>
 <pre>$ git log origin..HEAD
$ git log HEAD ^origin</pre> 
<p>Another special notation is &quot;<i>&lt;commit1&gt;</i><b>...</b><i>&lt;commit2&gt;</i>&quot; which is useful for merges. The resulting set of commits is the symmetric difference between the two operands. The following two commands are equivalent:</p>
 <pre>$ git log A B --not $(git merge-base --all A B)
$ git log A...B</pre> 
<p>The command takes options applicable to the <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1) command to control what is shown and how, and options applicable to the <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) command to control how the changes each commit introduces are shown.</p> <h2>OPTIONS</h2>
<p><b>--follow</b></p>
<p>Continue listing the history of a file beyond renames (works only for a single file).</p>
<p><b>--no-decorate</b>, <b>--decorate</b>[<b>=</b>(<b>short</b>|<b>full</b>|<b>auto</b>|<b>no</b>)]</p>
<p>Print out the ref names of any commits that are shown. Possible values are:</p><p><b>short</b></p>
<p>the ref name prefixes <b>refs/heads/</b>, <b>refs/tags/</b> and <b>refs/remotes/</b> are not printed.</p>
<p><b>full</b></p>
<p>the full ref name (including prefix) is printed.</p>
<p><b>auto</b></p>
<p>if the output is going to a terminal, the ref names are shown as if <b>short</b> were given, otherwise no ref names are shown.</p>
<p>The option <b>--decorate</b> is short-hand for <b>--decorate=short</b>. Default to configuration value of <b>log.decorate</b> if configured, otherwise, <b>auto</b>.</p> <p><b>--decorate-refs=</b><i>&lt;pattern&gt;</i>, <b>--decorate-refs-exclude=</b><i>&lt;pattern&gt;</i></p>
<p>For each candidate reference, do not use it for decoration if it matches any of the <i>&lt;pattern&gt;</i> parameters given to <b>--decorate-refs-exclude</b> or if it doesn’t match any of the <i>&lt;pattern&gt;</i> parameters given to <b>--decorate-refs</b>. The <b>log.excludeDecoration</b> config option allows excluding refs from the decorations, but an explicit <b>--decorate-refs</b> pattern will override a match in <b>log.excludeDecoration</b>.</p><p>If none of these options or config settings are given, then references are used as decoration if they match <b>HEAD</b>, <b>refs/heads/</b>, <b>refs/remotes/</b>, <b>refs/stash/</b>, or <b>refs/tags/</b>.</p> <p><b>--clear-decorations</b></p>
<p>When specified, this option clears all previous <b>--decorate-refs</b> or <b>--decorate-refs-exclude</b> options and relaxes the default decoration filter to include all references. This option is assumed if the config value <b>log.initialDecorationSet</b> is set to <b>all</b>.</p>
<p><b>--source</b></p>
<p>Print out the ref name given on the command line by which each commit was reached.</p>
<p><b>--mailmap</b>, <b>--no-mailmap</b>, <b>--use-mailmap</b>, <b>--no-use-mailmap</b></p>
<p>Use mailmap file to map author and committer names and email addresses to canonical real names and email addresses. See <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1).</p>
<p><b>--full-diff</b></p>
<p>Without this flag, <b>git</b> <b>log</b> <b>-p</b> <i>&lt;path&gt;</i>... shows commits that touch the specified paths, and diffs about the same specified paths. With this, the full diff is shown for commits that touch the specified paths; this means that &quot;<i>&lt;path&gt;</i>...&quot; limits only commits, and doesn’t limit diff for those commits.</p><p>Note that this affects all diff-based output types, e.g. those produced by <b>--stat</b>, etc.</p> <p><b>--log-size</b></p>
<p>Include a line <b>log</b> <b>size</b> <i>&lt;number&gt;</i> in the output for each commit, where <i>&lt;number&gt;</i> is the length of that commit’s message in bytes. Intended to speed up tools that read log messages from <b>git</b> <b>log</b> output by allowing them to allocate space in advance.</p>
<p><b>-L</b><i>&lt;start&gt;</i><b>,</b><i>&lt;end&gt;</i><b>:</b><i>&lt;file&gt;</i>, <b>-L:</b><i>&lt;funcname&gt;</i><b>:</b><i>&lt;file&gt;</i></p>
<p>Trace the evolution of the line range given by <i>&lt;start&gt;</i><b>,</b><i>&lt;end&gt;</i>, or by the function name regex <i>&lt;funcname&gt;</i>, within the <i>&lt;file&gt;</i>. You may not give any pathspec limiters. This is currently limited to a walk starting from a single revision, i.e., you may only give zero or one positive revision arguments, and <i>&lt;start&gt;</i> and <i>&lt;end&gt;</i> (or <i>&lt;funcname&gt;</i>) must exist in the starting revision. You can specify this option more than once. Implies <b>--patch</b>. Patch output can be suppressed using <b>--no-patch</b>. Non-patch diff formats <b>--raw</b>, <b>--name-only</b>, <b>--name-status</b>, and <b>--summary</b> are supported. Diff stat formats (<b>--stat</b>, <b>--numstat</b>, <b>--shortstat</b>, <b>--dirstat</b>) are not currently implemented.</p><p>Patch formatting options such as <b>--word-diff</b>, <b>--color-moved</b>, <b>--no-prefix</b>, and whitespace options (<b>-w</b>, <b>-b</b>) are supported, as are pickaxe options (<b>-S</b>, <b>-G</b>) and <b>--diff-filter</b>.</p>
<p><i>&lt;start&gt;</i> and <i>&lt;end&gt;</i> can take one of these forms:</p>

<p>•<i>&lt;number&gt;</i></p><p>If <i>&lt;start&gt;</i> or <i>&lt;end&gt;</i> is a number, it specifies an absolute line number (lines count from 1).</p> 
<p>•<b>/</b><i>&lt;regex&gt;</i><b>/</b></p><p>This form will use the first line matching the given POSIX <i>&lt;regex&gt;</i>. If <i>&lt;start&gt;</i> is a regex, it will search from the end of the previous <b>-L</b> range, if any, otherwise from the start of file. If <i>&lt;start&gt;</i> is <b>^/</b><i>&lt;regex&gt;</i><b>/</b>, it will search from the start of file. If <i>&lt;end&gt;</i> is a regex, it will search starting at the line given by <i>&lt;start&gt;</i>.</p> 
<p>•<b>+</b><i>&lt;offset&gt;</i> or <b>-</b><i>&lt;offset&gt;</i></p><p>This is only valid for <i>&lt;end&gt;</i> and will specify a number of lines before or after the line given by <i>&lt;start&gt;</i>.</p> <p>If <b>:</b><i>&lt;funcname&gt;</i> is given in place of <i>&lt;start&gt;</i> and <i>&lt;end&gt;</i>, it is a regular expression that denotes the range from the first funcname line that matches <i>&lt;funcname&gt;</i>, up to the next funcname line. <b>:</b><i>&lt;funcname&gt;</i> searches from the end of the previous <b>-L</b> range, if any, otherwise from the start of file. <b>^:</b><i>&lt;funcname&gt;</i> searches from the start of file. The function names are determined in the same way as <b>git</b> <b>diff</b> works out patch hunk headers (see <i>Defining a custom hunk-header</i> in <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5)).</p> <p><i>&lt;revision-range&gt;</i></p>
<p>Show only commits in the specified revision range. When no <i>&lt;revision-range&gt;</i> is specified, it defaults to <b>HEAD</b> (i.e. the whole history leading to the current commit). <b>origin</b><b>..</b><b>HEAD</b> specifies all the commits reachable from the current commit (i.e. <b>HEAD</b>), but not from <b>origin</b>. For a complete list of ways to spell <i>&lt;revision-range&gt;</i>, see the <i>Specifying Ranges</i> section of <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7).</p>
<p>[<b>--</b>] <i>&lt;path&gt;</i>...</p>
<p>Show only commits that are enough to explain how the files that match the specified paths came to be. See <i>History Simplification</i> below for details and other simplification modes.</p><p>Paths may need to be prefixed with <b>--</b> to separate them from options or the revision range, when confusion arises.</p> <h3>Commit Limiting</h3>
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
<p>When finding commits to include, follow only the first parent commit upon seeing a merge commit. This option can give a better overview when viewing the evolution of a particular topic branch, because merges into a topic branch tend to be only about adjusting to updated upstream from time to time, and this option allows you to ignore the individual commits brought in to your history by such a merge.</p><p>This option also changes default diff format for merge commits to <b>first-parent</b>, see <b>--diff-merges=first-parent</b> for details.</p> <p><b>--exclude-first-parent-only</b></p>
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
           `---X--'</pre> <p>Notice that since <b>M</b> is reachable from <b>R</b>, the edge from <b>N</b> to <b>M</b> was simplified away. However, <b>N</b> still appears in the history as an important commit because it &quot;pulled&quot; the change <b>R</b> into the main branch.</p> <p>The <b>--simplify-by-decoration</b> option allows you to view only the big picture of the topology of the history, by omitting commits that are not referenced by tags. Commits are marked as !TREESAME (in other words, kept after history simplification rules described above) if (1) they are referenced by tags, or (2) they change the contents of the paths given on the command line. All other commits are marked as TREESAME (subject to be simplified away).</p> <h3>Commit Ordering</h3>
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
<p><b>--no-walk</b>[<b>=</b>(<b>sorted</b>|<b>unsorted</b>)]</p>
<p>Only show the given commits, but do not traverse their ancestors. This has no effect if a range is specified. If the argument <b>unsorted</b> is given, the commits are shown in the order they were given on the command line. Otherwise (if <b>sorted</b> or no argument was given), the commits are shown in reverse chronological order by commit time. Cannot be combined with <b>--graph</b>.</p>
<p><b>--do-walk</b></p>
<p>Overrides a previous <b>--no-walk</b>.</p> <h3>Commit Formatting</h3>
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
<p>Perform a tab expansion (replace each tab with enough spaces to fill to the next display column that is a multiple of <i>&lt;n&gt;</i>) in the log message before showing it in the output. <b>--expand-tabs</b> is a short-hand for <b>--expand-tabs=8</b>, and <b>--no-expand-tabs</b> is a short-hand for <b>--expand-tabs=0</b>, which disables tab expansion.</p><p>By default, tabs are expanded in pretty formats that indent the log message by 4 spaces (i.e. <b>medium</b>, which is the default, <b>full</b>, and <b>fuller</b>).</p> <p><b>--notes</b>[<b>=</b><i>&lt;ref&gt;</i>]</p>
<p>Show the notes (see <b><a href="/docs/linux/man/1-git-notes/">git-notes</a></b>(1)) that annotate the commit, when showing the commit log message. This is the default for <b>git</b> <b>log</b>, <b>git</b> <b>show</b> and <b>git</b> <b>whatchanged</b> commands when there is no <b>--pretty</b>, <b>--format</b>, or <b>--oneline</b> option given on the command line.</p><p>By default, the notes shown are from the notes refs listed in the <b>core.notesRef</b> and <b>notes.displayRef</b> variables (or corresponding environment overrides). See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for more details.</p>
<p>With an optional <i>&lt;ref&gt;</i> argument, use the ref to find the notes to display. The ref can specify the full refname when it begins with <b>refs/notes/</b>; when it begins with <b>notes/</b>, <b>refs/</b> and otherwise <b>refs/notes/</b> is prefixed to form the full name of the ref.</p>
<p>Multiple <b>--notes</b> options can be combined to control which notes are being displayed. Examples: &quot;<b>--notes=foo</b>&quot; will show only notes from <b>refs/notes/foo</b>; &quot;<b>--notes=foo</b> <b>--notes</b>&quot; will show both notes from &quot;refs/notes/foo&quot; and from the default notes ref(s).</p> <p><b>--no-notes</b></p>
<p>Do not show notes. This negates the above <b>--notes</b> option, by resetting the list of notes refs from which notes are shown. Options are parsed in the order given on the command line, so e.g. &quot;<b>--notes</b> <b>--notes=foo</b> <b>--no-notes</b> <b>--notes=bar</b>&quot; will only show notes from <b>refs/notes/bar</b>.</p>
<p><b>--show-notes-by-default</b></p>
<p>Show the default notes unless options for displaying specific notes are given.</p>
<p><b>--show-notes</b>[<b>=</b><i>&lt;ref&gt;</i>], <b>--standard-notes</b>, <b>--no-standard-notes</b></p>
<p>These options are deprecated. Use the above <b>--notes</b>/<b>--no-notes</b> options instead.</p>
<p><b>--show-signature</b></p>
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
<p><b>--date=default</b> is the default format, and is based on <a href="/docs/linux/man/3-ctime/">ctime</a>(3) output. It shows a single line with three-letter day of the week, three-letter month, day-of-month, hour-minute-seconds in &quot;HH:MM:SS&quot; format, followed by 4-digit year, plus timezone information, unless the local time zone is used, e.g. <b>Thu</b> <b>Jan</b> <b>1</b> <b>00:00:00</b> <b>1970</b> <b>+0000</b>.</p> <p><b>--parents</b></p>
<p>Print also the parents of the commit (in the form &quot;commit parent...&quot;). Also enables parent rewriting, see <i>History Simplification</i> above.</p>
<p><b>--children</b></p>
<p>Print also the children of the commit (in the form &quot;commit child...&quot;). Also enables parent rewriting, see <i>History Simplification</i> above.</p>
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
<p>When <b>--graph</b> is used, limit the number of graph lanes to be shown. Lanes over the limit are replaced with a truncation mark <i>~</i>. By default it is set to 0 (no limit), zero and negative values are ignored and treated as no limit.</p> <h2>PRETTY FORMATS</h2>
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
<p><b>%N</b></p>
<p>commit notes</p>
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
$ git log -2 --pretty=%h 4da45bef</pre>  <h2>DIFF FORMATTING</h2>
<p>By default, <b>git</b> <b>log</b> does not generate any diff output. The options below can be used to show the changes made by each commit.</p>
<p>Note that unless one of <b>--diff-merges</b> variants (including short <b>-m</b>, <b>-c</b>, <b>--cc</b>, and <b>--dd</b> options) is explicitly given, merge commits will not show a diff, even if a diff format like <b>--patch</b> is selected, nor will they match search options like <b>-S</b>. The exception is when <b>--first-parent</b> is in use, in which case <b>first-parent</b> is the default format for merge commits.</p>
<p><b>-p</b>, <b>-u</b>, <b>--patch</b></p>
<p>Generate patch (see the section called “GENERATING PATCH TEXT WITH -P”).</p>
<p><b>-s</b>, <b>--no-patch</b></p>
<p>Suppress all output from the diff machinery. Useful for commands like <b>git</b> <b>show</b> that show the patch by default to squelch their output, or to cancel the effect of options like <b>--patch</b>, <b>--stat</b> earlier on the command line in an alias.</p>
<p><b>-m</b></p>
<p>Show diffs for merge commits in the default format. This is similar to <b>--diff-merges=on</b>, except <b>-m</b> will produce no output unless <b>-p</b> is given as well.</p>
<p><b>-c</b></p>
<p>Produce combined diff output for merge commits. Shortcut for <b>--diff-merges=combined</b> <b>-p</b>.</p>
<p><b>--cc</b></p>
<p>Produce dense combined diff output for merge commits. Shortcut for <b>--diff-merges=dense-combined</b> <b>-p</b>.</p>
<p><b>--dd</b></p>
<p>Produce diff with respect to first parent for both merge and regular commits. Shortcut for <b>--diff-merges=first-parent</b> <b>-p</b>.</p>
<p><b>--remerge-diff</b></p>
<p>Produce remerge-diff output for merge commits. Shortcut for <b>--diff-merges=remerge</b> <b>-p</b>.</p>
<p><b>--no-diff-merges</b></p>
<p>Synonym for <b>--diff-merges=off</b>.</p>
<p><b>--diff-merges=</b><i>&lt;format&gt;</i></p>
<p>Specify diff format to be used for merge commits. Default is <b>f</b> unless <b>--first-parent</b> is in use, in which case <b>first-parent</b> is the default.</p><p>The following formats are supported:</p>
<p><b>off</b>, <b>none</b></p>
<p>Disable output of diffs for merge commits. Useful to override implied value.</p>
<p><b>on</b>, <b>m</b></p>
<p>Make diff output for merge commits to be shown in the default format. The default format can be changed using <b>log.diffMerges</b> configuration variable, whose default value is <b>separate</b>.</p>
<p><b>first-parent</b>, <b>1</b></p>
<p>Show full diff with respect to first parent. This is the same format as <b>--patch</b> produces for non-merge commits.</p>
<p><b>separate</b></p>
<p>Show full diff with respect to each of parents. Separate log entry and diff is generated for each parent.</p>
<p><b>combined</b>, <b>c</b></p>
<p>Show differences from each of the parents to the merge result simultaneously instead of showing pairwise diff between a parent and the result one at a time. Furthermore, it lists only files which were modified from all parents.</p>
<p><b>dense-combined</b>, <b>cc</b></p>
<p>Further compress output produced by <b>--diff-merges=combined</b> by omitting uninteresting hunks whose contents in the parents have only two variants and the merge result picks one of them without modification.</p>
<p><b>remerge</b>, <b>r</b></p>
<p>Remerge two-parent merge commits to create a temporary tree object—potentially containing files with conflict markers and such. A diff is then shown between that temporary tree and the actual merge commit.</p>
<p>The output emitted when this option is used is subject to change, and so is its interaction with other options (unless explicitly documented).</p> <p><b>--combined-all-paths</b></p>
<p>Cause combined diffs (used for merge commits) to list the name of the file from all parents. It thus only has effect when <b>--diff-merges=</b>[<b>dense-</b>]<b>combined</b> is in use, and is likely only useful if filename changes are detected (i.e. when either rename or copy detection have been requested).</p>
<p><b>-U</b><i>&lt;n&gt;</i>, <b>--unified=</b><i>&lt;n&gt;</i></p>
<p>Generate diffs with <i>&lt;n&gt;</i> lines of context. The number of context lines defaults to <b>diff.context</b> or 3 if the configuration variable is unset. (<b>-U</b> without <i>&lt;n&gt;</i> is silently accepted as a synonym for <b>-p</b> due to a historical accident). Implies <b>--patch</b>.</p>
<p><b>--output=</b><i>&lt;file&gt;</i></p>
<p>Output to a specific file instead of stdout.</p>
<p><b>--output-indicator-new=</b><i>&lt;char&gt;</i>, <b>--output-indicator-old=</b><i>&lt;char&gt;</i>, <b>--output-indicator-context=</b><i>&lt;char&gt;</i></p>
<p>Specify the character used to indicate new, old or context lines in the generated patch. Normally they are <b>+</b>, <b>-</b> and ' ' respectively.</p>
<p><b>--raw</b></p>
<p>For each commit, show a summary of changes using the raw diff format. See the &quot;RAW OUTPUT FORMAT&quot; section of <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1). This is different from showing the log itself in raw format, which you can achieve with <b>--format=raw</b>.</p>
<p><b>--patch-with-raw</b></p>
<p>Synonym for <b>-p</b> <b>--raw</b>.</p>
<p><b>-t</b></p>
<p>Show the tree objects in the diff output.</p>
<p><b>--indent-heuristic</b></p>
<p>Enable the heuristic that shifts diff hunk boundaries to make patches easier to read. This is the default.</p>
<p><b>--no-indent-heuristic</b></p>
<p>Disable the indent heuristic.</p>
<p><b>--minimal</b></p>
<p>Spend extra time to make sure the smallest possible diff is produced.</p>
<p><b>--patience</b></p>
<p>Generate a diff using the &quot;patience diff&quot; algorithm.</p>
<p><b>--histogram</b></p>
<p>Generate a diff using the &quot;histogram diff&quot; algorithm.</p>
<p><b>--anchored=</b><i>&lt;text&gt;</i></p>
<p>Generate a diff using the &quot;anchored diff&quot; algorithm.</p><p>This option may be specified more than once.</p>
<p>If a line exists in both the source and destination, exists only once, and starts with <i>&lt;text&gt;</i>, this algorithm attempts to prevent it from appearing as a deletion or addition in the output. It uses the &quot;patience diff&quot; algorithm internally.</p> <p><b>--diff-algorithm=</b>(<b>patience</b>|<b>minimal</b>|<b>histogram</b>|<b>myers</b>)</p>
<p>Choose a diff algorithm. The variants are as follows:</p><p><b>default</b>, <b>myers</b></p>
<p>The basic greedy diff algorithm. Currently, this is the default.</p>
<p><b>minimal</b></p>
<p>Spend extra time to make sure the smallest possible diff is produced.</p>
<p><b>patience</b></p>
<p>Use &quot;patience diff&quot; algorithm when generating patches.</p>
<p><b>histogram</b></p>
<p>This algorithm extends the patience algorithm to &quot;support low-occurrence common elements&quot;.</p>
<p>For instance, if you configured the <b>diff.algorithm</b> variable to a non-default value and want to use the default one, then you have to use <b>--diff-algorithm=default</b> option.</p> <p><b>--stat</b>[<b>=</b><i>&lt;width&gt;</i>[<b>,</b><i>&lt;name-width&gt;</i>[<b>,</b><i>&lt;count&gt;</i>]]]</p>
<p>Generate a diffstat. By default, as much space as necessary will be used for the filename part, and the rest for the graph part. Maximum width defaults to terminal width, or 80 columns if not connected to a terminal, and can be overridden by <i>&lt;width&gt;</i>. The width of the filename part can be limited by giving another width <i>&lt;name-width&gt;</i> after a comma or by setting <b>diff.statNameWidth=</b><i>&lt;name-width&gt;</i>. The width of the graph part can be limited by using <b>--stat-graph-width=</b><i>&lt;graph-width&gt;</i> or by setting <b>diff.statGraphWidth=</b><i>&lt;graph-width&gt;</i>. Using <b>--stat</b> or <b>--stat-graph-width</b> affects all commands generating a stat graph, while setting <b>diff.statNameWidth</b> or <b>diff.statGraphWidth</b> does not affect <b>git</b> <b>format-patch</b>. By giving a third parameter <i>&lt;count&gt;</i>, you can limit the output to the first <i>&lt;count&gt;</i> lines, followed by ... if there are more.</p><p>These parameters can also be set individually with <b>--stat-width=</b><i>&lt;width&gt;</i>, <b>--stat-name-width=</b><i>&lt;name-width&gt;</i> and <b>--stat-count=</b><i>&lt;count&gt;</i>.</p> <p><b>--compact-summary</b></p>
<p>Output a condensed summary of extended header information such as file creations or deletions (&quot;new&quot; or &quot;gone&quot;, optionally <b>+l</b> if it’s a symlink) and mode changes (<b>+x</b> or <b>-x</b> for adding or removing executable bit respectively) in diffstat. The information is put between the filename part and the graph part. Implies <b>--stat</b>.</p>
<p><b>--numstat</b></p>
<p>Similar to <b>--stat</b>, but shows number of added and deleted lines in decimal notation and pathname without abbreviation, to make it more machine friendly. For binary files, outputs two <b>-</b> instead of saying <b>0</b> <b>0</b>.</p>
<p><b>--shortstat</b></p>
<p>Output only the last line of the <b>--stat</b> format containing total number of modified files, as well as number of added and deleted lines.</p>
<p><b>-X</b> [<i>&lt;param&gt;</i><b>,</b>...], <b>--dirstat</b>[<b>=</b><i>&lt;param&gt;</i><b>,</b>...]</p>
<p>Output the distribution of relative amount of changes for each sub-directory. The behavior of <b>--dirstat</b> can be customized by passing it a comma separated list of parameters. The defaults are controlled by the <b>diff.dirstat</b> configuration variable (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). The following parameters are available:</p><p><b>changes</b></p>
<p>Compute the dirstat numbers by counting the lines that have been removed from the source, or added to the destination. This ignores the amount of pure code movements within a file. In other words, rearranging lines in a file is not counted as much as other changes. This is the default behavior when no parameter is given.</p>
<p><b>lines</b></p>
<p>Compute the dirstat numbers by doing the regular line-based diff analysis, and summing the removed/added line counts. (For binary files, count 64-byte chunks instead, since binary files have no natural concept of lines). This is a more expensive <b>--dirstat</b> behavior than the <b>changes</b> behavior, but it does count rearranged lines within a file as much as other changes. The resulting output is consistent with what you get from the other <b>--*stat</b> options.</p>
<p><b>files</b></p>
<p>Compute the dirstat numbers by counting the number of files changed. Each changed file counts equally in the dirstat analysis. This is the computationally cheapest <b>--dirstat</b> behavior, since it does not have to look at the file contents at all.</p>
<p><b>cumulative</b></p>
<p>Count changes in a child directory for the parent directory as well. Note that when using <b>cumulative</b>, the sum of the percentages reported may exceed 100%. The default (non-cumulative) behavior can be specified with the <b>noncumulative</b> parameter.</p>
<p><i>&lt;limit&gt;</i></p>
<p>An integer parameter specifies a cut-off percent (3% by default). Directories contributing less than this percentage of the changes are not shown in the output.</p>
<p>Example: The following will count changed files, while ignoring directories with less than 10% of the total amount of changed files, and accumulating child directory counts in the parent directories: <b>--dirstat=files</b>,10,cumulative.</p> <p><b>--cumulative</b></p>
<p>Synonym for <b>--dirstat=cumulative</b>.</p>
<p><b>--dirstat-by-file</b>[<b>=</b><i>&lt;param&gt;</i><b>,</b>...]</p>
<p>Synonym for <b>--dirstat=files</b>,<i>&lt;param&gt;</i><b>,</b>....</p>
<p><b>--summary</b></p>
<p>Output a condensed summary of extended header information such as creations, renames and mode changes.</p>
<p><b>--patch-with-stat</b></p>
<p>Synonym for <b>-p</b> <b>--stat</b>.</p>
<p><b>-z</b></p>
<p>Separate the commits with <i>NUL</i>s instead of newlines.</p><p>Also, when <b>--raw</b> or <b>--numstat</b> has been given, do not munge pathnames and use <i>NUL</i>s as output field terminators.</p>
<p>Without this option, pathnames with &quot;unusual&quot; characters are quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p> <p><b>--name-only</b></p>
<p>Show only the name of each changed file in the post-image tree. The file names are often encoded in UTF-8. For more information see the discussion about encoding in the <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) manual page.</p>
<p><b>--name-status</b></p>
<p>Show only the name(s) and status of each changed file. See the description of the <b>--diff-filter</b> option on what the status letters mean. Just like <b>--name-only</b> the file names are often encoded in UTF-8.</p>
<p><b>--submodule</b>[<b>=</b><i>&lt;format&gt;</i>]</p>
<p>Specify how differences in submodules are shown. When specifying <b>--submodule=short</b> the <b>short</b> format is used. This format just shows the names of the commits at the beginning and end of the range. When <b>--submodule</b> or <b>--submodule=log</b> is specified, the <b>log</b> format is used. This format lists the commits in the range like <b><a href="/docs/linux/man/1-git-submodule/">git-submodule</a></b>(1) <b>summary</b> does. When <b>--submodule=diff</b> is specified, the <b>diff</b> format is used. This format shows an inline diff of the changes in the submodule contents between the commit range. Defaults to <b>diff.submodule</b> or the <b>short</b> format if the config option is unset.</p>
<p><b>--color</b>[<b>=</b><i>&lt;when&gt;</i>]</p>
<p>Show colored diff. <b>--color</b> (i.e. without <b>=</b><i>&lt;when&gt;</i>) is the same as <b>--color=always</b>. <i>&lt;when&gt;</i> can be one of <b>always</b>, <b>never</b>, or <b>auto</b>.</p>
<p><b>--no-color</b></p>
<p>Turn off colored diff. It is the same as <b>--color=never</b>.</p>
<p><b>--color-moved</b>[<b>=</b><i>&lt;mode&gt;</i>]</p>
<p>Moved lines of code are colored differently. The <i>&lt;mode&gt;</i> defaults to <b>no</b> if the option is not given and to <b>zebra</b> if the option with no mode is given. The mode must be one of:</p><p><b>no</b></p>
<p>Moved lines are not highlighted.</p>
<p><b>default</b></p>
<p>Is a synonym for <b>zebra</b>. This may change to a more sensible mode in the future.</p>
<p><b>plain</b></p>
<p>Any line that is added in one location and was removed in another location will be colored with <b>color.diff.newMoved</b>. Similarly <b>color.diff.oldMoved</b> will be used for removed lines that are added somewhere else in the diff. This mode picks up any moved line, but it is not very useful in a review to determine if a block of code was moved without permutation.</p>
<p><b>blocks</b></p>
<p>Blocks of moved text of at least 20 alphanumeric characters are detected greedily. The detected blocks are painted using either the <b>color.diff.</b>(<b>old</b>|<b>new</b>)<b>Moved</b> color. Adjacent blocks cannot be told apart.</p>
<p><b>zebra</b></p>
<p>Blocks of moved text are detected as in <b>blocks</b> mode. The blocks are painted using either the <b>color.diff.</b>(<b>old</b>|<b>new</b>)<b>Moved</b> color or <b>color.diff.</b>(<b>old</b>|<b>new</b>)<b>MovedAlternative</b>. The change between the two colors indicates that a new block was detected.</p>
<p><b>dimmed-zebra</b></p>
<p>Similar to <b>zebra</b>, but additional dimming of uninteresting parts of moved code is performed. The bordering lines of two adjacent blocks are considered interesting, the rest is uninteresting. <b>dimmed_zebra</b> is a deprecated synonym.</p> <p><b>--no-color-moved</b></p>
<p>Turn off move detection. This can be used to override configuration settings. It is the same as <b>--color-moved=no</b>.</p>
<p><b>--color-moved-ws=</b><i>&lt;mode&gt;</i><b>,</b>...</p>
<p>This configures how whitespace is ignored when performing the move detection for <b>--color-moved</b>. These modes can be given as a comma separated list:</p><p><b>no</b></p>
<p>Do not ignore whitespace when performing move detection.</p>
<p><b>ignore-space-at-eol</b></p>
<p>Ignore changes in whitespace at EOL.</p>
<p><b>ignore-space-change</b></p>
<p>Ignore changes in amount of whitespace. This ignores whitespace at line end, and considers all other sequences of one or more whitespace characters to be equivalent.</p>
<p><b>ignore-all-space</b></p>
<p>Ignore whitespace when comparing lines. This ignores differences even if one line has whitespace where the other line has none.</p>
<p><b>allow-indentation-change</b></p>
<p>Initially ignore any whitespace in the move detection, then group the moved code blocks only into a block if the change in whitespace is the same per line. This is incompatible with the other modes.</p> <p><b>--no-color-moved-ws</b></p>
<p>Do not ignore whitespace when performing move detection. This can be used to override configuration settings. It is the same as <b>--color-moved-ws=no</b>.</p>
<p><b>--word-diff</b>[<b>=</b><i>&lt;mode&gt;</i>]</p>
<p>By default, words are delimited by whitespace; see <b>--word-diff-regex</b> below. The <i>&lt;mode&gt;</i> defaults to <b>plain</b>, and must be one of:</p><p><b>color</b></p>
<p>Highlight changed words using only colors. Implies <b>--color</b>.</p>
<p><b>plain</b></p>
<p>Show words as <b>[-removed-]</b> and <b>{</b><b>added</b>}. Makes no attempts to escape the delimiters if they appear in the input, so the output may be ambiguous.</p>
<p><b>porcelain</b></p>
<p>Use a special line-based format intended for script consumption. Added/removed/unchanged runs are printed in the usual unified diff format, starting with a <b>+</b>/<b>-</b>/` ` character at the beginning of the line and extending to the end of the line. Newlines in the input are represented by a tilde <b>~</b> on a line of its own.</p>
<p><b>none</b></p>
<p>Disable word diff again.</p>
<p>Note that despite the name of the first mode, color is used to highlight the changed parts in all modes if enabled.</p>
<p>The <b>--word-diff</b> option operates by taking the same line-by-line diff that is produced without the option and computing word-by-word changes within each hunk. This may produce a larger diff than a dedicated word-diff tool would. If Git acquires a different implementation in the future, the output may change. Note that this is similar to the <b>--diff-algorithm</b> option, which may also change the output.</p> <p><b>--word-diff-regex=</b><i>&lt;regex&gt;</i></p>
<p>Use <i>&lt;regex&gt;</i> to decide what a word is, instead of considering runs of non-whitespace to be a word. Also implies <b>--word-diff</b> unless it was already enabled.</p><p>Every non-overlapping match of the <i>&lt;regex&gt;</i> is considered a word. Anything between these matches is considered whitespace and ignored(!) for the purposes of finding differences. You may want to append |[<b>^</b>[<b>:space:</b>]] to your regular expression to make sure that it matches all non-whitespace characters. A match that contains a newline is silently truncated(!) at the newline.</p>
<p>For example, <b>--word-diff-regex=.</b> will treat each character as a word and, correspondingly, show differences character by character.</p>
<p>The regex can also be set via a diff driver or configuration option, see <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) or <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1). Giving it explicitly overrides any diff driver or configuration setting. Diff drivers override configuration settings.</p> <p><b>--color-words</b>[<b>=</b><i>&lt;regex&gt;</i>]</p>
<p>Equivalent to <b>--word-diff=color</b> plus (if a regex was specified) <b>--word-diff-regex=</b><i>&lt;regex&gt;</i>.</p>
<p><b>--no-renames</b></p>
<p>Turn off rename detection, even when the configuration file gives the default to do so.</p>
<p><b>--rename-empty</b>, <b>--no-rename-empty</b></p>
<p>Whether to use empty blobs as rename source.</p>
<p><b>--check</b></p>
<p>Warn if changes introduce conflict markers or whitespace errors. What are considered whitespace errors is controlled by <b>core.whitespace</b> configuration. By default, trailing whitespaces (including lines that consist solely of whitespaces) and a space character that is immediately followed by a tab character inside the initial indent of the line are considered whitespace errors. Exits with non-zero status if problems are found. Not compatible with <b>--exit-code</b>.</p>
<p><b>--ws-error-highlight=</b><i>&lt;kind&gt;</i></p>
<p>Highlight whitespace errors in the <b>context</b>, <b>old</b> or <b>new</b> lines of the diff. Multiple values are separated by comma, <b>none</b> resets previous values, <b>default</b> reset the list to <b>new</b> and <b>all</b> is a shorthand for <b>old</b>,new,context. When this option is not given, and the configuration variable <b>diff.wsErrorHighlight</b> is not set, only whitespace errors in <b>new</b> lines are highlighted. The whitespace errors are colored with <b>color.diff.whitespace</b>.</p>
<p><b>--full-index</b></p>
<p>Instead of the first handful of characters, show the full pre- and post-image blob object names on the &quot;index&quot; line when generating patch format output.</p>
<p><b>--binary</b></p>
<p>In addition to <b>--full-index</b>, output a binary diff that can be applied with <b>git-apply</b>. Implies <b>--patch</b>.</p>
<p><b>--abbrev</b>[<b>=</b><i>&lt;n&gt;</i>]</p>
<p>Instead of showing the full 40-byte hexadecimal object name in diff-raw format output and diff-tree header lines, show the shortest prefix that is at least <i>&lt;n&gt;</i> hexdigits long that uniquely refers the object. In diff-patch output format, <b>--full-index</b> takes higher precedence, i.e. if <b>--full-index</b> is specified, full blob names will be shown regardless of <b>--abbrev</b>. Non default number of digits can be specified with <b>--abbrev=</b><i>&lt;n&gt;</i>.</p>
<p><b>-B</b>[<i>&lt;n&gt;</i>][<b>/</b><i>&lt;m&gt;</i>], <b>--break-rewrites</b>[<b>=</b>[<i>&lt;n&gt;</i>][<b>/</b><i>&lt;m&gt;</i>]]</p>
<p>Break complete rewrite changes into pairs of delete and create. This serves two purposes:</p><p>It affects the way a change that amounts to a total rewrite of a file not as a series of deletion and insertion mixed together with a very few lines that happen to match textually as the context, but as a single deletion of everything old followed by a single insertion of everything new, and the number <i>&lt;m&gt;</i> controls this aspect of the <b>-B</b> option (defaults to 60%). <b>-B/70%</b> specifies that less than 30% of the original should remain in the result for Git to consider it a total rewrite (i.e. otherwise the resulting patch will be a series of deletion and insertion mixed together with context lines).</p>
<p>When used with <b>-M</b>, a totally-rewritten file is also considered as the source of a rename (usually <b>-M</b> only considers a file that disappeared as the source of a rename), and the number <i>&lt;n&gt;</i> controls this aspect of the <b>-B</b> option (defaults to 50%). <b>-B20%</b> specifies that a change with addition and deletion compared to 20% or more of the file’s size are eligible for being picked up as a possible source of a rename to another file.</p> <p><b>-M</b>[<i>&lt;n&gt;</i>], <b>--find-renames</b>[<b>=</b><i>&lt;n&gt;</i>]</p>
<p>If generating diffs, detect and report renames for each commit. For following files across renames while traversing history, see <b>--follow</b>. If <i>&lt;n&gt;</i> is specified, it is a threshold on the similarity index (i.e. amount of addition/deletions compared to the file’s size). For example, <b>-M90%</b> means Git should consider a delete/add pair to be a rename if more than 90% of the file hasn’t changed. Without a <b>%</b> sign, the number is to be read as a fraction, with a decimal point before it. I.e., <b>-M5</b> becomes 0.5, and is thus the same as <b>-M50%</b>. Similarly, <b>-M05</b> is the same as <b>-M5%</b>. To limit detection to exact renames, use <b>-M100%</b>. The default similarity index is 50%.</p>
<p><b>-C</b>[<i>&lt;n&gt;</i>], <b>--find-copies</b>[<b>=</b><i>&lt;n&gt;</i>]</p>
<p>Detect copies as well as renames. See also <b>--find-copies-harder</b>. If <i>&lt;n&gt;</i> is specified, it has the same meaning as for <b>-M</b><i>&lt;n&gt;</i>.</p>
<p><b>--find-copies-harder</b></p>
<p>For performance reasons, by default, <b>-C</b> option finds copies only if the original file of the copy was modified in the same changeset. This flag makes the command inspect unmodified files as candidates for the source of copy. This is a very expensive operation for large projects, so use it with caution. Giving more than one <b>-C</b> option has the same effect.</p>
<p><b>-D</b>, <b>--irreversible-delete</b></p>
<p>Omit the preimage for deletes, i.e. print only the header but not the diff between the preimage and <b>/dev/null</b>. The resulting patch is not meant to be applied with <b>patch</b> or <b>git</b> <b>apply</b>; this is solely for people who want to just concentrate on reviewing the text after the change. In addition, the output obviously lacks enough information to apply such a patch in reverse, even manually, hence the name of the option.</p><p>When used together with <b>-B</b>, omit also the preimage in the deletion part of a delete/create pair.</p> <p><b>-l</b><i>&lt;num&gt;</i></p>
<p>The <b>-M</b> and <b>-C</b> options involve some preliminary steps that can detect subsets of renames/copies cheaply, followed by an exhaustive fallback portion that compares all remaining unpaired destinations to all relevant sources. (For renames, only remaining unpaired sources are relevant; for copies, all original sources are relevant.) For N sources and destinations, this exhaustive check is O(N^2). This option prevents the exhaustive portion of rename/copy detection from running if the number of source/destination files involved exceeds the specified number. Defaults to <b>diff.renameLimit</b>. Note that a value of 0 is treated as unlimited.</p>
<p><b>--diff-filter=</b>[(<b>A</b>|<b>C</b>|<b>D</b>|<b>M</b>|<b>R</b>|<b>T</b>|<b>U</b>|<b>X</b>|<b>B</b>)<b>...</b>[<b>*</b>]]</p>
<p>Select only files that are Added (<b>A</b>), Copied (<b>C</b>), Deleted (<b>D</b>), Modified (<b>M</b>), Renamed (<b>R</b>), have their type (i.e. regular file, symlink, submodule, ...) changed (<b>T</b>), are Unmerged (<b>U</b>), are Unknown (<b>X</b>), or have had their pairing Broken (<b>B</b>). Any combination of the filter characters (including none) can be used. When <b>*</b> (All-or-none) is added to the combination, all paths are selected if there is any file that matches other criteria in the comparison; if there is no file that matches other criteria, nothing is selected.</p><p>Also, these upper-case letters can be downcased to exclude. E.g. <b>--diff-filter=ad</b> excludes added and deleted paths.</p>
<p>Note that not all diffs can feature all types. For instance, copied and renamed entries cannot appear if detection for those types is disabled.</p> <p><b>-S</b><i>&lt;string&gt;</i></p>
<p>Look for differences that change the number of occurrences of the specified <i>&lt;string&gt;</i> (i.e. addition/deletion) in a file. Intended for the scripter’s use.</p><p>It is useful when you’re looking for an exact block of code (like a struct), and want to know the history of that block since it first came into being: use the feature iteratively to feed the interesting block in the preimage back into <b>-S</b>, and keep going until you get the very first version of the block.</p>
<p>Binary files are searched as well.</p> <p><b>-G</b><i>&lt;regex&gt;</i></p>
<p>Look for differences whose patch text contains added/removed lines that match <i>&lt;regex&gt;</i>.</p><p>To illustrate the difference between <b>-S</b><i>&lt;regex&gt;</i> <b>--pickaxe-regex</b> and <b>-G</b><i>&lt;regex&gt;</i>, consider a commit with the following diff in the same file:</p>
 <pre>+    return frotz(nitfol, two-&gt;ptr, 1, 0);
...
-    hit = frotz(nitfol, mf2.ptr, 1, 0);</pre> <p>While <b>git</b> <b>log</b> <b>-G</b>&quot;frotz\(<b>nitfol</b>&quot; will show this commit, <b>git</b> <b>log</b> <b>-S</b>&quot;frotz\(<b>nitfol</b>&quot; <b>--pickaxe-regex</b> will not (because the number of occurrences of that string did not change).</p>
<p>Unless <b>--text</b> is supplied patches of binary files without a textconv filter will be ignored.</p>
<p>See the <i>pickaxe</i> entry in <b><a href="/docs/linux/man/7-gitdiffcore/">gitdiffcore</a></b>(7) for more information.</p> <p><b>--find-object=</b><i>&lt;object-id&gt;</i></p>
<p>Look for differences that change the number of occurrences of the specified object. Similar to <b>-S</b>, just the argument is different in that it doesn’t search for a specific string but for a specific object id.</p><p>The object can be a blob or a submodule commit. It implies the <b>-t</b> option in <b>git-log</b> to also find trees.</p> <p><b>--pickaxe-all</b></p>
<p>When <b>-S</b> or <b>-G</b> finds a change, show all the changes in that changeset, not just the files that contain the change in <i>&lt;string&gt;</i>.</p>
<p><b>--pickaxe-regex</b></p>
<p>Treat the <i>&lt;string&gt;</i> given to <b>-S</b> as an extended POSIX regular expression to match.</p>
<p><b>-O</b><i>&lt;orderfile&gt;</i></p>
<p>Control the order in which files appear in the output. This overrides the <b>diff.orderFile</b> configuration variable (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). To cancel <b>diff.orderFile</b>, use <b>-O/dev/null</b>.</p><p>The output order is determined by the order of glob patterns in <i>&lt;orderfile&gt;</i>. All files with pathnames that match the first pattern are output first, all files with pathnames that match the second pattern (but not the first) are output next, and so on. All files with pathnames that do not match any pattern are output last, as if there was an implicit match-all pattern at the end of the file. If multiple pathnames have the same rank (they match the same pattern but no earlier patterns), their output order relative to each other is the normal order.</p>
<p><i>&lt;orderfile&gt;</i> is parsed as follows:</p>

<p>•Blank lines are ignored, so they can be used as separators for readability.</p>

<p>•Lines starting with a hash (&quot;#&quot;) are ignored, so they can be used for comments. Add a backslash (&quot;<b>\</b>&quot;) to the beginning of the pattern if it starts with a hash.</p>

<p>•Each other line contains a single pattern.</p>
<p>Patterns have the same syntax and semantics as patterns used for <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3) without the <b>FNM_PATHNAME</b> flag, except a pathname also matches a pattern if removing any number of the final pathname components matches the pattern. For example, the pattern &quot;<b>foo*bar</b>&quot; matches &quot;<b>fooasdfbar</b>&quot; and &quot;<b>foo/bar/baz/asdf</b>&quot; but not &quot;<b>foobarx</b>&quot;.</p> <p><b>--skip-to=</b><i>&lt;file&gt;</i>, <b>--rotate-to=</b><i>&lt;file&gt;</i></p>
<p>Discard the files before the named <i>&lt;file&gt;</i> from the output (i.e. <i>skip to</i>), or move them to the end of the output (i.e. <i>rotate to</i>). These options were invented primarily for the use of the <b>git</b> <b>difftool</b> command, and may not be very useful otherwise.</p>
<p><b>-R</b></p>
<p>Swap two inputs; that is, show differences from index or on-disk file to tree contents.</p>
<p><b>--relative</b>[<b>=</b><i>&lt;path&gt;</i>], <b>--no-relative</b></p>
<p>When run from a subdirectory of the project, it can be told to exclude changes outside the directory and show pathnames relative to it with this option. When you are not in a subdirectory (e.g. in a bare repository), you can name which subdirectory to make the output relative to by giving a <i>&lt;path&gt;</i> as an argument. <b>--no-relative</b> can be used to countermand both <b>diff.relative</b> config option and previous <b>--relative</b>.</p>
<p><b>-a</b>, <b>--text</b></p>
<p>Treat all files as text.</p>
<p><b>--ignore-cr-at-eol</b></p>
<p>Ignore carriage-return at the end of line when doing a comparison.</p>
<p><b>--ignore-space-at-eol</b></p>
<p>Ignore changes in whitespace at EOL.</p>
<p><b>-b</b>, <b>--ignore-space-change</b></p>
<p>Ignore changes in amount of whitespace. This ignores whitespace at line end, and considers all other sequences of one or more whitespace characters to be equivalent.</p>
<p><b>-w</b>, <b>--ignore-all-space</b></p>
<p>Ignore whitespace when comparing lines. This ignores differences even if one line has whitespace where the other line has none.</p>
<p><b>--ignore-blank-lines</b></p>
<p>Ignore changes whose lines are all blank.</p>
<p><b>-I</b><i>&lt;regex&gt;</i>, <b>--ignore-matching-lines=</b><i>&lt;regex&gt;</i></p>
<p>Ignore changes whose all lines match <i>&lt;regex&gt;</i>. This option may be specified more than once.</p>
<p><b>--inter-hunk-context=</b><i>&lt;number&gt;</i></p>
<p>Show the context between diff hunks, up to the specified <i>&lt;number&gt;</i> of lines, thereby fusing hunks that are close to each other. Defaults to <b>diff.interHunkContext</b> or 0 if the config option is unset.</p>
<p><b>-W</b>, <b>--function-context</b></p>
<p>Show whole function as context lines for each change. The function names are determined in the same way as <b>git</b> <b>diff</b> works out patch hunk headers (see &quot;Defining a custom hunk-header&quot; in <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5)).</p>
<p><b>--ext-diff</b></p>
<p>Allow an external diff helper to be executed. If you set an external diff driver with <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5), you need to use this option with <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) and friends.</p>
<p><b>--no-ext-diff</b></p>
<p>Disallow external diff drivers.</p>
<p><b>--textconv</b>, <b>--no-textconv</b></p>
<p>Allow (or disallow) external text conversion filters to be run when comparing binary files. See <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) for details. Because textconv filters are typically a one-way conversion, the resulting diff is suitable for human consumption, but cannot be applied. For this reason, textconv filters are enabled by default only for <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) and <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1), but not for <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1) or diff plumbing commands.</p>
<p><b>--ignore-submodules</b>[<b>=</b>(<b>none</b>|<b>untracked</b>|<b>dirty</b>|<b>all</b>)]</p>
<p>Ignore changes to submodules in the diff generation. <b>all</b> is the default. Using <b>none</b> will consider the submodule modified when it either contains untracked or modified files or its <b>HEAD</b> differs from the commit recorded in the superproject and can be used to override any settings of the <b>ignore</b> option in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) or <b><a href="/docs/linux/man/5-gitmodules/">gitmodules</a></b>(5). When <b>untracked</b> is used submodules are not considered dirty when they only contain untracked content (but they are still scanned for modified content). Using <b>dirty</b> ignores all changes to the work tree of submodules, only changes to the commits stored in the superproject are shown (this was the behavior until 1.7.0). Using <b>all</b> hides all changes to submodules.</p>
<p><b>--src-prefix=</b><i>&lt;prefix&gt;</i></p>
<p>Show the given source <i>&lt;prefix&gt;</i> instead of &quot;a/&quot;.</p>
<p><b>--dst-prefix=</b><i>&lt;prefix&gt;</i></p>
<p>Show the given destination <i>&lt;prefix&gt;</i> instead of &quot;b/&quot;.</p>
<p><b>--no-prefix</b></p>
<p>Do not show any source or destination prefix.</p>
<p><b>--default-prefix</b></p>
<p>Use the default source and destination prefixes (&quot;a/&quot; and &quot;b/&quot;). This overrides configuration variables such as <b>diff.noprefix</b>, <b>diff.srcPrefix</b>, <b>diff.dstPrefix</b>, and <b>diff.mnemonicPrefix</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>
<p><b>--line-prefix=</b><i>&lt;prefix&gt;</i></p>
<p>Prepend an additional <i>&lt;prefix&gt;</i> to every line of output.</p>
<p><b>--ita-invisible-in-index</b></p>
<p>By default entries added by <b>git</b> <b>add</b> <b>-N</b> appear as an existing empty file in <b>git</b> <b>diff</b> and a new file in <b>git</b> <b>diff</b> <b>--cached</b>. This option makes the entry appear as a new file in <b>git</b> <b>diff</b> and non-existent in <b>git</b> <b>diff</b> <b>--cached</b>. This option could be reverted with <b>--ita-visible-in-index</b>. Both options are experimental and could be removed in future.</p>
<p>--max-depth=&lt;depth&gt;</p>
<p>For each pathspec given on command line, descend at most <i>&lt;depth&gt;</i> levels of directories. A value of <b>-1</b> means no limit. Cannot be combined with wildcards in the pathspec. Given a tree containing <b>foo/bar/baz</b>, the following list shows the matches generated by each set of options:</p>
<p>•<b>--max-depth=0</b> <b>--</b> <b>foo</b>: <b>foo</b></p>

<p>•<b>--max-depth=1</b> <b>--</b> <b>foo</b>: <b>foo/bar</b></p>

<p>•<b>--max-depth=1</b> <b>--</b> <b>foo/bar</b>: <b>foo/bar/baz</b></p>

<p>•<b>--max-depth=1</b> <b>--</b> <b>foo</b> <b>foo/bar</b>: <b>foo/bar/baz</b></p>

<p>•<b>--max-depth=2</b> <b>--</b> <b>foo</b>: <b>foo/bar/baz</b></p>
<p>If no pathspec is given, the depth is measured as if all top-level entries were specified. Note that this is different than measuring from the root, in that <b>--max-depth=0</b> would still return <b>foo</b>. This allows you to still limit depth while asking for a subset of the top-level entries.</p>
<p>Note that this option is only supported for diffs between tree objects, not against the index or working tree.</p> <p>For more detailed explanation on these common options, see also <b><a href="/docs/linux/man/7-gitdiffcore/">gitdiffcore</a></b>(7).</p> <h2>GENERATING PATCH TEXT WITH -P</h2>
<p>Running <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1), <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1), <b><a href="/docs/linux/man/1-git-show/">git-show</a></b>(1), <b><a href="/docs/linux/man/1-git-diff-index/">git-diff-index</a></b>(1), <b><a href="/docs/linux/man/1-git-diff-tree/">git-diff-tree</a></b>(1), or <b><a href="/docs/linux/man/1-git-diff-files/">git-diff-files</a></b>(1) with the <b>-p</b> option produces patch text. You can customize the creation of patch text via the <b>GIT_EXTERNAL_DIFF</b> and the <b>GIT_DIFF_OPTS</b> environment variables (see <b><a href="/docs/linux/man/1-git/">git</a></b>(1)), and the <b>diff</b> attribute (see <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5)).</p>
<p>What the <b>-p</b> option produces is slightly different from the traditional diff format:</p>

<p>1.It is preceded by a &quot;git diff&quot; header that looks like this:</p> <pre>diff --git a/file1 b/file2</pre> <p>The <b>a/</b> and <b>b/</b> filenames are the same unless rename/copy is involved. Especially, even for a creation or a deletion, <b>/dev/null</b> is <i>not</i> used in place of the <b>a/</b> or <b>b/</b> filenames.</p>
<p>When a rename/copy is involved, <b>file1</b> and <b>file2</b> show the name of the source file of the rename/copy and the name of the file that the rename/copy produces, respectively.</p> 
<p>2.It is followed by one or more extended header lines:</p> <pre><b>old</b> <b>mode</b> <i>&lt;mode&gt;</i>
<b>new</b> <b>mode</b> <i>&lt;mode&gt;</i>
<b>deleted</b> <b>file</b> <b>mode</b> <i>&lt;mode&gt;</i>
<b>new</b> <b>file</b> <b>mode</b> <i>&lt;mode&gt;</i>
<b>copy</b> <b>from</b> <i>&lt;path&gt;</i>
<b>copy</b> <b>to</b> <i>&lt;path&gt;</i>
<b>rename</b> <b>from</b> <i>&lt;path&gt;</i>
<b>rename</b> <b>to</b> <i>&lt;path&gt;</i>
<b>similarity</b> <b>index</b> <i>&lt;number&gt;</i>
<b>dissimilarity</b> <b>index</b> <i>&lt;number&gt;</i>
<b>index</b> <i>&lt;hash&gt;</i><b>..</b><i>&lt;hash&gt;</i> <i>&lt;mode&gt;</i></pre> <p>File modes <i>&lt;mode&gt;</i> are printed as 6-digit octal numbers including the file type and file permission bits.</p>
<p>Path names in extended headers do not include the <b>a/</b> and <b>b/</b> prefixes.</p>
<p>The similarity index is the percentage of unchanged lines, and the dissimilarity index is the percentage of changed lines. It is a rounded down integer, followed by a percent sign. The similarity index value of 100% is thus reserved for two equal files, while 100% dissimilarity means that no line from the old file made it into the new one.</p>
<p>The index line includes the blob object names before and after the change. The <i>&lt;mode&gt;</i> is included if the file mode does not change; otherwise, separate lines indicate the old and the new mode.</p> 
<p>3.Pathnames with &quot;unusual&quot; characters are quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>

<p>4.All the <b>file1</b> files in the output refer to files before the commit, and all the <b>file2</b> files refer to files after the commit. It is incorrect to apply each change to each file sequentially. For example, this patch will swap a and b:</p> <pre>diff --git a/a b/b
rename from a
rename to b
diff --git a/b b/a
rename from b
rename to a</pre> 
<p>5.Hunk headers mention the name of the function to which the hunk applies. See &quot;Defining a custom hunk-header&quot; in <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) for details of how to tailor this to specific languages.</p> <h2>COMBINED DIFF FORMAT</h2>
<p>Any diff-generating command can take the <b>-c</b> or <b>--cc</b> option to produce a <i>combined diff</i> when showing a merge. This is the default format when showing merges with <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) or <b><a href="/docs/linux/man/1-git-show/">git-show</a></b>(1). Note also that you can give suitable <b>--diff-merges</b> option to any of these commands to force generation of diffs in a specific format.</p>
<p>A &quot;combined diff&quot; format looks like this:</p>
 <pre>diff --combined describe.c
index fabadb8,cc95eb0..4866510
--- a/describe.c
+++ b/describe.c
@@@ -98,20 -98,12 +98,20 @@@
        return (a_date &gt; b_date) ? -1 : (a_date == b_date) ? 0 : 1;
  }
- static void describe(char *arg)
 -static void describe(struct commit *cmit, int last_one)
++static void describe(char *arg, int last_one)
  {
 +      unsigned char sha1[20];
 +      struct commit *cmit;
        struct commit_list *list;
        static int initialized = 0;
        struct commit_name *n;
 +      if (get_sha1(arg, sha1) &lt; 0)
 +              usage(describe_usage);
 +      cmit = lookup_commit_reference(sha1);
 +      if (!cmit)
 +              usage(describe_usage);
 +
        if (!initialized) {
                initialized = 1;
                for_each_ref(get_name);</pre> 

<p>1.It is preceded by a &quot;git diff&quot; header, that looks like this (when the <b>-c</b> option is used):</p> <pre>diff --combined file</pre> <p>or like this (when the <b>--cc</b> option is used):</p>
 <pre>diff --cc file</pre> 
<p>2.It is followed by one or more extended header lines (this example shows a merge with two parents):</p> <pre><b>index</b> <i>&lt;hash&gt;</i><b>,</b><i>&lt;hash&gt;</i><b>..</b><i>&lt;hash&gt;</i>
<b>mode</b> <i>&lt;mode&gt;</i><b>,</b><i>&lt;mode&gt;</i><b>..</b><i>&lt;mode&gt;</i>
<b>new</b> <b>file</b> <b>mode</b> <i>&lt;mode&gt;</i>
<b>deleted</b> <b>file</b> <b>mode</b> <i>&lt;mode&gt;</i><b>,</b><i>&lt;mode&gt;</i></pre> <p>The <b>mode</b> <i>&lt;mode&gt;</i><b>,</b><i>&lt;mode&gt;</i><b>..</b><i>&lt;mode&gt;</i> line appears only if at least one of the &lt;mode&gt; is different from the rest. Extended headers with information about detected content movement (renames and copying detection) are designed to work with the diff of two <i>&lt;tree-ish&gt;</i> and are not used by combined diff format.</p> 
<p>3.It is followed by a two-line from-file/to-file header:</p> <pre>--- a/file
+++ b/file</pre> <p>Similar to the two-line header for the traditional <i>unified</i> diff format, <b>/dev/null</b> is used to signal created or deleted files.</p>
<p>However, if the --combined-all-paths option is provided, instead of a two-line from-file/to-file, you get an N+1 line from-file/to-file header, where N is the number of parents in the merge commit:</p>
 <pre>--- a/file
--- a/file
--- a/file
+++ b/file</pre> <p>This extended format can be useful if rename or copy detection is active, to allow you to see the original name of the file in different parents.</p> 
<p>4.Chunk header format is modified to prevent people from accidentally feeding it to <b>patch</b> <b>-p1</b>. Combined diff format was created for review of merge commit changes, and was not meant to be applied. The change is similar to the change in the extended <i>index</i> header:</p> <pre>@@@ &lt;from-file-range&gt; &lt;from-file-range&gt; &lt;to-file-range&gt; @@@</pre> <p>There are (number of parents + 1) <b>@</b> characters in the chunk header for combined diff format.</p> <p>Unlike the traditional <i>unified</i> diff format, which shows two files A and B with a single column that has <b>-</b> (minus — appears in A but removed in B), <b>+</b> (plus — missing in A but added to B), or &quot; &quot; (space — unchanged) prefix, this format compares two or more files file1, file2,... with one file X, and shows how X differs from each of fileN. One column for each of fileN is prepended to the output line to note how X’s line is different from it.</p>
<p>A <b>-</b> character in the column N means that the line appears in fileN but it does not appear in the result. A <b>+</b> character in the column N means that the line appears in the result, and fileN does not have that line (in other words, the line was added, from the point of view of that parent).</p>
<p>In the above example output, the function signature was changed from both files (hence two <b>-</b> removals from both file1 and file2, plus <b>++</b> to mean one line that was added does not appear in either file1 or file2). Also, eight other lines are the same from file1 but do not appear in file2 (hence prefixed with <b>+</b>).</p>
<p>When shown by <b>git</b> <b>diff-tree</b> <b>-c</b>, it compares the parents of a merge commit with the merge result (i.e. file1..fileN are the parents). When shown by <b>git</b> <b>diff-files</b> <b>-c</b>, it compares the two unresolved merge parents with the working tree file (i.e. file1 is stage 2 aka &quot;our version&quot;, file2 is stage 3 aka &quot;their version&quot;).</p> <h2>EXAMPLES</h2>
<p><b>git</b> <b>log</b> <b>--no-merges</b></p>
<p>Show the whole commit history, but skip any merges</p>
<p><b>git</b> <b>log</b> <b>v2.6.12</b><b>..</b> <b>include/scsi</b> <b>drivers/scsi</b></p>
<p>Show all commits since version <i>v2.6.12</i> that changed any file in the <b>include/scsi</b> or <b>drivers/scsi</b> subdirectories</p>
<p><b>git</b> <b>log</b> <b>--since=</b>&quot;2 <b>weeks</b> <b>ago</b>&quot; <b>--</b> <b>gitk</b></p>
<p>Show the changes during the last two weeks to the file <b>gitk</b>. The <b>--</b> is necessary to avoid confusion with the <b>branch</b> named <b>gitk</b></p>
<p><b>git</b> <b>log</b> <b>--name-status</b> <b>release</b><b>..</b><b>test</b></p>
<p>Show the commits that are in the &quot;<b>test</b>&quot; branch but not yet in the &quot;<b>release</b>&quot; branch, along with the list of paths each commit modifies.</p>
<p><b>git</b> <b>log</b> <b>--follow</b> <b>builtin/rev-list.c</b></p>
<p>Shows the commits that changed <b>builtin/rev-list.c</b>, including those commits that occurred before the file was given its present name.</p>
<p><b>git</b> <b>log</b> <b>--branches</b> <b>--not</b> <b>--remotes=origin</b></p>
<p>Shows all commits that are in any of local branches but not in any of remote-tracking branches for <b>origin</b> (what you have that origin doesn’t).</p>
<p><b>git</b> <b>log</b> <b>master</b> <b>--not</b> <b>--remotes=*/master</b></p>
<p>Shows all commits that are in local master but not in any remote repository master branches.</p>
<p><b>git</b> <b>log</b> <b>-p</b> <b>-m</b> <b>--first-parent</b></p>
<p>Shows the history including change diffs, but only from the “main branch” perspective, skipping commits that come from merged branches, and showing full diffs of changes introduced by the merges. This makes sense only when following a strict policy of merging all topic branches when staying on a single integration branch.</p>
<p><b>git</b> <b>log</b> <b>-L</b> '/int <b>main/</b>',/^}/:main.c</p>
<p>Shows how the function <b>main</b>() in the file <b>main.c</b> evolved over time.</p>
<p><b>git</b> <b>log</b> <b>-3</b></p>
<p>Limits the number of commits to show to 3.</p> <h2>DISCUSSION</h2>
<p>Git is to some extent character encoding agnostic.</p>

<p>•The contents of the blob objects are uninterpreted sequences of bytes. There is no encoding translation at the core level.</p>

<p>•Path names are encoded in UTF-8 normalization form C. This applies to tree objects, the index file, ref names, as well as path names in command line arguments, environment variables and config files (<b>.git/config</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)), <b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5), <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) and <b><a href="/docs/linux/man/5-gitmodules/">gitmodules</a></b>(5)).</p><p>Note that Git at the core level treats path names simply as sequences of non-NUL bytes, there are no path name encoding conversions (except on Mac and Windows). Therefore, using non-ASCII path names will mostly work even on platforms and file systems that use legacy extended ASCII encodings. However, repositories created on such systems will not work properly on UTF-8-based systems (e.g. Linux, Mac, Windows) and vice versa. Additionally, many Git-based tools simply assume path names to be UTF-8 and will fail to display other encodings correctly.</p> 
<p>•Commit log messages are typically encoded in UTF-8, but other extended ASCII encodings are also supported. This includes ISO-8859-x, CP125x and many others, but <i>not</i> UTF-16/32, EBCDIC and CJK multi-byte encodings (GBK, Shift-JIS, Big5, EUC-x, CP9xx etc.).</p>
<p>Although we encourage that the commit log messages are encoded in UTF-8, both the core and Git Porcelain are designed not to force UTF-8 on projects. If all participants of a particular project find it more convenient to use legacy encodings, Git does not forbid it. However, there are a few things to keep in mind.</p>

<p>1.<b>git</b> <b>commit</b> and <b>git</b> <b>commit-tree</b> issue a warning if the commit log message given to it does not look like a valid UTF-8 string, unless you explicitly say your project uses a legacy encoding. The way to say this is to have <b>i18n.commitEncoding</b> in <b>.git/config</b> file, like this:</p> <pre>[i18n]
        commitEncoding = ISO-8859-1</pre> <p>Commit objects created with the above setting record the value of <b>i18n.commitEncoding</b> in their <b>encoding</b> header. This is to help other people who look at them later. Lack of this header implies that the commit log message is encoded in UTF-8.</p> 
<p>2.<b>git</b> <b>log</b>, <b>git</b> <b>show</b>, <b>git</b> <b>blame</b> and friends look at the <b>encoding</b> header of a commit object, and try to re-code the log message into UTF-8 unless otherwise specified. You can specify the desired output encoding with <b>i18n.logOutputEncoding</b> in <b>.git/config</b> file, like this:</p> <pre>[i18n]
        logOutputEncoding = ISO-8859-1</pre> <p>If you do not have this configuration variable, the value of <b>i18n.commitEncoding</b> is used instead.</p> <p>Note that we deliberately chose not to re-code the commit log message when a commit is made to force UTF-8 at the commit object level, because re-coding to UTF-8 is not necessarily a reversible operation.</p> <h2>CONFIGURATION</h2>
<p>See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for core variables and <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) for settings related to diff generation.</p>
<p><b>format.pretty</b></p>
<p>Default for the <b>--format</b> option. (See <i>Pretty Formats</i> above.) Defaults to <b>medium</b>.</p>
<p><b>i18n.logOutputEncoding</b></p>
<p>Encoding to use when displaying logs. (See <i>Discussion</i> above.) Defaults to the value of <b>i18n.commitEncoding</b> if set, and UTF-8 otherwise.</p>
<p>Everything above this line in this section isn’t included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content that follows is the same as what’s found there:</p>
<p><b>log.abbrevCommit</b></p>
<p>If <b>true</b>, make <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1), <b><a href="/docs/linux/man/1-git-show/">git-show</a></b>(1), and <b><a href="/docs/linux/man/1-git-whatchanged/">git-whatchanged</a></b>(1) assume <b>--abbrev-commit</b>. You may override this option with <b>--no-abbrev-commit</b>.</p>
<p><b>log.date</b></p>
<p>Set the default date-time mode for the <b>log</b> command. Setting a value for log.date is similar to using <b>git</b> <b>log</b>'s <b>--date</b> option. See <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) for details.</p><p>If the format is set to &quot;auto:foo&quot; and the pager is in use, format &quot;foo&quot; will be used for the date format. Otherwise, &quot;default&quot; will be used.</p> <p><b>log.decorate</b></p>
<p>Print out the ref names of any commits that are shown by the log command. Possible values are:</p><p><b>short</b></p>
<p>the ref name prefixes <b>refs/heads/</b>, <b>refs/tags/</b> and <b>refs/remotes/</b> are not printed.</p>
<p><b>full</b></p>
<p>the full ref name (including prefix) are printed.</p>
<p><b>auto</b></p>
<p>if the output is going to a terminal, the ref names are shown as if <b>short</b> were given, otherwise no ref names are shown.</p>
<p>This is the same as the <b>--decorate</b> option of the <b>git</b> <b>log</b>.</p> <p><b>log.initialDecorationSet</b></p>
<p>By default, <b>git</b> <b>log</b> only shows decorations for certain known ref namespaces. If <i>all</i> is specified, then show all refs as decorations.</p>
<p><b>log.excludeDecoration</b></p>
<p>Exclude the specified patterns from the log decorations. This is similar to the <b>--decorate-refs-exclude</b> command-line option, but the config option can be overridden by the <b>--decorate-refs</b> option.</p>
<p><b>log.diffMerges</b></p>
<p>Set diff format to be used when <b>--diff-merges=on</b> is specified, see <b>--diff-merges</b> in <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) for details. Defaults to <b>separate</b>.</p>
<p><b>log.follow</b></p>
<p>If <b>true</b>, <b>git</b> <b>log</b> will act as if the <b>--follow</b> option was used when a single &lt;path&gt; is given. This has the same limitations as <b>--follow</b>, i.e. it cannot be used to follow multiple files and does not work well on non-linear history.</p>
<p><b>log.graphColors</b></p>
<p>A list of colors, separated by commas, that can be used to draw history lines in <b>git</b> <b>log</b> <b>--graph</b>.</p>
<p><b>log.showRoot</b></p>
<p>If true, the initial commit will be shown as a big creation event. This is equivalent to a diff against an empty tree. Tools like <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) or <b><a href="/docs/linux/man/1-git-whatchanged/">git-whatchanged</a></b>(1), which normally hide the root commit will now show it. True by default.</p>
<p><b>log.showSignature</b></p>
<p>If true, makes <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1), <b><a href="/docs/linux/man/1-git-show/">git-show</a></b>(1), and <b><a href="/docs/linux/man/1-git-whatchanged/">git-whatchanged</a></b>(1) assume <b>--show-signature</b>.</p>
<p><b>log.mailmap</b></p>
<p>If true, makes <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1), <b><a href="/docs/linux/man/1-git-show/">git-show</a></b>(1), and <b><a href="/docs/linux/man/1-git-whatchanged/">git-whatchanged</a></b>(1) assume <b>--use-mailmap</b>, otherwise assume <b>--no-use-mailmap</b>. True by default.</p>
<p><b>notes.mergeStrategy</b></p>
<p>Which merge strategy to choose by default when resolving notes conflicts. Must be one of <b>manual</b>, <b>ours</b>, <b>theirs</b>, <b>union</b>, or <b>cat_sort_uniq</b>. Defaults to <b>manual</b>. See the &quot;NOTES MERGE STRATEGIES&quot; section of <b><a href="/docs/linux/man/1-git-notes/">git-notes</a></b>(1) for more information on each strategy.</p><p>This setting can be overridden by passing the <b>--strategy</b> option to <b><a href="/docs/linux/man/1-git-notes/">git-notes</a></b>(1).</p> <p><b>notes.</b><i>&lt;name&gt;</i><b>.mergeStrategy</b></p>
<p>Which merge strategy to choose when doing a notes merge into <b>refs/notes/</b><i>&lt;name&gt;</i>. This overrides the more general <b>notes.mergeStrategy</b>. See the &quot;NOTES MERGE STRATEGIES&quot; section in <b><a href="/docs/linux/man/1-git-notes/">git-notes</a></b>(1) for more information on the available strategies.</p>
<p><b>notes.displayRef</b></p>
<p>Which ref (or refs, if a glob or specified more than once), in addition to the default set by <b>core.notesRef</b> or <b>GIT_NOTES_REF</b>, to read notes from when showing commit messages with the <b>git</b> <b>log</b> family of commands.</p><p>This setting can be overridden with the <b>GIT_NOTES_DISPLAY_REF</b> environment variable, which must be a colon separated list of refs or globs.</p>
<p>A warning will be issued for refs that do not exist, but a glob that does not match any refs is silently ignored.</p>
<p>This setting can be disabled by the <b>--no-notes</b> option to the <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) family of commands, or by the <b>--notes=</b><i>&lt;ref&gt;</i> option accepted by those commands.</p>
<p>The effective value of <b>core.notesRef</b> (possibly overridden by <b>GIT_NOTES_REF</b>) is also implicitly added to the list of refs to be displayed.</p> <p><b>notes.rewrite.</b><i>&lt;command&gt;</i></p>
<p>When rewriting commits with <i>&lt;command&gt;</i> (currently <b>amend</b> or <b>rebase</b>), if this variable is <b>false</b>, git will not copy notes from the original to the rewritten commit. Defaults to <b>true</b>. See also <b>notes.rewriteRef</b> below.</p><p>This setting can be overridden with the <b>GIT_NOTES_REWRITE_REF</b> environment variable, which must be a colon separated list of refs or globs.</p> <p><b>notes.rewriteMode</b></p>
<p>When copying notes during a rewrite (see the <b>notes.rewrite.</b><i>&lt;command&gt;</i> option), determines what to do if the target commit already has a note. Must be one of <b>overwrite</b>, <b>concatenate</b>, <b>cat_sort_uniq</b>, or <b>ignore</b>. Defaults to <b>concatenate</b>.</p><p>This setting can be overridden with the <b>GIT_NOTES_REWRITE_MODE</b> environment variable.</p> <p><b>notes.rewriteRef</b></p>
<p>When copying notes during a rewrite, specifies the (fully qualified) ref whose notes should be copied. May be a glob, in which case notes in all matching refs will be copied. You may also specify this configuration several times.</p><p>Does not have a default value; you must configure this variable to enable note rewriting. Set it to <b>refs/notes/commits</b> to enable rewriting for the default commit notes.</p>
<p>Can be overridden with the <b>GIT_NOTES_REWRITE_REF</b> environment variable. See <b>notes.rewrite.</b><i>&lt;command&gt;</i> above for a further description of its format.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
