---
title: "tog(1)"
name: "tog"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tog/"
description: "tog – Git repository browser"
---

<p><code>tog</code> – Git repository browser</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tog</code></td> <td>[<code>-hV</code>] <var>command</var> [<var>arg ...</var>]</td> </tr>
</table><table> <tr> <td><code>tog</code></td> <td><var>path</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tog</code> is an interactive read-only browser for Git repositories. This repository format is described in git-repository(5).</p>
<p><code>tog</code> supports several types of views which display repository data:</p>
<dl> 
<dt>Log view</dt> 
<dd>Displays commits in the repository's history. This view is displayed initially if no <var>command</var> is specified, or if just a <var>path</var> is specified.</dd> 
<dt>Diff view</dt> 
<dd>Displays work tree changes or changes made in a particular commit.</dd> 
<dt>Blame view</dt> 
<dd>Displays the line-by-line history of a file.</dd> 
<dt>Tree view</dt> 
<dd>Displays the tree corresponding to a particular commit.</dd> 
<dt>Ref view</dt> 
<dd>Displays references in the repository.</dd>
</dl>
<p><code>tog</code> provides global and command-specific key bindings and options. Some command-specific key bindings may be prefixed with an integer, which is denoted by N in the descriptions below, and is used as a modifier to the operation as indicated. <code>tog</code> will echo digits to the screen when count modifiers are entered, and complete the sequence upon input of the first non-numeric character. Count modifiers can be aborted by entering an unmapped key. Once a compound command is executed, the operation can be cancelled with <code>C-g</code> or <code>Backspace</code>.</p>
<p>Global options must precede the command name, and are as follows:</p>
<dl> 
<dt><code>-h</code></dt> 
<dd>Display usage information.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Display program version and exit immediately.</dd>
</dl>
<p>The global key bindings are:</p>
<dl> 
<dt><code>H, F1</code></dt> 
<dd>Display run-time help. Key bindings for the focussed view will be displayed. Pressing this again inside the help view will toggle the display of key bindings for all <code>tog</code> views.</dd> 
<dt><code>Q</code></dt> 
<dd>Quit <code>tog</code>.</dd> 
<dt><code>q</code></dt> 
<dd>Quit the view which is in focus.</dd> 
<dt><code>Tab</code></dt> 
<dd>Switch focus between views.</dd> 
<dt><code>F</code></dt> 
<dd>Toggle fullscreen mode for a split-screen view. <code>tog</code> will automatically use vertical split-screen views if the size of the terminal window is sufficiently large.</dd> 
<dt><code>S</code></dt> 
<dd>Switch the current split-screen layout, and render all active views in this new layout. The split-screen layout can be either vertical or horizontal. If the terminal is not wide enough when switching to a vertical split, views will render in fullscreen.</dd> 
<dt><code>-</code></dt> 
<dd>When in a split-screen view, decrease the size of the focussed split N increments (default: 1).</dd> 
<dt><code>+</code></dt> 
<dd>When in a split-screen view, increase the size of the focussed split N increments (default: 1).</dd> 
<dt><code>G</code></dt> 
<dd>Go to line N in the view (default: last line).</dd> 
<dt><code>g</code></dt> 
<dd>Go to line N in the view (default: first line).</dd> 
<dt><code>Right-arrow, l</code></dt> 
<dd>Scroll view to the right N increments (default: 1). <br/> Output moves left on the screen.</dd> 
<dt><code>Left-arrow, h</code></dt> 
<dd>Scroll view to the left N increments (default: 1). <br/> Output moves right on the screen.</dd> 
<dt><code>$</code></dt> 
<dd>Scroll view to the rightmost position.</dd> 
<dt><code>0</code></dt> 
<dd>Scroll view left to the start of the line.</dd>
</dl>
<p>The commands for <code>tog</code> are as follows:</p>
<dl> 
<dt><code>log</code> [<code>-b</code>] [<code>-c</code> <var>commit</var>] [<code>-r</code> <var>repository-path</var>] [<var>path</var>]</dt> 
<dd>Display history of a repository. If a <var>path</var> is specified, show only commits which modified this path. If invoked in a work tree, the <var>path</var> is interpreted relative to the current working directory, and the work tree's path prefix is implicitly prepended. Otherwise, the path is interpreted relative to the repository root. <p>If invoked in a work tree, the log entry of the work tree's base commit will be prefixed with one of the following annotations:</p> <table> <tr> <td>*</td> <td>work tree's base commit and the base commit of all tracked files matches the branch tip</td> </tr> <tr> <td>~</td> <td>work tree comprises mixed commits or its base commit is out-of-date</td> </tr> </table> <p>This command is also executed if no explicit command is specified.</p> <p>The key bindings for <code>tog log</code> are as follows (N denotes optional prefixed count modifier):</p> <dl> 
<dt><code>Down-arrow, j, &gt;, Full stop, Ctrl-n</code></dt> 
<dd>Move the selection cursor down N lines (default: 1).</dd> 
<dt><code>Up-arrow, k, &lt;, Comma, Ctrl-p</code></dt> 
<dd>Move the selection cursor up N lines (default: 1).</dd> 
<dt><code>Page-down, Space, Ctrl+f, f</code></dt> 
<dd>Move the selection cursor down N pages (default: 1).</dd> 
<dt><code>Page-up, Ctrl+b, b</code></dt> 
<dd>Move the selection cursor up N pages (default: 1).</dd> 
<dt><code>Ctrl+d, d</code></dt> 
<dd>Move the selection cursor down N half pages (default: 1).</dd> 
<dt><code>Ctrl+u, u</code></dt> 
<dd>Move the selection cursor up N half pages (default: 1).</dd> 
<dt><code>Home, =</code></dt> 
<dd>Move the cursor to the newest commit.</dd> 
<dt><code>End, *</code></dt> 
<dd>Move the cursor to the oldest commit. This will traverse all commits on the current branch which may take a long time depending on the number of commits in branch history. If needed, this operation can be cancelled with <code>C-g</code> or <code>Backspace</code>.</dd> 
<dt><code>g</code></dt> 
<dd>Move the cursor to commit N (default: 1).</dd> 
<dt><code>G</code></dt> 
<dd>Like <code>g</code> but defaults to the oldest commit.</dd> 
<dt><code>Enter</code></dt> 
<dd>Open a <code>diff</code> view showing file changes made in the currently selected commit. If a commit is marked with the <code>m</code> key map, open a diff view showing file changes made between the marked commit and the currently selected commit.</dd> 
<dt><code>m</code></dt> 
<dd>Mark or unmark the selected commit. When a commit is marked, pressing the <code>enter</code> key on another selected commit opens a <code>diff</code> view showing the changes between the marked commit and the currently selected commit.</dd> 
<dt><code>T</code></dt> 
<dd>Open a <code>tree</code> view showing the tree for the currently selected commit.</dd> 
<dt><code>Backspace</code></dt> 
<dd>Show log entries for the parent directory of the currently selected path. However when an active search is in progress or when additional commits are loaded, <code>Backspace</code> aborts the running operation.</dd> 
<dt><code>/</code></dt> 
<dd>Prompt for a search pattern and start searching for matching commits. The search pattern is an extended regular expression which is matched against a commit's author name, committer name, log message, and commit ID. Regular expression syntax is documented in <a href="/docs/linux/man/7-re_format/">re_format</a>(7).</dd> 
<dt><code>&amp;</code></dt> 
<dd>Prompt for a pattern and limit the log view's list of commits to those which match the pattern. If no pattern is specified, i.e. the <code>&amp;</code> prompt is immediately closed with the Enter key, then the pattern is cleared. Until the pattern is cleared, the limited list of commits replaces the full list of commits for all operations supported by the log view. For example, a search started with <code>/</code> will search the limited list of commits, rather than searching all commits. The pattern is an extended regular expression which is matched against a commit's author name, committer name, log message, and commit ID. Regular expression syntax is documented in <a href="/docs/linux/man/7-re_format/">re_format</a>(7).</dd> 
<dt><code>n</code></dt> 
<dd>Find the Nth next commit which matches the current search pattern (default: 1). <br/> Searching continues until either a match is found or <code>C-g</code> or the <code>Backspace</code> key is pressed.</dd> 
<dt><code>N</code></dt> 
<dd>Find the Nth previous commit which matches the current search pattern (default: 1). <br/> Searching continues until either a match is found or <code>C-g</code> or the <code>Backspace</code> key is pressed.</dd> 
<dt><code>Ctrl+l</code></dt> 
<dd>Reload the <code>log</code> view with new commits found in the repository or new work tree changes.</dd> 
<dt><code>B</code></dt> 
<dd>Reload the <code>log</code> view and toggle display of merged commits. The <code>-b</code> option determines whether merged commits are displayed initially.</dd> 
<dt><code>R</code></dt> 
<dd>Open a <code>ref</code> view listing all references in the repository. This can then be used to open a new <code>log</code> view for arbitrary branches and tags.</dd> 
<dt><code>@</code></dt> 
<dd>Toggle between showing the committer name and the author name.</dd> </dl> <p>The options for <code>tog log</code> are as follows:</p> <dl> 
<dt><code>-b</code></dt> 
<dd>Display individual commits which were merged into the current branch from other branches. By default, <code>tog log</code> shows the linear history of the current branch only. The <code>B</code> key binding can be used to toggle display of merged commits at run-time.</dd> 
<dt><code>-c</code> <var>commit</var></dt> 
<dd>Start traversing history at the specified <var>commit</var>. The expected argument is a commit ID, or a reference name or keyword which will be resolved to a commit ID. An abbreviated hash argument will be expanded to a full commit ID automatically, provided the abbreviation is unique. The keywords &quot;:base&quot; and &quot;:head&quot; resolve to the work tree's base commit and branch head, respectively. The former is only valid if invoked in a work tree, while the latter will resolve to the tip of the work tree's current branch if invoked in a work tree, otherwise it will resolve to the repository's HEAD reference. Keywords and references may be appended with &quot;:+&quot; or &quot;:-&quot; modifiers and an optional integer N to denote the Nth descendant or antecedent by first parent traversal, respectively; for example, <b>:head:-2</b> denotes the work tree branch head's 2nd generation ancestor, and <b>:base:+4</b> denotes the 4th generation descendant of the work tree's base commit. Similarly, <b>foobar:+3</b> will denote the 3rd generation descendant of the commit resolved by the &quot;foobar&quot; reference. A &quot;:+&quot; or &quot;:-&quot; modifier without a trailing integer has an implicit &quot;1&quot; appended (e.g., <b>:base:+</b> is equivalent to <b>:base:+1</b>).</dd> 
<dt><code>-r</code> <var>repository-path</var></dt> 
<dd>Use the repository at the specified path. If not specified, assume the repository is located at or above the current working directory. If this directory is a got(1) work tree, use the repository path associated with this work tree.</dd> </dl> </dd> 
<dt><code>diff</code> [<code>-asw</code>] [<code>-C</code> <var>number</var>] [<code>-c</code> <var>commit</var>] [<code>-r</code> <var>repository-path</var>] [<var>object1</var> <var>object2</var> | <var>path ...</var>]</dt> 
<dd>If invoked within a work tree without any arguments, display all local changes in the work tree. If one or more <var>path</var> arguments are specified, only show changes within the specified paths. <p>Alternatively, if two object arguments are specified, display the differences between the two objects in the repository. Treat each of the two arguments as a reference, a tag name, an object ID, or a keyword and display differences between the corresponding objects. Both objects must be of the same type (blobs, trees, or commits). An abbreviated hash argument will be expanded to a full commit ID automatically, provided the abbreviation is unique. The keywords &quot;:base&quot; and &quot;:head&quot; resolve to the work tree's base commit and branch head, respectively. The former is only valid if invoked in a work tree, while the latter will resolve to the tip of the work tree's current branch if invoked in a work tree, otherwise it will resolve to the repository's HEAD reference. Keywords and references may be appended with &quot;:+&quot; or &quot;:-&quot; modifiers and an optional integer N to denote the Nth descendant or antecedent by first parent traversal, respectively; for example, <b>:head:-2</b> denotes the work tree branch head's 2nd generation ancestor, and <b>:base:+4</b> denotes the 4th generation descendant of the work tree's base commit. Similarly, <b>foobar:+3</b> will denote the 3rd generation descendant of the commit resolved by the &quot;foobar&quot; reference. A &quot;:+&quot; or &quot;:-&quot; modifier without a trailing integer has an implicit &quot;1&quot; appended (e.g., <b>:base:+</b> is equivalent to <b>:base:+1</b>).</p> <p>The key bindings for <code>tog diff</code> are as follows (N denotes optional prefixed count modifier):</p> <dl> 
<dt><code>a</code></dt> 
<dd>Toggle treatment of file contents as ASCII text even if binary data was detected.</dd> 
<dt><code>Down-arrow, j, Ctrl-n</code></dt> 
<dd>Scroll down N lines (default: 1).</dd> 
<dt><code>Up-arrow, k, Ctrl-p</code></dt> 
<dd>Scroll up N lines (default: 1).</dd> 
<dt><code>Page-down, Space, Ctrl+f, f</code></dt> 
<dd>Scroll down N pages (default: 1).</dd> 
<dt><code>Page-up, Ctrl+b, b</code></dt> 
<dd>Scroll up N pages (default: 1).</dd> 
<dt><code>Ctrl+d, d</code></dt> 
<dd>Scroll down N half pages (default: 1).</dd> 
<dt><code>Ctrl+u, u</code></dt> 
<dd>Scroll up N half pages (default: 1).</dd> 
<dt><code>Home</code></dt> 
<dd>Scroll to the top of the view.</dd> 
<dt><code>End</code></dt> 
<dd>Scroll to the bottom of the view.</dd> 
<dt><code>g</code></dt> 
<dd>Scroll to line N (default: 1).</dd> 
<dt><code>G</code></dt> 
<dd>Like <code>g</code> but defaults to the last line in the diff.</dd> 
<dt><code>(</code></dt> 
<dd>Navigate to the Nth previous file in the diff (default: 1).</dd> 
<dt><code>)</code></dt> 
<dd>Navigate to the Nth next file in the diff (default: 1).</dd> 
<dt><code>{</code></dt> 
<dd>Navigate to the Nth previous hunk in the diff (default: 1).</dd> 
<dt><code>}</code></dt> 
<dd>Navigate to the Nth next hunk in the diff (default: 1).</dd> 
<dt><code>[</code></dt> 
<dd>Reduce diff context by N lines (default: 1).</dd> 
<dt><code>]</code></dt> 
<dd>Increase diff context by N lines (default: 1).</dd> 
<dt><code>&lt;, Comma, K</code></dt> 
<dd>If the <code>diff</code> view was opened via the <code>log</code> view, move to the Nth previous (younger) commit. If the diff was opened via the <code>blame</code> view, move to the Nth previous line and load the corresponding commit (default: 1).</dd> 
<dt><code>&gt;, Full stop, J</code></dt> 
<dd>If the <code>diff</code> view was opened via the <code>log</code> view, move to the Nth next (older) commit. If the diff was opened via the <code>blame</code> view, move to the Nth next line and load the corresponding commit (default: 1).</dd> 
<dt><code>p</code></dt> 
<dd>Write the currently viewed diff to a patch file in /tmp. The patch pathname is drawn to the status line.</dd> 
<dt><code>/</code></dt> 
<dd>Prompt for a search pattern and start searching for matching lines. The search pattern is an extended regular expression. Regular expression syntax is documented in <a href="/docs/linux/man/7-re_format/">re_format</a>(7).</dd> 
<dt><code>n</code></dt> 
<dd>Find the Nth next line which matches the current search pattern (default: 1).</dd> 
<dt><code>N</code></dt> 
<dd>Find the Nth previous line which matches the current search pattern (default: 1).</dd> 
<dt><code>w</code></dt> 
<dd>Toggle display of whitespace-only changes.</dd> 
<dt><code>A</code></dt> 
<dd>Change the diff algorithm. Supported diff algorithms are Myers (quick and dirty) and Patience (slow and tidy). This is a global setting which also affects the <code>blame</code> view.</dd> </dl> <p>The options for <code>tog diff</code> are as follows:</p> <dl> 
<dt><code>-a</code></dt> 
<dd>Treat file contents as ASCII text even if binary data is detected.</dd> 
<dt><code>-C</code> <var>number</var></dt> 
<dd>Set the number of context lines shown in the diff. By default, 3 lines of context are shown.</dd> 
<dt><code>-c</code> <var>commit</var></dt> 
<dd>Show differences between commits in the repository. This option may be used up to two times. When used only once, show differences between the specified <var>commit</var> and its first parent commit. When used twice, show differences between the two specified commits. <p>The expected argument is a commit ID hash, or an existing reference, tag name, or keyword, which is resolved to a commit ID. Unique abbreviated hash arguments are automatically expanded to a full hash. Both objects must be of the same type (i.e., blobs, trees, or commits).</p> <p>If the <code>-c</code> option is used, all non-option arguments are interpreted as paths. If one or more such <var>path</var> arguments are provided, only show differences for the specified paths.</p> </dd> 
<dt><code>-r</code> <var>repository-path</var></dt> 
<dd>Use the repository at the specified path. If not specified, assume the repository is located at or above the current working directory. If this directory is a got(1) work tree, use the repository path associated with this work tree.</dd> 
<dt><code>-s</code></dt> 
<dd>Show changes staged with <code>got stage</code> instead of showing local changes in the work tree. This option is only valid when <code>tog diff</code> is invoked in a work tree with no <code>-c</code> options.</dd> 
<dt><code>-w</code></dt> 
<dd>Ignore whitespace-only changes.</dd> </dl> </dd> 
<dt><code>blame</code> [<code>-c</code> <var>commit</var>] [<code>-r</code> <var>repository-path</var>] <var>path</var></dt> 
<dd>Display line-by-line history of a file at the specified path. <p>The key bindings for <code>tog blame</code> are as follows (N denotes optional prefixed count modifier):</p> <dl> 
<dt><code>Down-arrow, j, Ctrl-n</code></dt> 
<dd>Move the selection cursor down N pages (default: 1).</dd> 
<dt><code>Up-arrow, k, Ctrl-p</code></dt> 
<dd>Move the selection cursor up N pages (default: 1).</dd> 
<dt><code>Page-down, Space, Ctrl+f, f</code></dt> 
<dd>Move the selection cursor down N pages (default: 1).</dd> 
<dt><code>Page-up, Ctrl+b, b</code></dt> 
<dd>Move the selection cursor up N pages (default: 1).</dd> 
<dt><code>Ctrl+d, d</code></dt> 
<dd>Move the selection cursor down N half pages (default: 1).</dd> 
<dt><code>Ctrl+u, u</code></dt> 
<dd>Move the selection cursor up N half pages (default: 1).</dd> 
<dt><code>Home</code></dt> 
<dd>Move the selection cursor to the first line of the file.</dd> 
<dt><code>End</code></dt> 
<dd>Move the selection cursor to the last line of the file.</dd> 
<dt><code>g</code></dt> 
<dd>Move the selection cursor to line N (default: 1).</dd> 
<dt><code>G</code></dt> 
<dd>Like <code>g</code> but defaults to the last line in the file.</dd> 
<dt><code>Enter</code></dt> 
<dd>Open a <code>diff</code> view for the currently selected line's commit.</dd> 
<dt><code>c</code></dt> 
<dd>Reload the <code>blame</code> view with the version of the file as found in the currently selected line's commit.</dd> 
<dt><code>p</code></dt> 
<dd>Reload the <code>blame</code> view with the version of the file as found in the parent commit of the currently selected line's commit.</dd> 
<dt><code>C</code></dt> 
<dd>Reload the <code>blame</code> view with the previously blamed commit.</dd> 
<dt><code>L</code></dt> 
<dd>Open a <code>log</code> view for the currently selected annotated line.</dd> 
<dt><code>/</code></dt> 
<dd>Prompt for a search pattern and start searching for matching lines. The search pattern is an extended regular expression. Regular expression syntax is documented in <a href="/docs/linux/man/7-re_format/">re_format</a>(7).</dd> 
<dt><code>n</code></dt> 
<dd>Find the Nth next line which matches the current search pattern (default: 1).</dd> 
<dt><code>N</code></dt> 
<dd>Find the Nth previous line which matches the current search pattern (default: 1).</dd> 
<dt><code>A</code></dt> 
<dd>Change the diff algorithm. Supported diff algorithms are Myers (quick and dirty) and Patience (slow and tidy). This is a global setting which also affects the <code>diff</code> view.</dd> </dl> <p>The options for <code>tog blame</code> are as follows:</p> <dl> 
<dt><code>-c</code> <var>commit</var></dt> 
<dd>Start traversing history at the specified <var>commit</var>. The expected argument is a commit ID, or a reference name or keyword which will be resolved to a commit ID. An abbreviated hash argument will be expanded to a full commit ID automatically, provided the abbreviation is unique. The keywords &quot;:base&quot; and &quot;:head&quot; resolve to the work tree's base commit and branch head, respectively. The former is only valid if invoked in a work tree, while the latter will resolve to the tip of the work tree's current branch if invoked in a work tree, otherwise it will resolve to the repository's HEAD reference. Keywords and references may be appended with &quot;:+&quot; or &quot;:-&quot; modifiers and an optional integer N to denote the Nth descendant or antecedent by first parent traversal, respectively; for example, <b>:head:-2</b> denotes the work tree branch head's 2nd generation ancestor, and <b>:base:+4</b> denotes the 4th generation descendant of the work tree's base commit. Similarly, <b>foobar:+3</b> will denote the 3rd generation descendant of the commit resolved by the &quot;foobar&quot; reference. A &quot;:+&quot; or &quot;:-&quot; modifier without a trailing integer has an implicit &quot;1&quot; appended (e.g., <b>:base:+</b> is equivalent to <b>:base:+1</b>).</dd> 
<dt><code>-r</code> <var>repository-path</var></dt> 
<dd>Use the repository at the specified path. If not specified, assume the repository is located at or above the current working directory. If this directory is a got(1) work tree, use the repository path associated with this work tree.</dd> </dl> </dd> 
<dt><code>tree</code> [<code>-c</code> <var>commit</var>] [<code>-r</code> <var>repository-path</var>] [<var>path</var>]</dt> 
<dd>Display the repository tree. If a <var>path</var> is specified, show tree entries at this path. <p>Displayed tree entries may carry one of the following trailing annotations:</p> <table> <tr> <td>@</td> <td>entry is a symbolic link</td> </tr> <tr> <td>/</td> <td>entry is a directory</td> </tr> <tr> <td>*</td> <td>entry is an executable file</td> </tr> <tr> <td>$</td> <td>entry is a Git submodule</td> </tr> </table> <p>Symbolic link entries are also annotated with the target path of the link.</p> <p>The key bindings for <code>tog tree</code> are as follows (N denotes optional prefixed count modifier):</p> <dl> 
<dt><code>Down-arrow, j, Ctrl-n</code></dt> 
<dd>Move the selection cursor down N lines (default: 1).</dd> 
<dt><code>Up-arrow, k, Ctrl-p</code></dt> 
<dd>Move the selection cursor up N lines (default: 1).</dd> 
<dt><code>Page-down, Space, Ctrl+f, f</code></dt> 
<dd>Move the selection cursor down N pages (default: 1).</dd> 
<dt><code>Page-up, Ctrl+b, b</code></dt> 
<dd>Move the selection cursor up N pages (default: 1).</dd> 
<dt><code>Ctrl+d, d</code></dt> 
<dd>Move the selection cursor down N half pages (default: 1).</dd> 
<dt><code>Ctrl+u, u</code></dt> 
<dd>Move the selection cursor up N half pages (default: 1).</dd> 
<dt><code>Home, =</code></dt> 
<dd>Move the selection cursor to the first entry.</dd> 
<dt><code>End, *</code></dt> 
<dd>Move the selection cursor to the last entry.</dd> 
<dt><code>g</code></dt> 
<dd>Move the selection cursor to entry N (default: 1).</dd> 
<dt><code>G</code></dt> 
<dd>Like <code>g</code> but defaults to the last entry.</dd> 
<dt><code>Enter</code></dt> 
<dd>Enter the currently selected directory, or switch to the <code>blame</code> view for the currently selected file.</dd> 
<dt><code>L</code></dt> 
<dd>Open a <code>log</code> view for the currently selected tree entry.</dd> 
<dt><code>R</code></dt> 
<dd>Open a <code>ref</code> view listing all references in the repository. This can then be used to open a new <code>tree</code> view for arbitrary branches and tags.</dd> 
<dt><code>Backspace</code></dt> 
<dd>Move back to the Nth parent directory (default: 1).</dd> 
<dt><code>i</code></dt> 
<dd>Show object IDs for all objects displayed in the <code>tree</code> view.</dd> 
<dt><code>/</code></dt> 
<dd>Prompt for a search pattern and start searching for matching tree entries. The search pattern is an extended regular expression which is matched against the tree entry's name. Regular expression syntax is documented in <a href="/docs/linux/man/7-re_format/">re_format</a>(7).</dd> 
<dt><code>n</code></dt> 
<dd>Find the Nth next tree entry which matches the current search pattern (default: 1).</dd> 
<dt><code>N</code></dt> 
<dd>Find the Nth previous tree entry which matches the current search pattern (default: 1).</dd> </dl> <p>The options for <code>tog tree</code> are as follows:</p> <dl> 
<dt><code>-c</code> <var>commit</var></dt> 
<dd>Start traversing history at the specified <var>commit</var>. The expected argument is a commit ID, or a reference name or keyword which will be resolved to a commit ID. An abbreviated hash argument will be expanded to a full commit ID automatically, provided the abbreviation is unique. The keywords &quot;:base&quot; and &quot;:head&quot; resolve to the work tree's base commit and branch head, respectively. The former is only valid if invoked in a work tree, while the latter will resolve to the tip of the work tree's current branch if invoked in a work tree, otherwise it will resolve to the repository's HEAD reference. Keywords and references may be appended with &quot;:+&quot; or &quot;:-&quot; modifiers and an optional integer N to denote the Nth descendant or antecedent by first parent traversal, respectively; for example, <b>:head:-2</b> denotes the work tree branch head's 2nd generation ancestor, and <b>:base:+4</b> denotes the 4th generation descendant of the work tree's base commit. Similarly, <b>foobar:+3</b> will denote the 3rd generation descendant of the commit resolved by the &quot;foobar&quot; reference. A &quot;:+&quot; or &quot;:-&quot; modifier without a trailing integer has an implicit &quot;1&quot; appended (e.g., <b>:base:+</b> is equivalent to <b>:base:+1</b>).</dd> 
<dt><code>-r</code> <var>repository-path</var></dt> 
<dd>Use the repository at the specified path. If not specified, assume the repository is located at or above the current working directory. If this directory is a got(1) work tree, use the repository path associated with this work tree.</dd> </dl> </dd> 
<dt><code>ref</code> [<code>-r</code> <var>repository-path</var>]</dt> 
<dd>Display references in the repository. <p>The key bindings for <code>tog ref</code> are as follows (N denotes optional prefixed count modifier):</p> <dl> 
<dt><code>Down-arrow, j, Ctrl-n</code></dt> 
<dd>Move the selection cursor down N lines (default: 1).</dd> 
<dt><code>Up-arrow, k, Ctrl-p</code></dt> 
<dd>Move the selection cursor up N lines (default: 1).</dd> 
<dt><code>Page-down, Space, Ctrl+f, f</code></dt> 
<dd>Move the selection cursor down N pages (default: 1).</dd> 
<dt><code>Page-up, Ctrl+b, b</code></dt> 
<dd>Move the selection cursor up N pages (default: 1).</dd> 
<dt><code>Ctrl+d, d</code></dt> 
<dd>Move the selection cursor down N half pages (default: 1).</dd> 
<dt><code>Ctrl+u, u</code></dt> 
<dd>Move the selection cursor up N half pages (default: 1).</dd> 
<dt><code>Home, =</code></dt> 
<dd>Move the selection cursor to the first reference.</dd> 
<dt><code>End, *</code></dt> 
<dd>Move the selection cursor to the last reference.</dd> 
<dt><code>g</code></dt> 
<dd>Move the selection cursor to reference N (default: 1).</dd> 
<dt><code>G</code></dt> 
<dd>Like <code>g</code> but defaults to the last reference.</dd> 
<dt><code>Enter</code></dt> 
<dd>Open a <code>log</code> view which begins traversing history at the commit resolved via the currently selected reference.</dd> 
<dt><code>T</code></dt> 
<dd>Open a <code>tree</code> view showing the tree resolved via the currently selected reference.</dd> 
<dt><code>i</code></dt> 
<dd>Show object IDs for all non-symbolic references displayed in the <code>ref</code> view.</dd> 
<dt><code>m</code></dt> 
<dd>Show last modified date of each displayed reference.</dd> 
<dt><code>o</code></dt> 
<dd>Toggle display order of references between sort by name and sort by timestamp.</dd> 
<dt><code>/</code></dt> 
<dd>Prompt for a search pattern and start searching for matching references. The search pattern is an extended regular expression which is matched against absolute reference names. Regular expression syntax is documented in <a href="/docs/linux/man/7-re_format/">re_format</a>(7).</dd> 
<dt><code>n</code></dt> 
<dd>Find the Nth next reference which matches the current search pattern (default: 1).</dd> 
<dt><code>N</code></dt> 
<dd>Find the Nth previous reference which matches the current search pattern (default: 1).</dd> 
<dt><code>Ctrl+l</code></dt> 
<dd>Reload the list of references displayed by the <code>ref</code> view.</dd> </dl> <p>The options for <code>tog ref</code> are as follows:</p> <dl> 
<dt><code>-r</code> <var>repository-path</var></dt> 
<dd>Use the repository at the specified path. If not specified, assume the repository is located at or above the current working directory. If this directory is a got(1) work tree, use the repository path associated with this work tree.</dd> </dl> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>TOG_COLORS</code></dt> 
<dd><code>tog</code> shows colorized output if this variable is set to a non-empty value. The default color scheme can be modified by setting the environment variables documented below. The colors available in color schemes are “black”, “red”, “green”, “yellow”, “blue”, “magenta”, “cyan”, and “default” which maps to the terminal's default foreground color.</dd> 
<dt><code>TOG_COLOR_AUTHOR</code></dt> 
<dd>The color used to mark up author information. If not set, the default value “cyan” is used.</dd> 
<dt><code>TOG_COLOR_COMMIT</code></dt> 
<dd>The color used to mark up commit IDs. If not set, the default value “green” is used.</dd> 
<dt><code>TOG_COLOR_DATE</code></dt> 
<dd>The color used to mark up date information. If not set, the default value “yellow” is used.</dd> 
<dt><code>TOG_COLOR_DIFF_CHUNK_HEADER</code></dt> 
<dd>The color used to mark up chunk header lines in diffs. If not set, the default value “yellow” is used.</dd> 
<dt><code>TOG_COLOR_DIFF_META</code></dt> 
<dd>The color used to mark up meta data in diffs. If not set, the default value “green” is used.</dd> 
<dt><code>TOG_COLOR_DIFF_MINUS</code></dt> 
<dd>The color used to mark up removed lines in diffs. If not set, the default value “magenta” is used.</dd> 
<dt><code>TOG_COLOR_DIFF_PLUS</code></dt> 
<dd>The color used to mark up added lines in diffs. If not set, the default value “cyan” is used.</dd> 
<dt><code>TOG_COLOR_REFS_BACKUP</code></dt> 
<dd>The color used to mark up references in the “refs/got/backup/” namespace. If not set, the default value “cyan” is used.</dd> 
<dt><code>TOG_COLOR_REFS_HEADS</code></dt> 
<dd>The color used to mark up references in the “refs/heads/” namespace. If not set, the default value “green” is used.</dd> 
<dt><code>TOG_COLOR_REFS_REMOTES</code></dt> 
<dd>The color used to mark up references in the “refs/remotes/” namespace. If not set, the default value “yellow” is used.</dd> 
<dt><code>TOG_COLOR_REFS_TAGS</code></dt> 
<dd>The color used to mark up references in the “refs/tags/” namespace. If not set, the default value “magenta” is used.</dd> 
<dt><code>TOG_COLOR_TREE_DIRECTORY</code></dt> 
<dd>The color used to mark up directory tree entries. If not set, the default value “cyan” is used.</dd> 
<dt><code>TOG_COLOR_TREE_EXECUTABLE</code></dt> 
<dd>The color used to mark up executable file tree entries. If not set, the default value “green” is used.</dd> 
<dt><code>TOG_COLOR_TREE_SUBMODULE</code></dt> 
<dd>The color used to mark up submodule tree entries. If not set, the default value “magenta” is used.</dd> 
<dt><code>TOG_COLOR_TREE_SYMLINK</code></dt> 
<dd>The color used to mark up symbolic link tree entries. If not set, the default value “magenta” is used.</dd> 
<dt><code>TOG_DIFF_ALGORITHM</code></dt> 
<dd>Determines the default diff algorithm used by <code>tog</code>. Supported diff algorithms are Myers (quick and dirty) and Patience (slow and tidy). Valid values for <code>TOG_DIFF_ALGORITHM</code> are “patience” and “myers”. If unset, the Patience diff algorithm will be used by default.</dd> 
<dt><code>TOG_VIEW_SPLIT_MODE</code></dt> 
<dd>Determines the default layout of split-screen views. If set to “h” or “H”, <code>tog</code> will use horizontal split by default. Otherwise, vertical split will be used. The <code>S</code> key can be used to switch between vertical and horizontal split layout at run-time.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>tog</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>got(1), git-repository(5), <a href="/docs/linux/man/7-re_format/">re_format</a>(7)</p> <h2>AUTHORS</h2>
<p>Christian Weisgerber &lt;<a href="mailto:naddy@openbsd.org">naddy@openbsd.org</a>&gt; <br/> Josh Rickmar &lt;<a href="mailto:jrick@zettaport.com">jrick@zettaport.com</a>&gt; <br/> Joshua Stein &lt;<a href="mailto:jcs@openbsd.org">jcs@openbsd.org</a>&gt; <br/> Mark Jamsek &lt;<a href="mailto:mark@jamsek.dev">mark@jamsek.dev</a>&gt; <br/> Martin Pieuchot &lt;<a href="mailto:mpi@openbsd.org">mpi@openbsd.org</a>&gt; <br/> Omar Polo &lt;<a href="mailto:op@openbsd.org">op@openbsd.org</a>&gt; <br/> Stefan Sperling &lt;<a href="mailto:stsp@openbsd.org">stsp@openbsd.org</a>&gt; <br/> Klemens Nanni &lt;<a href="mailto:kn@openbsd.org">kn@openbsd.org</a>&gt;</p>
