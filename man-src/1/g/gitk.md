---

title: "gitk(1)"
name: "gitk"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitk/"
description: "gitk – The Git repository browser"
---

<p>gitk – The Git repository browser</p> <h2>SYNOPSIS</h2>
<pre><code>gitk [&lt;options&gt;] [&lt;revision-range&gt;] [--] [&lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Displays changes in a repository or a selected set of commits. This includes visualizing the commit graph, showing information related to each commit, and the files in the trees of each revision.</p> <h2>OPTIONS</h2>
<p>To control which revisions to show, gitk supports most options applicable to the <i>git rev-list</i> command. It also supports a few options applicable to the <i>git diff-*</i> commands to control how the changes each commit introduces are shown. Finally, it supports some gitk-specific options.</p>
<p>gitk generally only understands options with arguments in the <i>stuck</i> form (see <b><a href="/docs/linux/man/7-gitcli/">gitcli</a></b>(7)) due to limitations in the command-line parser.</p> <h3>rev-list options and arguments</h3>
<p>This manual page describes only the most frequently used options. See <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1) for a complete list.</p>
<p>--all</p>
<p>Show all refs (branches, tags, etc.).</p>
<p>--branches[=&lt;pattern&gt;], --tags[=&lt;pattern&gt;], --remotes[=&lt;pattern&gt;]</p>
<p>Pretend as if all the branches (tags, remote branches, resp.) are listed on the command line as <i>&lt;commit&gt;</i>. If <i>&lt;pattern&gt;</i> is given, limit refs to ones matching given shell glob. If pattern lacks <i>?</i>, <i>*</i>, or <i>[</i>, <i>/*</i> at the end is implied.</p>
<p>--since=&lt;date&gt;</p>
<p>Show commits more recent than a specific date.</p>
<p>--until=&lt;date&gt;</p>
<p>Show commits older than a specific date.</p>
<p>--date-order</p>
<p>Sort commits by date when possible.</p>
<p>--merge</p>
<p>After an attempt to merge stops with conflicts, show the commits on the history between two branches (i.e. the HEAD and the MERGE_HEAD) that modify the conflicted files and do not exist on all the heads being merged.</p>
<p>--left-right</p>
<p>Mark which side of a symmetric difference a commit is reachable from. Commits from the left side are prefixed with a &lt; symbol and those from the right with a &gt; symbol.</p>
<p>--full-history</p>
<p>When filtering history with <i>&lt;path&gt;...</i>, does not prune some history. (See &quot;History simplification&quot; in <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) for a more detailed explanation.)</p>
<p>--simplify-merges</p>
<p>Additional option to <b>--full-history</b> to remove some needless merges from the resulting history, as there are no selected commits contributing to this merge. (See &quot;History simplification&quot; in <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) for a more detailed explanation.)</p>
<p>--ancestry-path</p>
<p>When given a range of commits to display (e.g. <i>commit1..commit2</i> or <i>commit2 ^commit1</i>), only display commits that exist directly on the ancestry chain between the <i>commit1</i> and <i>commit2</i>, i.e. commits that are both descendants of <i>commit1</i>, and ancestors of <i>commit2</i>. (See &quot;History simplification&quot; in <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) for a more detailed explanation.)</p>
<p><b>-L</b><i>&lt;start&gt;</i><b>,</b><i>&lt;end&gt;</i><b>:</b><i>&lt;file&gt;</i>, <b>-L:</b><i>&lt;funcname&gt;</i><b>:</b><i>&lt;file&gt;</i></p>
<p>Trace the evolution of the line range given by <i>&lt;start&gt;</i><b>,</b><i>&lt;end&gt;</i>, or by the function name regex <i>&lt;funcname&gt;</i>, within the <i>&lt;file&gt;</i>. You may not give any pathspec limiters. This is currently limited to a walk starting from a single revision, i.e., you may only give zero or one positive revision arguments, and <i>&lt;start&gt;</i> and <i>&lt;end&gt;</i> (or <i>&lt;funcname&gt;</i>) must exist in the starting revision. You can specify this option more than once. Implies <b>--patch</b>. Patch output can be suppressed using <b>--no-patch</b>. Non-patch diff formats <b>--raw</b>, <b>--name-only</b>, <b>--name-status</b>, and <b>--summary</b> are supported. Diff stat formats (<b>--stat</b>, <b>--numstat</b>, <b>--shortstat</b>, <b>--dirstat</b>) are not currently implemented.</p><p>Patch formatting options such as <b>--word-diff</b>, <b>--color-moved</b>, <b>--no-prefix</b>, and whitespace options (<b>-w</b>, <b>-b</b>) are supported, as are pickaxe options (<b>-S</b>, <b>-G</b>) and <b>--diff-filter</b>.</p>
<p><i>&lt;start&gt;</i> and <i>&lt;end&gt;</i> can take one of these forms:</p>

<p>•<i>&lt;number&gt;</i></p><p>If <i>&lt;start&gt;</i> or <i>&lt;end&gt;</i> is a number, it specifies an absolute line number (lines count from 1).</p> 
<p>•<b>/</b><i>&lt;regex&gt;</i><b>/</b></p><p>This form will use the first line matching the given POSIX <i>&lt;regex&gt;</i>. If <i>&lt;start&gt;</i> is a regex, it will search from the end of the previous <b>-L</b> range, if any, otherwise from the start of file. If <i>&lt;start&gt;</i> is <b>^/</b><i>&lt;regex&gt;</i><b>/</b>, it will search from the start of file. If <i>&lt;end&gt;</i> is a regex, it will search starting at the line given by <i>&lt;start&gt;</i>.</p> 
<p>•<b>+</b><i>&lt;offset&gt;</i> or <b>-</b><i>&lt;offset&gt;</i></p><p>This is only valid for <i>&lt;end&gt;</i> and will specify a number of lines before or after the line given by <i>&lt;start&gt;</i>.</p> <p>If <b>:</b><i>&lt;funcname&gt;</i> is given in place of <i>&lt;start&gt;</i> and <i>&lt;end&gt;</i>, it is a regular expression that denotes the range from the first funcname line that matches <i>&lt;funcname&gt;</i>, up to the next funcname line. <b>:</b><i>&lt;funcname&gt;</i> searches from the end of the previous <b>-L</b> range, if any, otherwise from the start of file. <b>^:</b><i>&lt;funcname&gt;</i> searches from the start of file. The function names are determined in the same way as <b>git</b> <b>diff</b> works out patch hunk headers (see <i>Defining a custom hunk-header</i> in <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5)).</p> <p>&lt;revision range&gt;</p>
<p>Limit the revisions to show. This can be either a single revision meaning show from the given revision and back, or it can be a range in the form &quot;<i>&lt;from&gt;</i>..<i>&lt;to&gt;</i>&quot; to show all revisions between <i>&lt;from&gt;</i> and back to <i>&lt;to&gt;</i>. Note, more advanced revision selection can be applied. For a more complete list of ways to spell object names, see <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7).</p>
<p>&lt;path&gt;...</p>
<p>Limit commits to the ones touching files in the given paths. Note, to avoid ambiguity with respect to revision names use &quot;--&quot; to separate the paths from any preceding options.</p> <h3>gitk-specific options</h3>
<p>--argscmd=&lt;command&gt;</p>
<p>Command to be run each time gitk has to determine the revision range to show. The command is expected to print on its standard output a list of additional revisions to be shown, one per line. Use this instead of explicitly specifying a <i>&lt;revision-range&gt;</i> if the set of commits to show may vary between refreshes.</p>
<p>--select-commit=&lt;ref&gt;</p>
<p>Select the specified commit after loading the graph. Default behavior is equivalent to specifying <i>--select-commit=HEAD</i>.</p> <h2>EXAMPLES</h2>
<p>gitk v2.6.12.. include/scsi drivers/scsi</p>
<p>Show the changes since version <i>v2.6.12</i> that changed any file in the include/scsi or drivers/scsi subdirectories</p>
<p>gitk --since=&quot;2 weeks ago&quot; -- gitk</p>
<p>Show the changes during the last two weeks to the file <i>gitk</i>. The &quot;--&quot; is necessary to avoid confusion with the <b>branch</b> named <i>gitk</i></p>
<p>gitk --max-count=100 --all -- Makefile</p>
<p>Show at most 100 changes made to the file <i>Makefile</i>. Instead of only looking for changes in the current branch look in all branches.</p> <h2>FILES</h2>
<p>User configuration and preferences are stored at:</p>

<p>•<b>$XDG_CONFIG_HOME/git/gitk</b> if it exists, otherwise</p>

<p>•<b>$HOME/.gitk</b> if it exists</p>
<p>If neither of the above exist then <b>$XDG_CONFIG_HOME/git/gitk</b> is created and used by default. If <i>$XDG_CONFIG_HOME</i> is not set it defaults to <b>$HOME/.config</b> in all cases.</p> <h2>HISTORY</h2>
<p>Gitk was the first graphical repository browser, written by Paul Mackerras in Tcl/Tk.</p>
<p><i>gitk</i> is actually maintained as an independent project, but stable versions are distributed as part of the Git suite for the convenience of end users.</p>
<p><b>gitk-git/</b> comes from Johannes Sixt’s gitk project:</p>
 <pre>https://github.com/j6t/gitk</pre> <h2>SEE ALSO</h2>
<p><i>qgit(1)</i></p>
<p>A repository browser written in C++ using Qt.</p>
<p><i><a href="/docs/linux/man/1-tig/">tig</a>(1)</i></p>
<p>A minimal repository browser and Git tool output highlighter written in C using Ncurses.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
