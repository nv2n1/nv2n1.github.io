---

title: "git-diff-index(1)"
name: "git-diff-index"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-diff-index/"
description: "git-diff-index – Compare a tree to the working tree or index"
---

<p>git-diff-index – Compare a tree to the working tree or index</p> <h2>SYNOPSIS</h2>
<pre><code>git diff-index [-m] [--cached] [--merge-base] [&lt;common-diff-options&gt;] &lt;tree-ish&gt; [&lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Compare the content and mode of the blobs found in a tree object with the corresponding tracked files in the working tree, or with the corresponding paths in the index. When &lt;path&gt; arguments are present, compare only paths matching those patterns. Otherwise all tracked files are compared.</p> <h2>OPTIONS</h2>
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
<p>The id of a tree object to diff against.</p>
<p>--cached</p>
<p>Do not consider the on-disk file at all.</p>
<p>--merge-base</p>
<p>Instead of comparing &lt;tree-ish&gt; directly, use the merge base between &lt;tree-ish&gt; and HEAD instead. &lt;tree-ish&gt; must be a commit.</p>
<p>-m</p>
<p>By default, files recorded in the index but not checked out are reported as deleted. This flag makes <i>git diff-index</i> say that all non-checked-out files are up to date.</p> <h2>RAW OUTPUT FORMAT</h2>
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
<p>The extra <b>NUL</b> before the preimage path in renamed case is to allow scripts that read the output to tell if the current record being read is a single-path record or a rename/copy record without reading ahead. After reading added and deleted lines, reading up to <b>NUL</b> would yield the pathname, but if that is <b>NUL</b>, the record will show two paths.</p> <h2>OPERATING MODES</h2>
<p>You can choose whether you want to trust the index file entirely (using the <b>--cached</b> flag) or ask the diff logic to show any files that don’t match the stat state as being &quot;tentatively changed&quot;. Both of these operations are very useful indeed.</p> <h2>CACHED MODE</h2>
<p>If <b>--cached</b> is specified, it allows you to ask:</p>
 <pre>show me the differences between HEAD and the current index
contents (the ones I'd write using 'git write-tree')</pre> <p>For example, let’s say that you have worked on your working directory, updated some files in the index and are ready to commit. You want to see exactly <b>what</b> you are going to commit, without having to write a new tree object and compare it that way, and to do that, you just do</p>
 <pre>git diff-index --cached HEAD</pre> <p>Example: let’s say I had renamed <b>commit.c</b> to <b>git-commit.c</b>, and I had done an <b>update-index</b> to make that effective in the index file. <b>git</b> <b>diff-files</b> wouldn’t show anything at all, since the index file matches my working directory. But doing a <i>git diff-index</i> does:</p>
 <pre>torvalds@ppc970:~/git&gt; git diff-index --cached HEAD
:100644 000000 4161aecc6700a2eb579e842af0b7f22b98443f74 0000000000000000000000000000000000000000 D    commit.c
:000000 100644 0000000000000000000000000000000000000000 4161aecc6700a2eb579e842af0b7f22b98443f74 A    git-commit.c</pre> <p>You can see easily that the above is a rename.</p>
<p>In fact, <b>git</b> <b>diff-index</b> <b>--cached</b> <b>should</b> always be entirely equivalent to actually doing a <i>git write-tree</i> and comparing that. Except this one is much nicer for the case where you just want to check where you are.</p>
<p>So doing a <b>git</b> <b>diff-index</b> <b>--cached</b> is basically very useful when you are asking yourself &quot;what have I already marked for being committed, and what’s the difference to a previous tree&quot;.</p> <h2>NON-CACHED MODE</h2>
<p>The &quot;non-cached&quot; mode takes a different approach, and is potentially the more useful of the two in that what it does can’t be emulated with a <i>git write-tree</i> + <i>git diff-tree</i>. Thus that’s the default mode. The non-cached version asks the question:</p>
 <pre>show me the differences between HEAD and the currently checked out
tree - index contents _and_ files that aren't up to date</pre> <p>which is obviously a very useful question too, since that tells you what you <b>could</b> commit. Again, the output matches the <i>git diff-tree -r</i> output to a tee, but with a twist.</p>
<p>The twist is that if some file doesn’t match the index, we don’t have a backing store thing for it, and we use the magic &quot;all-zero&quot; sha1 to show that. So let’s say that you have edited <b>kernel/sched.c</b>, but have not actually done a <i>git update-index</i> on it yet - there is no &quot;object&quot; associated with the new state, and you get:</p>
 <pre>torvalds@ppc970:~/v2.6/linux&gt; git diff-index --abbrev HEAD
:100644 100644 7476bb5ba 000000000 M  kernel/sched.c</pre> <p>i.e., it shows that the tree has changed, and that <b>kernel/sched.c</b> is not up to date and may contain new stuff. The all-zero sha1 means that to get the real diff, you need to look at the object in the working directory directly rather than do an object-to-object diff.</p>

<p><br/>
<b>Note</b></p><p>As with other commands of this type, <i>git diff-index</i> does not actually look at the contents of the file at all. So maybe <b>kernel/sched.c</b> hasn’t actually changed, and it’s just that you touched it. In either case, it’s a note that you need to <i>git update-index</i> it to make the index be in sync.</p>
 
<p><br/>
<b>Note</b></p><p>You can have a mixture of files show up as &quot;has been updated&quot; and &quot;is still dirty in the working directory&quot; together. You can always tell which file is in which state, since the &quot;has been updated&quot; ones show a valid sha1, and the &quot;not in sync with the index&quot; ones will always have the special all-zero sha1.</p>
 <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
