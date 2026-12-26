---

title: "git-diff-tree(1)"
name: "git-diff-tree"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-diff-tree/"
description: "git-diff-tree – Compares the content and mode of blobs found via two tree objects"
---

<p>git-diff-tree – Compares the content and mode of blobs found via two tree objects</p> <h2>SYNOPSIS</h2>
<pre><code>git diff-tree [--stdin] [-m] [-s] [-v] [--no-commit-id] [--pretty]
              [-t] [-r] [-c | --cc] [--combined-all-paths] [--root] [--merge-base]
              [&lt;common-diff-options&gt;] &lt;tree-ish&gt; [&lt;tree-ish&gt;] [&lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Compare the content and mode of blobs found via two tree objects.</p>
<p>If there is only one &lt;tree-ish&gt; given, the commit is compared with its parents (see --stdin below).</p>
<p>Note that <i>git diff-tree</i> can use the tree encapsulated in a commit object.</p> <h2>OPTIONS</h2>
<p><b>-p</b>, <b>-u</b>, <b>--patch</b></p>
<p>Generate patch (see the section called “GENERATING PATCH TEXT WITH -P”).</p>
<p><b>-s</b>, <b>--no-patch</b></p>
<p>Suppress all output from the diff machinery. Useful for commands like <b>git</b> <b>show</b> that show the patch by default to squelch their output, or to cancel the effect of options like <b>--patch</b>, <b>--stat</b> earlier on the command line in an alias.</p>
<p><b>-U</b><i>&lt;n&gt;</i>, <b>--unified=</b><i>&lt;n&gt;</i></p>
<p>Generate diffs with <i>&lt;n&gt;</i> lines of context. The number of context lines defaults to <b>diff.context</b> or 3 if the configuration variable is unset. (<b>-U</b> without <i>&lt;n&gt;</i> is silently accepted as a synonym for <b>-p</b> due to a historical accident). Implies <b>--patch</b>.</p>
<p><b>--output=</b><i>&lt;file&gt;</i></p>
<p>Output to a specific file instead of stdout.</p>
<p><b>--output-indicator-new=</b><i>&lt;char&gt;</i>, <b>--output-indicator-old=</b><i>&lt;char&gt;</i>, <b>--output-indicator-context=</b><i>&lt;char&gt;</i></p>
<p>Specify the character used to indicate new, old or context lines in the generated patch. Normally they are <b>+</b>, <b>-</b> and ' ' respectively.</p>
<p><b>--raw</b></p>
<p>Generate the diff in raw format. This is the default.</p>
<p><b>--patch-with-raw</b></p>
<p>Synonym for <b>-p</b> <b>--raw</b>.</p>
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
<p>When <b>--raw</b>, <b>--numstat</b>, <b>--name-only</b> or <b>--name-status</b> has been given, do not munge pathnames and use NULs as output field terminators.</p><p>Without this option, pathnames with &quot;unusual&quot; characters are quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p> <p><b>--name-only</b></p>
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
<p>Detect renames. If <i>&lt;n&gt;</i> is specified, it is a threshold on the similarity index (i.e. amount of addition/deletions compared to the file’s size). For example, <b>-M90%</b> means Git should consider a delete/add pair to be a rename if more than 90% of the file hasn’t changed. Without a <b>%</b> sign, the number is to be read as a fraction, with a decimal point before it. I.e., <b>-M5</b> becomes 0.5, and is thus the same as <b>-M50%</b>. Similarly, <b>-M05</b> is the same as <b>-M5%</b>. To limit detection to exact renames, use <b>-M100%</b>. The default similarity index is 50%.</p>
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
<p><b>--exit-code</b></p>
<p>Make the program exit with codes similar to <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1). That is, it exits with 1 if there were differences and 0 means no differences.</p>
<p><b>--quiet</b></p>
<p>Disable all output of the program. Implies <b>--exit-code</b>. Disables execution of external diff helpers whose exit code is not trusted, i.e. their respective configuration option <b>diff.trustExitCode</b> or <b>diff.</b><i>&lt;driver&gt;</i><b>.trustExitCode</b> or environment variable <b>GIT_EXTERNAL_DIFF_TRUST_EXIT_CODE</b> is false.</p>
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
<p>Note that this option is only supported for diffs between tree objects, not against the index or working tree.</p> <p>For more detailed explanation on these common options, see also <b><a href="/docs/linux/man/7-gitdiffcore/">gitdiffcore</a></b>(7).</p>
<p>&lt;tree-ish&gt;</p>
<p>The id of a tree object.</p>
<p>&lt;path&gt;...</p>
<p>If provided, the results are limited to a subset of files matching one of the provided pathspecs.</p>
<p>-r</p>
<p>Recurse into sub-trees.</p>
<p>-t</p>
<p>Show tree entry itself as well as subtrees. Implies -r.</p>
<p>--root</p>
<p>When <b>--root</b> is specified the initial commit will be shown as a big creation event. This is equivalent to a diff against the NULL tree.</p>
<p>--merge-base</p>
<p>Instead of comparing the &lt;tree-ish&gt;s directly, use the merge base between the two &lt;tree-ish&gt;s as the &quot;before&quot; side. There must be two &lt;tree-ish&gt;s given and they must both be commits.</p>
<p>--stdin</p>
<p>When <b>--stdin</b> is specified, the command does not take &lt;tree-ish&gt; arguments from the command line. Instead, it reads lines containing either two &lt;tree&gt;, one &lt;commit&gt;, or a list of &lt;commit&gt; from its standard input. (Use a single space as separator.)</p><p>When two trees are given, it compares the first tree with the second. When a single commit is given, it compares the commit with its parents. The remaining commits, when given, are used as if they are parents of the first commit.</p>
<p>When comparing two trees, the ID of both trees (separated by a space and terminated by a newline) is printed before the difference. When comparing commits, the ID of the first (or only) commit, followed by a newline, is printed.</p>
<p>The following flags further affect the behavior when comparing commits (but not trees).</p> <p>-m</p>
<p>By default, <i>git diff-tree --stdin</i> does not show differences for merge commits. With this flag, it shows differences to that commit from all of its parents. See also <b>-c</b>.</p>
<p>-s</p>
<p>By default, <i>git diff-tree --stdin</i> shows differences, either in machine-readable form (without <b>-p</b>) or in patch form (with <b>-p</b>). This output can be suppressed. It is only useful with the <b>-v</b> flag.</p>
<p>-v</p>
<p>This flag causes <i>git diff-tree --stdin</i> to also show the commit message before the differences.</p>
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
<p>--no-commit-id</p>
<p><i>git diff-tree</i> outputs a line with the commit ID when applicable. This flag suppresses the commit ID output.</p>
<p>-c</p>
<p>This flag changes the way a merge commit is displayed (which means it is useful only when the command is given one &lt;tree-ish&gt;, or <b>--stdin</b>). It shows the differences from each of the parents to the merge result simultaneously instead of showing pairwise diff between a parent and the result one at a time (which is what the <b>-m</b> option does). Furthermore, it lists only files which were modified from all parents.</p>
<p>--cc</p>
<p>This flag changes the way a merge commit patch is displayed, in a similar way to the <b>-c</b> option. It implies the <b>-c</b> and <b>-p</b> options and further compresses the patch output by omitting uninteresting hunks whose contents in the parents have only two variants and the merge result picks one of them without modification. When all hunks are uninteresting, the commit itself and the commit log message are not shown, just like in any other &quot;empty diff&quot; case.</p>
<p>--combined-all-paths</p>
<p>This flag causes combined diffs (used for merge commits) to list the name of the file from all parents. It thus only has effect when -c or --cc are specified, and is likely only useful if filename changes are detected (i.e. when either rename or copy detection have been requested).</p>
<p>--always</p>
<p>Show the commit itself and the commit log message even if the diff itself is empty.</p> <h2>PRETTY FORMATS</h2>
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
$ git log -2 --pretty=%h 4da45bef</pre>  <h2>RAW OUTPUT FORMAT</h2>
<p>The raw output format from <b>git-diff-index</b>, <b>git-diff-tree</b>, <b>git-diff-files</b> and <b>git</b> <b>diff</b> <b>--raw</b> are very similar.</p>
<p>These commands all compare two sets of things; what is compared differs:</p>
<p><b>git-diff-index</b> <i>&lt;tree-ish&gt;</i></p>
<p>compares the <i>&lt;tree-ish&gt;</i> and the files on the filesystem.</p>
<p><b>git-diff-index</b> <b>--cached</b> <i>&lt;tree-ish&gt;</i></p>
<p>compares the <i>&lt;tree-ish&gt;</i> and the index.</p>
<p><b>git-diff-tree</b> [<b>-r</b>] <i>&lt;tree-ish-1&gt;</i> <i>&lt;tree-ish-2&gt;</i> [<i>&lt;pattern&gt;</i>...]</p>
<p>compares the trees named by the two arguments.</p>
<p><b>git-diff-files</b> [<i>&lt;pattern&gt;</i>...]</p>
<p>compares the index and the files on the filesystem.</p>
<p>All the commands print one output line per changed file, except <b>git</b> <b>diff-files</b> in the case of an unmerged file, which prints both an &quot;unmerged&quot; and an &quot;in-place edit&quot; line.</p>
<p>An output line is formatted this way:</p>
 <pre>in-place edit  :100644 100644 bcd1234 0123456 M file0
copy-edit      :100644 100644 abcd123 1234567 C68 file1 file2
rename-edit    :100644 100644 abcd123 1234567 R86 file1 file3
create         :000000 100644 0000000 1234567 A file4
delete         :100644 000000 1234567 0000000 D file5
unmerged       :000000 000000 0000000 0000000 U file6</pre> 
<p>That is, from the left to the right:</p>

<p>1.a colon.</p>

<p>2.mode for &quot;src&quot;; 000000 if creation, or if &quot;src&quot; is from the index and is unmerged.</p>

<p>3.a space.</p>

<p>4.mode for &quot;dst&quot;; 000000 if deletion, or if &quot;dst&quot; is from the index and is unmerged.</p>

<p>5.a space.</p>

<p>6.sha1 for &quot;src&quot;; 0{40} if creation, or if &quot;src&quot; is from the index and is unmerged.</p>

<p>7.a space.</p>

<p>8.sha1 for &quot;dst&quot;; 0{40} if deletion, if &quot;dst&quot; is from the index and is unmerged, or if &quot;dst&quot; is from the work tree and is out of sync with the index.</p>

<p>9.a space.</p>

<p>10.status, followed by optional &quot;score&quot; number.</p>

<p>11.a tab or a NUL when <b>-z</b> option is used.</p>

<p>12.path for &quot;src&quot;</p>

<p>13.a tab or a NUL when <b>-z</b> option is used; only exists for C or R.</p>

<p>14.path for &quot;dst&quot;; only exists for C or R.</p>

<p>15.an LF or a NUL when <b>-z</b> option is used, to terminate the record.</p>
<p>Possible status letters are:</p>

<p>•<b>A</b>: addition of a file</p>

<p>•<b>C</b>: copy of a file into a new one</p>

<p>•<b>D</b>: deletion of a file</p>

<p>•<b>M</b>: modification of the contents or mode of a file</p>

<p>•<b>R</b>: renaming of a file</p>

<p>•<b>T</b>: change in the type of the file (regular file, symbolic link or submodule)</p>

<p>•<b>U</b>: file is unmerged (you must complete the merge before it can be committed)</p>

<p>•<b>X</b>: &quot;unknown&quot; change type (most probably a bug, please report it)</p>
<p>Status letters <b>C</b> and <b>R</b> are always followed by a score (denoting the percentage of similarity between the source and target of the move or copy). Status letter <b>M</b> may be followed by a score (denoting the percentage of dissimilarity) for file rewrites.</p>
<p>The sha1 for &quot;dst&quot; is shown as all 0’s if a file on the filesystem is out of sync with the index.</p>
<p>Example:</p>
 <pre>:100644 100644 5be4a4a 0000000 M file.c</pre> 
<p>Without the <b>-z</b> option, pathnames with &quot;unusual&quot; characters are quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). Using <b>-z</b> the filename is output verbatim and the line is terminated by a NUL byte.</p> <h2>DIFF FORMAT FOR MERGES</h2>
<p><b>git-diff-tree</b>, <b>git-diff-files</b> and <b>git-diff</b> <b>--raw</b> can take <b>-c</b> or <b>--cc</b> option to generate diff output also for merge commits. The output differs from the format described above in the following way:</p>

<p>1.there is a colon for each parent</p>

<p>2.there are more &quot;src&quot; modes and &quot;src&quot; sha1</p>

<p>3.status is concatenated status characters for each parent</p>

<p>4.no optional &quot;score&quot; number</p>

<p>5.tab-separated pathname(s) of the file</p>
<p>For <b>-c</b> and <b>--cc</b>, only the destination or final path is shown even if the file was renamed on any side of history. With <b>--combined-all-paths</b>, the name of the path in each parent is shown followed by the name of the path in the merge commit.</p>
<p>Examples for <b>-c</b> and <b>--cc</b> without <b>--combined-all-paths</b>:</p>
 <pre>::100644 100644 100644 fabadb8 cc95eb0 4866510 MM       desc.c
::100755 100755 100755 52b7a2d 6d1ac04 d2ac7d7 RM       bar.sh
::100644 100644 100644 e07d6c5 9042e82 ee91881 RR       phooey.c</pre> 
<p>Examples when <b>--combined-all-paths</b> added to either <b>-c</b> or <b>--cc</b>:</p>
 <pre>::100644 100644 100644 fabadb8 cc95eb0 4866510 MM       desc.c  desc.c  desc.c
::100755 100755 100755 52b7a2d 6d1ac04 d2ac7d7 RM       foo.sh  bar.sh  bar.sh
::100644 100644 100644 e07d6c5 9042e82 ee91881 RR       fooey.c fuey.c  phooey.c</pre> 
<p>Note that <i>combined diff</i> lists only files which were modified from all parents.</p> <h2>GENERATING PATCH TEXT WITH -P</h2>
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
<p>When shown by <b>git</b> <b>diff-tree</b> <b>-c</b>, it compares the parents of a merge commit with the merge result (i.e. file1..fileN are the parents). When shown by <b>git</b> <b>diff-files</b> <b>-c</b>, it compares the two unresolved merge parents with the working tree file (i.e. file1 is stage 2 aka &quot;our version&quot;, file2 is stage 3 aka &quot;their version&quot;).</p> <h2>OTHER DIFF FORMATS</h2>
<p>The <b>--summary</b> option describes newly added, deleted, renamed and copied files. The <b>--stat</b> option adds <b><a href="/docs/linux/man/1-diffstat/">diffstat</a></b>(1) graph to the output. These options can be combined with other options, such as <b>-p</b>, and are meant for human consumption.</p>
<p>When showing a change that involves a rename or a copy, <b>--stat</b> output formats the pathnames compactly by combining common prefix and suffix of the pathnames. For example, a change that moves <b>arch/i386/Makefile</b> to <b>arch/x86/Makefile</b> while modifying 4 lines will be shown like this:</p>
 <pre>arch/{i386 =&gt; x86}/Makefile    |   4 +--</pre> 
<p>The <b>--numstat</b> option gives the <a href="/docs/linux/man/1-diffstat/">diffstat</a>(1) information but is designed for easier machine consumption. An entry in <b>--numstat</b> output looks like this:</p>
 <pre>1       2       README
3       1       arch/{i386 =&gt; x86}/Makefile</pre> 
<p>That is, from left to right:</p>

<p>1.the number of added lines;</p>

<p>2.a tab;</p>

<p>3.the number of deleted lines;</p>

<p>4.a tab;</p>

<p>5.pathname (possibly with rename/copy information);</p>

<p>6.a newline.</p>
<p>When <b>-z</b> output option is in effect, the output is formatted this way:</p>
 <pre>1       2       README NUL
3       1       NUL arch/i386/Makefile NUL arch/x86/Makefile NUL</pre> 
<p>That is:</p>

<p>1.the number of added lines;</p>

<p>2.a tab;</p>

<p>3.the number of deleted lines;</p>

<p>4.a tab;</p>

<p>5.a NUL (only exists if renamed/copied);</p>

<p>6.pathname in preimage;</p>

<p>7.a NUL (only exists if renamed/copied);</p>

<p>8.pathname in postimage (only exists if renamed/copied);</p>

<p>9.a NUL.</p>
<p>The extra <b>NUL</b> before the preimage path in renamed case is to allow scripts that read the output to tell if the current record being read is a single-path record or a rename/copy record without reading ahead. After reading added and deleted lines, reading up to <b>NUL</b> would yield the pathname, but if that is <b>NUL</b>, the record will show two paths.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
