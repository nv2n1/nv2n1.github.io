---

title: "git-status(1)"
name: "git-status"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-status/"
description: "git-status – Show the working tree status"
---

<p>git-status – Show the working tree status</p> <h2>SYNOPSIS</h2>
<pre><code>git status [&lt;options&gt;] [--] [&lt;pathspec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Displays paths that have differences between the index file and the current HEAD commit, paths that have differences between the working tree and the index file, and paths in the working tree that are not tracked by Git (and are not ignored by <b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5)). The first are what you <i>would</i> commit by running <b>git</b> <b>commit</b>; the second and third are what you <i>could</i> commit by running <b>git</b> <b>add</b> before running <b>git</b> <b>commit</b>.</p> <h2>OPTIONS</h2>
<p><b>-s</b>, <b>--short</b></p>
<p>Give the output in the short-format.</p>
<p><b>-b</b>, <b>--branch</b></p>
<p>Show the branch and tracking info even in short-format.</p>
<p><b>--show-stash</b></p>
<p>Show the number of entries currently stashed away.</p>
<p><b>--porcelain</b>[<b>=</b><i>&lt;version&gt;</i>]</p>
<p>Give the output in an easy-to-parse format for scripts. This is similar to the short output, but will remain stable across Git versions and regardless of user configuration. See below for details.</p><p>The <i>&lt;version&gt;</i> parameter is used to specify the format version. This is optional and defaults to the original version <b>v1</b> format.</p> <p><b>--long</b></p>
<p>Give the output in the long-format. This is the default.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>In addition to the names of files that have been changed, also show the textual changes that are staged to be committed (i.e., like the output of <b>git</b> <b>diff</b> <b>--cached</b>). If <b>-v</b> is specified twice, then also show the changes in the working tree that have not yet been staged (i.e., like the output of <b>git</b> <b>diff</b>).</p>
<p><b>-u</b>[<i>&lt;mode&gt;</i>], <b>--untracked-files</b>[<b>=</b><i>&lt;mode&gt;</i>]</p>
<p>Show untracked files.</p><p>The mode parameter is used to specify the handling of untracked files. It is optional: it defaults to <b>all</b>, and if specified, it must be stuck to the option (e.g. <b>-uno</b>, but not <b>-u</b> <b>no</b>).</p>
<p>The possible options are:</p>
<p><b>no</b></p>
<p>Show no untracked files.</p>
<p><b>normal</b></p>
<p>Show untracked files and directories.</p>
<p><b>all</b></p>
<p>Also show individual files in untracked directories.</p>
<p>When <b>-u</b> option is not used, untracked files and directories are shown (i.e. the same as specifying <b>normal</b>), to help you avoid forgetting to add newly created files. Because it takes extra work to find untracked files in the filesystem, this mode may take some time in a large working tree. Consider enabling untracked cache and split index if supported (see <b>git</b> <b>update-index</b> <b>--untracked-cache</b> and <b>git</b> <b>update-index</b> <b>--split-index</b>), Otherwise you can use <b>no</b> to have <b>git</b> <b>status</b> return more quickly without showing untracked files. All usual spellings for Boolean value <b>true</b> are taken as <b>normal</b> and <b>false</b> as <b>no</b>.</p>
<p>The default can be changed using the <b>status.showUntrackedFiles</b> configuration variable documented in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p> <p><b>--ignore-submodules</b>[<b>=</b><i>&lt;when&gt;</i>]</p>
<p>Ignore changes to submodules when looking for changes. <i>&lt;when&gt;</i> can be either <b>none</b>, <b>untracked</b>, <b>dirty</b> or <b>all</b>, which is the default.</p><p><b>none</b></p>
<p>will consider the submodule modified when it either contains untracked or modified files or its HEAD differs from the commit recorded in the superproject and can be used to override any settings of the <b>ignore</b> option in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) or <b><a href="/docs/linux/man/5-gitmodules/">gitmodules</a></b>(5).</p>
<p><b>untracked</b></p>
<p>submodules are not considered dirty when they only contain untracked content (but they are still scanned for modified content).</p>
<p><b>dirty</b></p>
<p>ignore all changes to the work tree of submodules, only changes to the commits stored in the superproject are shown (this was the behavior before 1.7.0).</p>
<p><b>all</b></p>
<p>hide all changes to submodules (and suppresses the output of submodule summaries when the config option <b>status.submoduleSummary</b> is set).</p> <p><b>--ignored</b>[<b>=</b><i>&lt;mode&gt;</i>]</p>
<p>Show ignored files as well.</p><p>The mode parameter is used to specify the handling of ignored files. It is optional: it defaults to <b>traditional</b>.</p>
<p>The possible options are:</p>
<p><b>traditional</b></p>
<p>Show ignored files and directories, unless <b>--untracked-files=all</b> is specified, in which case individual files in ignored directories are displayed.</p>
<p><b>no</b></p>
<p>Show no ignored files.</p>
<p><b>matching</b></p>
<p>Show ignored files and directories matching an ignore pattern.</p><p>Paths that explicitly match an ignored pattern are shown. If a directory matches an ignore pattern, then it is shown, but not paths contained in the ignored directory. If a directory does not match an ignore pattern, but all contents are ignored, then the directory is not shown, but all contents are shown.</p> <p><b>-z</b></p>
<p>Terminate entries with <i>NUL</i>, instead of <i>LF</i>. This implies the <b>--porcelain=v1</b> output format if no other format is given.</p>
<p><b>--column</b>[<b>=</b><i>&lt;options&gt;</i>], <b>--no-column</b></p>
<p>Display untracked files in columns. See configuration variable <b>column.status</b> for option syntax. <b>--column</b> and <b>--no-column</b> without options are equivalent to <b>always</b> and <b>never</b> respectively.</p>
<p><b>--ahead-behind</b>, <b>--no-ahead-behind</b></p>
<p>Display or do not display detailed ahead/behind counts for the branch relative to its upstream branch. Defaults to <b>true</b>.</p>
<p><b>--renames</b>, <b>--no-renames</b></p>
<p>Turn on/off rename detection regardless of user configuration. See also <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) <b>--no-renames</b>.</p>
<p><b>--find-renames</b>[<b>=</b><i>&lt;n&gt;</i>]</p>
<p>Turn on rename detection, optionally setting the similarity threshold. See also <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) <b>--find-renames</b>.</p>
<p><i>&lt;pathspec&gt;</i>...</p>
<p>See the <i>pathspec</i> entry in <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7).</p> <h2>OUTPUT</h2>
<p>The output from this command is designed to be used as a commit template comment. The default, long format, is designed to be human readable, verbose and descriptive. Its contents and format are subject to change at any time.</p>
<p>The paths mentioned in the output, unlike many other Git commands, are made relative to the current directory if you are working in a subdirectory (this is on purpose, to help cutting and pasting). See the status.relativePaths config option below.</p> <h3>Short Format</h3>
<p>In the short-format, the status of each path is shown as one of these forms</p>
 <pre>&lt;xy&gt; &lt;path&gt;
&lt;xy&gt; &lt;orig-path&gt; -&gt; &lt;path&gt;</pre> <p>where <i>&lt;orig-path&gt;</i> is where the renamed/copied contents came from. <i>&lt;orig-path&gt;</i> is only shown when the entry is renamed or copied. The <i>&lt;xy&gt;</i> is a two-letter status code <b>XY</b>.</p>
<p>The fields (including the <b>-</b>&gt;) are separated from each other by a single space. If a filename contains whitespace or other nonprintable characters, that field will be quoted in the manner of a C string literal: surrounded by ASCII double quote (34) characters, and with interior special characters backslash-escaped.</p>
<p>There are three different types of states that are shown using this format, and each one uses the <i>&lt;xy&gt;</i> syntax differently:</p>

<p>•When a merge is occurring and the merge was successful, or outside of a merge situation, <b>X</b> shows the status of the index and <b>Y</b> shows the status of the working tree.</p>

<p>•When a merge conflict has occurred and has not yet been resolved, <b>X</b> and <b>Y</b> show the state introduced by each head of the merge, relative to the common ancestor. These paths are said to be <i>unmerged</i>.</p>

<p>•When a path is untracked, <b>X</b> and <b>Y</b> are always the same, since they are unknown to the index. ?? is used for untracked paths. Ignored files are not listed unless <b>--ignored</b> is used; if it is, ignored files are indicated by !!.</p>
<p>Note that the term <i>merge</i> here also includes rebases using the default <b>--merge</b> strategy, cherry-picks, and anything else using the merge machinery.</p>
<p>In the following table, these three classes are shown in separate sections, and these characters are used for <b>X</b> and <b>Y</b> fields for the first two sections that show tracked paths:</p>
<p>' '</p>
<p>unmodified</p>
<p><b>M</b></p>
<p>modified</p>
<p><b>T</b></p>
<p>file type changed (regular file, symbolic link or submodule)</p>
<p><b>A</b></p>
<p>added</p>
<p><b>D</b></p>
<p>deleted</p>
<p><b>R</b></p>
<p>renamed</p>
<p><b>C</b></p>
<p>copied (if config option status.renames is set to &quot;copies&quot;)</p>
<p><b>U</b></p>
<p>updated but unmerged</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top; text-align: center;"><b>X</b></td> <td style="vertical-align: top; text-align: center;"><b>Y</b></td> <td style="vertical-align: top;"><b>Meaning</b></td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b></b></td> <td style="vertical-align: top; text-align: center;"><b>[AMD]</b></td> <td style="vertical-align: top;">not updated</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>M</b></td> <td style="vertical-align: top; text-align: center;"><b>[ MTD]</b></td> <td style="vertical-align: top;">updated in index</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>T</b></td> <td style="vertical-align: top; text-align: center;"><b>[ MTD]</b></td> <td style="vertical-align: top;">type changed in index</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>A</b></td> <td style="vertical-align: top; text-align: center;"><b>[ MTD]</b></td> <td style="vertical-align: top;">added to index</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>D</b></td> <td style="vertical-align: top; text-align: center;"><b></b></td> <td style="vertical-align: top;">deleted from index</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>R</b></td> <td style="vertical-align: top; text-align: center;"><b>[ MTD]</b></td> <td style="vertical-align: top;">renamed in index</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>C</b></td> <td style="vertical-align: top; text-align: center;"><b>[ MTD]</b></td> <td style="vertical-align: top;">copied in index</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>[MTARC]</b></td> <td style="vertical-align: top; text-align: center;"><b></b></td> <td style="vertical-align: top;">index and work tree matches</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>[ MTARC]</b></td> <td style="vertical-align: top; text-align: center;"><b>M</b></td> <td style="vertical-align: top;">work tree changed since index</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>[ MTARC]</b></td> <td style="vertical-align: top; text-align: center;"><b>T</b></td> <td style="vertical-align: top;">type changed in work tree since index</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>[ MTARC]</b></td> <td style="vertical-align: top; text-align: center;"><b>D</b></td> <td style="vertical-align: top;">deleted in work tree</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b></b></td> <td style="vertical-align: top; text-align: center;"><b>R</b></td> <td style="vertical-align: top;">renamed in work tree</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b></b></td> <td style="vertical-align: top; text-align: center;"><b>C</b></td> <td style="vertical-align: top;">copied in work tree</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>D</b></td> <td style="vertical-align: top; text-align: center;"><b>D</b></td> <td style="vertical-align: top;">unmerged, both deleted</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>A</b></td> <td style="vertical-align: top; text-align: center;"><b>U</b></td> <td style="vertical-align: top;">unmerged, added by us</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>U</b></td> <td style="vertical-align: top; text-align: center;"><b>D</b></td> <td style="vertical-align: top;">unmerged, deleted by them</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>U</b></td> <td style="vertical-align: top; text-align: center;"><b>A</b></td> <td style="vertical-align: top;">unmerged, added by them</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>D</b></td> <td style="vertical-align: top; text-align: center;"><b>U</b></td> <td style="vertical-align: top;">unmerged, deleted by us</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>A</b></td> <td style="vertical-align: top; text-align: center;"><b>A</b></td> <td style="vertical-align: top;">unmerged, both added</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>U</b></td> <td style="vertical-align: top; text-align: center;"><b>U</b></td> <td style="vertical-align: top;">unmerged, both modified</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>?</b></td> <td style="vertical-align: top; text-align: center;"><b>?</b></td> <td style="vertical-align: top;">untracked</td> </tr> <tr> <td style="vertical-align: top; text-align: center;"><b>!</b></td> <td style="vertical-align: top; text-align: center;"><b>!</b></td> <td style="vertical-align: top;">ignored</td> </tr>
</table>

<p>Submodules have more state and instead report</p>
<p><b>M</b></p>
<p>the submodule has a different HEAD than recorded in the index</p>
<p><b>m</b></p>
<p>the submodule has modified content</p>
<p>?</p>
<p>the submodule has untracked files</p>
<p>This is since modified content or untracked files in a submodule cannot be added via <b>git</b> <b>add</b> in the superproject to prepare a commit.</p>
<p><b>m</b> and ? are applied recursively. For example if a nested submodule in a submodule contains an untracked file, this is reported as ? as well.</p>
<p>If <b>-b</b> is used the short-format status is preceded by a line</p>
 <pre>## <i>&lt;branchname&gt;</i> <i>&lt;tracking-info&gt;</i></pre>  <h3>Porcelain Format Version 1</h3>
<p>Version 1 porcelain format is similar to the short format, but is guaranteed not to change in a backwards-incompatible way between Git versions or based on user configuration. This makes it ideal for parsing by scripts. The description of the short format above also describes the porcelain format, with a few exceptions:</p>

<p>1.The user’s <b>color.status</b> configuration is not respected; color will always be off.</p>

<p>2.The user’s <b>status.relativePaths</b> configuration is not respected; paths shown will always be relative to the repository root.</p>
<p>There is also an alternate <b>-z</b> format recommended for machine parsing. In that format, the status field is the same, but some other things change. First, the <b>-</b>&gt; is omitted from rename entries and the field order is reversed (e.g <b>from</b> <b>-</b>&gt; <b>to</b> becomes <b>to</b> <b>from</b>). Second, a <i>NUL</i> (ASCII 0) follows each filename, replacing space as a field separator and the terminating newline (but a space still separates the status field from the first filename). Third, filenames containing special characters are not specially formatted; no quoting or backslash-escaping is performed.</p>
<p>Any submodule changes are reported as modified <b>M</b> instead of <b>m</b> or single ?.</p> <h3>Porcelain Format Version 2</h3>
<p>Version 2 format adds more detailed information about the state of the worktree and changed items. Version 2 also defines an extensible set of easy to parse optional headers.</p>
<p>Header lines start with # and are added in response to specific command line arguments. Parsers should ignore headers they don’t recognize.</p>
<p><b>Branch Headers</b> <br/>
</p> <p>If <b>--branch</b> is given, a series of header lines are printed with information about the current branch.</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Line</b></td> <td style="vertical-align: top;"><b>Notes</b></td> </tr> <tr> <td style="vertical-align: top;"># <b>branch.oid</b> <i>&lt;commit&gt;</i> | (<b>initial</b>)</td> <td style="vertical-align: top;">Current commit.</td> </tr> <tr> <td style="vertical-align: top;"># <b>branch.head</b> <i>&lt;branch&gt;</i> | (<b>detached</b>)</td> <td style="vertical-align: top;">Current branch.</td> </tr> <tr> <td style="vertical-align: top;"># <b>branch.upstream</b> <i>&lt;upstream-branch&gt;</i></td> <td style="vertical-align: top;">If upstream is set.</td> </tr> <tr> <td style="vertical-align: top;"># <b>branch.ab</b> <b>+</b><i>&lt;ahead&gt;</i> <b>-</b><i>&lt;behind&gt;</i></td> <td style="vertical-align: top;">If upstream is set and the commit is present.</td> </tr>
</table>
 <p><b>Stash Information</b> <br/>
</p> <p>If <b>--show-stash</b> is given, one line is printed showing the number of stash entries if non-zero:</p>
 <pre># stash &lt;N&gt;</pre> <p><b>Changed Tracked Entries</b> <br/>
</p> <p>Following the headers, a series of lines are printed for tracked entries. One of three different line formats may be used to describe an entry depending on the type of change. Tracked entries are printed in an undefined order; parsers should allow for a mixture of the 3 line types in any order.</p>
<p>Ordinary changed entries have the following format:</p>
 <pre><b>1</b> <i>&lt;XY&gt;</i> <i>&lt;sub&gt;</i> <i>&lt;mH&gt;</i> <i>&lt;mI&gt;</i> <i>&lt;mW&gt;</i> <i>&lt;hH&gt;</i> <i>&lt;hI&gt;</i> <i>&lt;path&gt;</i></pre> 
<p>Renamed or copied entries have the following format:</p>
 <pre><b>2</b> <i>&lt;XY&gt;</i> <i>&lt;sub&gt;</i> <i>&lt;mH&gt;</i> <i>&lt;mI&gt;</i> <i>&lt;mW&gt;</i> <i>&lt;hH&gt;</i> <i>&lt;hI&gt;</i> <i>&lt;X&gt;</i><i>&lt;score&gt;</i> <i>&lt;path&gt;</i><i>&lt;sep&gt;</i><i>&lt;origPath&gt;</i></pre> 
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field</b></td> <td style="vertical-align: top;"><b>Meaning</b></td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;XY&gt;</i></td> <td style="vertical-align: top;">A 2 character field containing the staged and unstaged XY values described in the short format, with unchanged indicated by a &quot;.&quot; rather than a space.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;sub&gt;</i></td> <td style="vertical-align: top;">A 4 character field describing the submodule state. &quot;N...&quot; when the entry is not a submodule. <b>S</b><i>&lt;c&gt;</i><i>&lt;m&gt;</i><i>&lt;u&gt;</i> when the entry is a submodule. 4 • <i>&lt;c&gt;</i> is &quot;C&quot; if the commit changed; otherwise &quot;.&quot;. 4 • <i>&lt;m&gt;</i> is &quot;M&quot; if it has tracked changes; otherwise &quot;.&quot;. 4 • <i>&lt;u&gt;</i> is &quot;U&quot; if there are untracked changes; otherwise &quot;.&quot;. </td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;mH&gt;</i></td> <td style="vertical-align: top;">The octal file mode in HEAD.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;mI&gt;</i></td> <td style="vertical-align: top;">The octal file mode in the index.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;mW&gt;</i></td> <td style="vertical-align: top;">The octal file mode in the worktree.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;hH&gt;</i></td> <td style="vertical-align: top;">The object name in HEAD.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;hI&gt;</i></td> <td style="vertical-align: top;">The object name in the index.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;X&gt;&lt;score&gt;</i></td> <td style="vertical-align: top;">The rename or copy score (denoting the percentage of similarity between the source and target of the move or copy). For example &quot;R100&quot; or &quot;C75&quot;.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;path&gt;</i></td> <td style="vertical-align: top;">The pathname. In a renamed/copied entry, this is the target path.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;sep&gt;</i></td> <td style="vertical-align: top;">When the <b>-z</b> option is used, the 2 pathnames are separated with a <i>NUL</i> (ASCII 0x00) byte; otherwise, a <i>TAB</i> (ASCII 0x09) byte separates them.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;origPath&gt;</i></td> <td style="vertical-align: top;">The pathname in the commit at HEAD or in the index. This is only present in a renamed/copied entry, and tells where the renamed/copied contents came from.</td> </tr>
</table>

<p>Unmerged entries have the following format; the first character is a &quot;u&quot; to distinguish from ordinary changed entries.</p>
 <pre><b>u</b> <i>&lt;XY&gt;</i> <i>&lt;sub&gt;</i> <i>&lt;m1&gt;</i> <i>&lt;m2&gt;</i> <i>&lt;m3&gt;</i> <i>&lt;mW&gt;</i> <i>&lt;h1&gt;</i> <i>&lt;h2&gt;</i> <i>&lt;h3&gt;</i> <i>&lt;path&gt;</i></pre> 
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field</b></td> <td style="vertical-align: top;"><b>Meaning</b></td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;XY&gt;</i></td> <td style="vertical-align: top;">A 2 character field describing the conflict type as described in the short format.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;sub&gt;</i></td> <td style="vertical-align: top;">A 4 character field describing the submodule state as described above.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;m1&gt;</i></td> <td style="vertical-align: top;">The octal file mode in stage 1.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;m2&gt;</i></td> <td style="vertical-align: top;">The octal file mode in stage 2.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;m3&gt;</i></td> <td style="vertical-align: top;">The octal file mode in stage 3.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;mW&gt;</i></td> <td style="vertical-align: top;">The octal file mode in the worktree.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;h1&gt;</i></td> <td style="vertical-align: top;">The object name in stage 1.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;h2&gt;</i></td> <td style="vertical-align: top;">The object name in stage 2.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;h3&gt;</i></td> <td style="vertical-align: top;">The object name in stage 3.</td> </tr> <tr> <td style="vertical-align: top;"><i>&lt;path&gt;</i></td> <td style="vertical-align: top;">The pathname.</td> </tr>
</table>
 <p><b>Other Items</b> <br/>
</p> <p>Following the tracked entries (and if requested), a series of lines will be printed for untracked and then ignored items found in the worktree.</p>
<p>Untracked items have the following format:</p>
 <pre>? &lt;path&gt;</pre> <p>Ignored items have the following format:</p>
 <pre>! &lt;path&gt;</pre> <p><b>Pathname Format Notes and -z</b> <br/>
</p> <p>When the <b>-z</b> option is given, pathnames are printed as is and without any quoting and lines are terminated with a <i>NUL</i> (ASCII 0x00) byte.</p>
<p>Without the <b>-z</b> option, pathnames with &quot;unusual&quot; characters are quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p> <h2>CONFIGURATION</h2>
<p>The command honors <b>color.status</b> (or <b>status.color</b> — they mean the same thing and the latter is kept for backward compatibility) and <b>color.status.</b><i>&lt;slot&gt;</i> configuration variables to colorize its output.</p>
<p>If the config variable <b>status.relativePaths</b> is set to false, then all paths shown are relative to the repository root, not to the current directory.</p>
<p>If <b>status.submoduleSummary</b> is set to a non zero number or true (identical to -1 or an unlimited number), the submodule summary will be enabled for the long format and a summary of commits for modified submodules will be shown (see <b>--summary-limit</b> option of <b><a href="/docs/linux/man/1-git-submodule/">git-submodule</a></b>(1)). Please note that the summary output from the status command will be suppressed for all submodules when <b>diff.ignoreSubmodules</b> is set to <b>all</b> or only for those submodules where <b>submodule.</b><i>&lt;name&gt;</i><b>.ignore=all</b>. To also view the summary for ignored submodules you can either use the <b>--ignore-submodules=dirty</b> command line option or the <i>git submodule summary</i> command, which shows a similar output but does not honor these settings.</p> <h2>BACKGROUND REFRESH</h2>
<p>By default, <b>git</b> <b>status</b> will automatically refresh the index, updating the cached stat information from the working tree and writing out the result. Writing out the updated index is an optimization that isn’t strictly necessary (<b>status</b> computes the values for itself, but writing them out is just to save subsequent programs from repeating our computation). When <b>status</b> is run in the background, the lock held during the write may conflict with other simultaneous processes, causing them to fail. Scripts running <b>status</b> in the background should consider using <b>git</b> <b>--no-optional-locks</b> <b>status</b> (see <b><a href="/docs/linux/man/1-git/">git</a></b>(1) for details).</p> <h2>UNTRACKED FILES AND PERFORMANCE</h2>
<p><b>git</b> <b>status</b> can be very slow in large worktrees if/when it needs to search for untracked files and directories. There are many configuration options available to speed this up by either avoiding the work or making use of cached results from previous Git commands. There is no single optimum set of settings right for everyone. We’ll list a summary of the relevant options to help you, but before going into the list, you may want to run <b>git</b> <b>status</b> again, because your configuration may already be caching <b>git</b> <b>status</b> results, so it could be faster on subsequent runs.</p>

<p>•The <b>--untracked-files=no</b> flag or the <b>status.showUntrackedFiles=no</b> config (see above for both): indicate that <b>git</b> <b>status</b> should not report untracked files. This is the fastest option. <b>git</b> <b>status</b> will not list the untracked files, so you need to be careful to remember if you create any new files and manually <b>git</b> <b>add</b> them.</p>

<p>•<b>advice.statusUoption=false</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)): setting this variable to <b>false</b> disables the warning message given when enumerating untracked files takes more than 2 seconds. In a large project, it may take longer and the user may have already accepted the trade off (e.g. using <b>-uno</b> may not be an acceptable option for the user), in which case, there is no point issuing the warning message, and in such a case, disabling the warning may be the best.</p>

<p>•<b>core.untrackedCache=true</b> (see <b><a href="/docs/linux/man/1-git-update-index/">git-update-index</a></b>(1)): enable the untracked cache feature and only search directories that have been modified since the previous <b>git</b> <b>status</b> command. Git remembers the set of untracked files within each directory and assumes that if a directory has not been modified, then the set of untracked files within has not changed. This is much faster than enumerating the contents of every directory, but still not without cost, because Git still has to search for the set of modified directories. The untracked cache is stored in the <b>.git/index</b> file. The reduced cost of searching for untracked files is offset slightly by the increased size of the index and the cost of keeping it up-to-date. That reduced search time is usually worth the additional size.</p>

<p>•<b>core.untrackedCache=true</b> and <b>core.fsmonitor=true</b> or <b>core.fsmonitor=</b><i>&lt;hook-command-pathname&gt;</i> (see <b><a href="/docs/linux/man/1-git-update-index/">git-update-index</a></b>(1)): enable both the untracked cache and FSMonitor features and only search directories that have been modified since the previous <b>git</b> <b>status</b> command. This is faster than using just the untracked cache alone because Git can also avoid searching for modified directories. Git only has to enumerate the exact set of directories that have changed recently. While the FSMonitor feature can be enabled without the untracked cache, the benefits are greatly reduced in that case.</p>
<p>Note that after you turn on the untracked cache and/or FSMonitor features it may take a few <b>git</b> <b>status</b> commands for the various caches to warm up before you see improved command times. This is normal.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
